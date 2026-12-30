#!/usr/bin/env python3
"""Task 8: E-Corp Takeover - Forense Windows parte 2"""
import winrm
import os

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
    print(out[:4000])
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
    print(out[:4000])
    if err:
        print('ERR:', err[:500])
    print()
    return out, err

# Buscar logons fallidos de Emily (Event ID 4625)
run_ps(r"Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4625} | Select-Object TimeCreated, @{N='User';E={$_.Properties[5].Value}}, @{N='SourceIP';E={$_.Properties[18].Value}} | Sort-Object TimeCreated -Descending | Select-Object -First 20", 'emily_failures.txt')

# Buscar todos los logons exitosos (4624) para encontrar el último usuario
run_ps(r"Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4624} | Select-Object TimeCreated, @{N='User';E={$_.Properties[5].Value}} | Sort-Object TimeCreated -Descending | Select-Object -First 20", 'logons_success.txt')

# Leer el web shell index.jsp
run('type C:\\inetpub\\wwwroot\\index.jsp', 'index_jsp.txt')

# Buscar archivos en C:\TMP
run('dir C:\\TMP /s /b', 'tmp_files.txt')

# Buscar historial de PowerShell en otros lugares
run('dir "C:\\Users\\Administrator\\AppData\\Roaming\\Microsoft\\Windows\\PowerShell\\PSReadLine\\" /s /b', 'psreadline_dir.txt')
run('dir "C:\\Users\\" /s /b *ConsoleHost_history.txt', 'ps_history_search.txt')

# Buscar eventos del sistema para fecha del compromiso (eventos de error o servicio iniciado)
run_ps(r"Get-WinEvent -FilterHashtable @{LogName='System'; ID=7036} | Select-Object TimeCreated, Message | Sort-Object TimeCreated -Descending | Select-Object -First 30", 'system_services.txt')

# Revisar el contenido de la tarea falshupdate22 para ver la IP del servidor malicioso
run('schtasks /query /tn "falshupdate22" /fo LIST /v', 'task_falshupdate.txt')

# Buscar en el registro o archivos de configuración de actualizaciones
run('reg query "HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\WindowsUpdate" /s', 'wu_reg.txt')

# Buscar conexiones C2 en eventos de firewall o más detalles
run('netstat -ano | findstr ESTABLISHED', 'netstat_established.txt')

print(f'Evidencia guardada en: {OUTDIR}')
