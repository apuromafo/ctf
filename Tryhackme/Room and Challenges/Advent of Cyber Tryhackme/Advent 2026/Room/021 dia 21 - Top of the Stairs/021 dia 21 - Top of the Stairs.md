# Top of the Stairs

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `privilegeescalation-aoc2026-2owxuuuvpt` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Port Knocking / UDP / Enumeration / Linux Privilege Escalation / Sudo / SUID / CVE-2025-32463 | | **Impacto** | Día 21 del AoC 2026: descubrir una secuencia de port knocking por UDP, abrir el puerto 1225, obtener la flag y estudiar la escalada vertical con la vulnerabilidad de sudo CVE-2025-32463 |


![Icono de la sala](<021 dia 21 - Top of the Stairs.png>)

---

**Contexto:** Día 21 del calendario Advent of Cyber 2026 ("Top of the Stairs"). El servicio **Techo-relay** difunde en UDP **40311** una secuencia de **port knocking**. Tras enviarla, se abre el puerto TCP **1225** con un servicio oculto que entrega la flag final. La segunda parte del día repasa conceptos de privilegios en Linux (root, sudo, SUID, escalada vertical) y la vulnerabilidad **CVE-2025-32463** en `sudo`, que permite escalar a root mediante la opción `--chroot`.

---

## Solucionario

### Día 21: Top of the Stairs

**Explicación:** La secuencia de port knocking anunciada por UDP 40311 es **`24,12,2026`**. Al enviar los golpes en ese orden se abre el puerto TCP **1225**, donde un servicio no expuesto previamente revela la flag **`THM{f0und_th3_w4y_1n}`**.

En la parte de privilegios: **root** es la cuenta con UID 0; **sudo** es el comando que ejecuta programas como administrador; cuando un programa tiene el bit **SUID** se ejecuta con los privilegios de su **owner** (dueño), no de quien lo lanza. Subir de una cuenta normal a administrador se llama escalada **vertical**.

La versión de sudo instalada en la máquina de Techo es **`1.9.15p5`**. **CVE-2025-32463** abusa de la opción **`--chroot`**: el exploit coloca un archivo de configuración malicioso **`nsswitch.conf`** dentro del falso directorio raíz para que sudo cargue una librería controlada por el atacante como root. La versión que corrige la vulnerabilidad es **`1.9.17p1`**.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What is the port-knock sequence broadcast by the Techo-relay on UDP 40311? | `24,12,2026` |
| 2 | Which TCP port opens after a successful knock? | `1225` |
| 3 | What is the final flag from the uncovered service? | `THM{f0und_th3_w4y_1n}` |
| 4 | What is the name of the all-powerful Linux account, the one with user ID 0 that can read, write, or run anything on the machine? | `root` |
| 5 | The Baron Samedit flaw abused the very command people trust to safely run things as an administrator. What is that command? | `sudo` |
| 6 | When the SUID bit is set on a program, it runs with the privileges of the file’s ___, not the person who launched it. Fill in the blank with one word. | `owner` |
| 7 | Moving straight up from an ordinary account to the admin account, rather than sideways into another account at the same permission level, is called ___ privilege escalation. Fill in the blank with one word. | `vertical` |
| 8 | Log in as bandit-hunter over SSH and run sudo –version. What sudo version is installed on Techo’s box? | `1.9.15p5` |
| 9 | Which sudo command-line option does CVE-2025-32463 abuse to escalate to root? | `--chroot` |
| 10 | The exploit places a malicious configuration file inside the fake root directory so that sudo loads an attacker-supplied library as root. What is the filename of that configuration file? | `nsswitch.conf` |
| 11 | Which sudo release fixed CVE-2025-32463, and is therefore the version you would upgrade to in order to defend against it? | `1.9.17p1` |

---

**Metodología:**

1. Escuchar/consultar UDP 40311 para obtener la secuencia de port knocking (`24,12,2026`)
2. Enviar los golpes en orden con `knock` o un script/nmap y comprobar que se abre el puerto TCP 1225
3. Conectar al 1225 y leer la flag del servicio oculto
4. Repasar conceptos: root (UID 0), sudo, bit SUID (privilegios del owner) y escalada vertical
5. Acceder por SSH como `bandit-hunter`, revisar `sudo --version` (`1.9.15p5`)
6. Estudiar CVE-2025-32463: opción `--chroot`, archivo `nsswitch.conf` malicioso y versión corregida `1.9.17p1`

Comandos de apoyo:

```bash
# escuchar el anuncio UDP
nc -u -l 40311
# enviar la secuencia (ejemplo con knock)
knock <IP> 24 12 2026
nc -nv <IP> 1225
ssh bandit-hunter@<IP>
sudo --version
```

**Learning chain:** UDP 40311 -> port knocking `24,12,2026` -> puerto TCP 1225 -> flag -> conceptos root/SUID/sudo -> escalada vertical -> CVE-2025-32463 (`--chroot`, `nsswitch.conf`) -> 1.9.17p1

**Lección:** *El port knocking ofusca servicios pero no es un control de seguridad real si la secuencia se difunde o se puede capturar. En privilegios, mantener sudo actualizado es crítico: CVE-2025-32463 demuestra que incluso una herramienta de confianza puede convertirse en vía de escalada a root mediante `--chroot` y una configuración NSS maliciosa; la mitigación es actualizar a 1.9.17p1 o superior y aplicar mínimo privilegio.*

**MITRE ATT&CK:**

- T1205 - Traffic Signaling (port knocking)
- T1046 - Network Service Discovery
- T1021.004 - Remote Services: SSH
- T1548.003 - Abuse Elevation Control Mechanism: Sudo and Unix Shell Configuration Modification (CVE-2025-32463)
- T1548.001 - Abuse Elevation Control Mechanism: Setuid and Setgid

**Fuente:** [TryHackMe - Top of the Stairs](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
