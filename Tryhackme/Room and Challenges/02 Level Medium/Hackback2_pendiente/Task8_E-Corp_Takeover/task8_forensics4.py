#!/usr/bin/env python3
"""Task 8: E-Corp Takeover - Forense Windows parte 4"""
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
    print(out[:5000])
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
    print(out[:5000])
    if err:
        print('ERR:', err[:500])
    print()
    return out, err

# Buscar logons exitosos interactivos (type 2 o 10) de 10/12/2019
run_ps(r"Get-WinEvent -FilterHashtable @{LogName='Security'; ID=4624} | Where-Object {$_.TimeCreated -gt '2019-10-12' -and $_.TimeCreated -lt '2019-10-13'} | Select-Object TimeCreated, @{N='User';E={$_.Properties[5].Value}}, @{N='LogonType';E={$_.Properties[8].Value}} | Sort-Object TimeCreated -Descending | Select-Object -First 20", 'logons_1012.txt')

# Buscar eventos del sistema del 10/12/2019 para fecha del compromiso
run_ps(r"Get-WinEvent -FilterHashtable @{LogName='System'} | Where-Object {$_.TimeCreated -gt '2019-10-12' -and $_.TimeCreated -lt '2019-10-13'} | Select-Object TimeCreated, Id, Message | Sort-Object TimeCreated | Select-Object -First 50", 'system_1012.txt')

# Buscar historial de PowerShell en cualquier ubicación
run_ps(r"Get-ChildItem -Path C:\Users -Recurse -Filter ConsoleHost_history.txt -ErrorAction SilentlyContinue | Select-Object FullName", 'find_ps_history.txt')

# Leer el historial de PowerShell si existe
run_ps(r"Get-ChildItem -Path C:\Users -Recurse -Filter ConsoleHost_history.txt -ErrorAction SilentlyContinue | ForEach-Object { Get-Content $_.FullName | Select-Object -Last 20 }", 'ps_all_history.txt')

# Buscar archivos modificados el 10/12/2019
run_ps(r"Get-ChildItem -Path C:\ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.LastWriteTime -gt '2019-10-12 17:00' -and $_.LastWriteTime -lt '2019-10-12 20:00'} | Select-Object FullName, LastWriteTime | Sort-Object LastWriteTime | Select-Object -First 30", 'files_modified_1012.txt')

# Buscar el último comando PowerShell ejecutado (Event ID 4104 - script block logging)
run_ps(r"Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-PowerShell/Operational'; ID=4104} | Select-Object TimeCreated, Message | Sort-Object TimeCreated -Descending | Select-Object -First 20", 'ps_4104.txt')

print(f'Evidencia guardada en: {OUTDIR}')
