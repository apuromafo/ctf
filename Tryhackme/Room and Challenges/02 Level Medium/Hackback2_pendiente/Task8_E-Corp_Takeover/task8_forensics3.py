#!/usr/bin/env python3
"""Task 8: E-Corp Takeover - Forense Windows parte 3 - leer archivos en C:\TMP"""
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

# Leer todos los archivos de texto en C:\TMP
files = [
    'C:\\TMP\\127.0.0.1.txt',
    'C:\\TMP\\d.txt',
    'C:\\TMP\\mim-out.txt',
    'C:\\TMP\\moutput.tmp',
    'C:\\TMP\\scan1.tmp',
    'C:\\TMP\\scan2.tmp',
    'C:\\TMP\\scan3.tmp',
    'C:\\TMP\\sys.txt',
]

for f in files:
    run(f'type {f}', f'{os.path.basename(f)}.txt')

# Leer scripts PowerShell
ps_scripts = [
    'C:\\TMP\\schtasks-backdoor.ps1',
    'C:\\TMP\\WMIBackdoor.ps1',
    'C:\\TMP\\nc.ps1',
]
for f in ps_scripts:
    run(f'type {f}', f'{os.path.basename(f)}.txt')

# Buscar historial de PowerShell de otros usuarios
run('dir "C:\\Users\\john\\AppData\\Roaming\\Microsoft\\Windows\\PowerShell\\PSReadLine\\" /s /b', 'john_psreadline.txt')
run('type "C:\\Users\\john\\AppData\\Roaming\\Microsoft\\Windows\\PowerShell\\PSReadLine\\ConsoleHost_history.txt" 2>nul', 'john_ps_history.txt')

# Buscar en C:\Users\Emily si existe
run('dir "C:\\Users\\emily\\" /s /b *ConsoleHost_history.txt 2>nul', 'emily_ps_history.txt')
run('dir "C:\\Users\\emily\\AppData\\Roaming\\Microsoft\\Windows\\PowerShell\\PSReadLine\\" /s /b 2>nul', 'emily_psreadline.txt')

# Buscar el archivo somethingwindows.dmp (puede ser un minidump con info)
run('dir C:\\TMP\\somethingwindows.dmp', 'dmp_info.txt')

# Buscar eventos de PowerShell (operational log)
run_ps(r"Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-PowerShell/Operational'; ID=4104} | Select-Object TimeCreated, Message | Sort-Object TimeCreated -Descending | Select-Object -First 30", 'ps_operational.txt')

print(f'Evidencia guardada en: {OUTDIR}')
