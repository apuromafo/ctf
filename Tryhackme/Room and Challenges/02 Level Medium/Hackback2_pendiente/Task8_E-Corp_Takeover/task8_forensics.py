#!/usr/bin/env python3
"""Task 8: E-Corp Takeover - Forense Windows vía WinRM"""
import winrm
import os
import sys

IP = '10.80.134.226'
USER = 'Administrator'
PWD = 'letmein123!'

OUTDIR = r'C:\Users\pente\Documents\Github\Github_Apuromafo\ctf\Tryhackme\Room and Challenges\02 Level Medium\Hackback2_pendiente\Task8_E-Corp_Takeover\evidence'
os.makedirs(OUTDIR, exist_ok=True)

s = winrm.Session(f'http://{IP}:5985/wsman', auth=(USER, PWD), transport='ntlm')

def run(cmd, save_as=None):
    r = s.run_cmd(cmd)
    out = r.std_out.decode('utf-8', 'replace')
    err = r.std_err.decode('utf-8', 'replace')
    if save_as:
        with open(os.path.join(OUTDIR, save_as), 'w', encoding='utf-8') as f:
            f.write(f'=== {cmd} ===\n{out}\n')
            if err:
                f.write(f'=== STDERR ===\n{err}\n')
    print(f'=== {cmd} ===')
    print(out[:3000])
    if err:
        print('ERR:', err[:500])
    print()
    return out, err

def run_ps(ps_cmd, save_as=None):
    r = s.run_ps(ps_cmd)
    out = r.std_out.decode('utf-8', 'replace')
    err = r.std_err.decode('utf-8', 'replace')
    if save_as:
        with open(os.path.join(OUTDIR, save_as), 'w', encoding='utf-8') as f:
            f.write(f'=== PS: {ps_cmd} ===\n{out}\n')
            if err:
                f.write(f'=== STDERR ===\n{err}\n')
    print(f'=== PS: {ps_cmd} ===')
    print(out[:3000])
    if err:
        print('ERR:', err[:500])
    print()
    return out, err

print(f'Conectado a {IP} como {USER}')
print('='*60)

# 1. Fecha del compromiso - Event Viewer sistema
run('wevtutil qe System /c:50 /f:text /q:"*[System[Level=2]]"', 'system_events.txt')

# 2. DNS cache - servidor de actualizaciones malicioso
run('ipconfig /displaydns', 'dns_cache.txt')

# 3. Logons fallidos de Emily - Event Viewer seguridad
run('wevtutil qe Security /c:100 /f:text /q:"*[System[Level=0]]"', 'security_events.txt')

# 4. Último logon exitoso
run('quser', 'quser.txt')

# 5. Tarea programada GameOver
run('schtasks /query /tn "GameOver" /fo LIST /v', 'task_gameover.txt')
run('schtasks /query /fo LIST /v', 'all_tasks.txt')

# 6. Web shell backdoor - buscar en inetpub
run('dir C:\\inetpub /s /b', 'inetpub_files.txt')
run('dir C:\\inetpub\\wwwroot /s /b', 'wwwroot_files.txt')

# 7. Último comando PowerShell
run_ps('Get-Content (Get-PSReadlineOption).HistorySavePath -Tail 50', 'ps_history.txt')

# 8. C2 IP - conexiones de red
run('netstat -ano', 'netstat.txt')

print(f'Evidencia guardada en: {OUTDIR}')
