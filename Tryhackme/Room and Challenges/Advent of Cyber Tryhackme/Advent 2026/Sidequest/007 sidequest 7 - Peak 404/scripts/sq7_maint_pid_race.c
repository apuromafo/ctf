#define _POSIX_C_SOURCE 200809L

#include <openssl/evp.h>
#include <openssl/hmac.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/inotify.h>
#include <sys/socket.h>
#include <sys/types.h>
#include <sys/un.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

static const char *audit_path = "/var/log/maintctl.audit";
static const char *socket_path = "/run/maintctl/maintctl.sock";

static int hex_nibble(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

static int parse_key(const char *hex, unsigned char key[32]) {
    if (strlen(hex) != 64) return -1;
    for (size_t i = 0; i < 32; i++) {
        int hi = hex_nibble(hex[2 * i]);
        int lo = hex_nibble(hex[2 * i + 1]);
        if (hi < 0 || lo < 0) return -1;
        key[i] = (unsigned char)((hi << 4) | lo);
    }
    return 0;
}

static int latest_helper(void) {
    FILE *f = fopen(audit_path, "rb");
    if (!f) return -1;
    if (fseek(f, 0, SEEK_END)) { fclose(f); return -1; }
    long end = ftell(f);
    if (end < 0) { fclose(f); return -1; }
    long start = end > 1024 ? end - 1024 : 0;
    if (fseek(f, start, SEEK_SET)) { fclose(f); return -1; }
    char buf[1025] = {0};
    size_t n = fread(buf, 1, sizeof(buf) - 1, f);
    fclose(f);
    int pid = -1;
    for (size_t i = 0; i + 20 <= n; i++) {
        if (memcmp(buf + i, "helper spawned pid=", 19) == 0)
            pid = atoi(buf + i + 19);
    }
    return pid;
}

static int call_maint(int pid, const char *request) {
    int s = socket(AF_UNIX, SOCK_STREAM, 0);
    if (s < 0) { perror("socket"); return 1; }
    struct sockaddr_un addr = {0};
    addr.sun_family = AF_UNIX;
    strncpy(addr.sun_path, socket_path, sizeof(addr.sun_path) - 1);
    if (connect(s, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        perror("connect"); close(s); return 1;
    }
    ssize_t n = write(s, request, strlen(request));
    if (n < 0) { perror("write"); close(s); return 1; }
    char reply[1024] = {0};
    n = read(s, reply, sizeof(reply) - 1);
    if (n < 0) { perror("read"); close(s); return 1; }
    printf("MATCH pid=%d reply=%s\n", pid, reply);
    fflush(stdout);
    close(s);
    return strncmp(reply, "OK", 2) == 0 ? 0 : 1;
}

static int race(int target, const unsigned char key[32]) {
    char command[128];
    snprintf(command, sizeof(command), "MAINT-RUN %d", target);
    unsigned char digest[EVP_MAX_MD_SIZE];
    unsigned int digest_len = 0;
    if (!HMAC(EVP_sha256(), key, 32, (unsigned char *)command,
              strlen(command), digest, &digest_len) || digest_len != 32) {
        fprintf(stderr, "HMAC-SHA256 failed\n");
        return 1;
    }
    char request[256];
    int len = snprintf(request, sizeof(request), "%s ", command);
    for (unsigned int i = 0; i < digest_len; i++)
        len += snprintf(request + len, sizeof(request) - (size_t)len,
                        "%02x", digest[i]);
    snprintf(request + len, sizeof(request) - (size_t)len, "\n");

    struct timespec start, stop;
    clock_gettime(CLOCK_MONOTONIC, &start);
    for (int i = 0; i < 6000; i++) {
        pid_t child = fork();
        if (child == 0) {
            if (getpid() == target)
                _exit(call_maint(target, request) == 0 ? 42 : 41);
            _exit(0);
        }
        if (child < 0) { perror("fork"); return 1; }
        int status = 0;
        if (waitpid(child, &status, 0) < 0) { perror("waitpid"); return 1; }
        if (WIFEXITED(status) && WEXITSTATUS(status) >= 41) {
            clock_gettime(CLOCK_MONOTONIC, &stop);
            double seconds = (stop.tv_sec - start.tv_sec) +
                             (stop.tv_nsec - start.tv_nsec) / 1e9;
            printf("target=%d reached at fork=%d in %.3fs exit=%d\n",
                   target, i + 1, seconds, WEXITSTATUS(status));
            fflush(stdout);
            return WEXITSTATUS(status) == 42 ? 0 : 1;
        }
    }
    puts("target skipped in 6000 forks");
    fflush(stdout);
    return 1;
}

int main(int argc, char **argv) {
    unsigned char key[32];
    if (argc != 2 || parse_key(argv[1], key) != 0) {
        fprintf(stderr, "usage: %s <64 hex characters of maint-op key>\n", argv[0]);
        return 2;
    }
    signal(SIGPIPE, SIG_IGN);
    int fd = inotify_init1(0);
    if (fd < 0 || inotify_add_watch(fd, audit_path, IN_MODIFY) < 0) {
        perror("inotify");
        if (fd >= 0) close(fd);
        return 1;
    }
    int prior = latest_helper();
    printf("waiting; latest helper pid=%d\n", prior);
    fflush(stdout);
    for (int round = 0; round < 8; round++) {
        char eventbuf[4096];
        if (read(fd, eventbuf, sizeof(eventbuf)) < 0) {
            perror("read inotify"); close(fd); return 1;
        }
        int target = latest_helper();
        if (target < 0 || target == prior) { round--; continue; }
        prior = target;
        printf("round=%d new helper pid=%d\n", round + 1, target);
        fflush(stdout);
        if (race(target, key) == 0) { close(fd); return 0; }
    }
    close(fd);
    return 1;
}
