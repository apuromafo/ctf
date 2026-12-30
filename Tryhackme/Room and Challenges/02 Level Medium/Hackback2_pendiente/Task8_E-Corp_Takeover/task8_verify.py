import winrm

IP = '10.80.134.226'
USER = 'Administrator'
PWD = 'letmein123!'

s = winrm.Session(f'http://{IP}:5985/wsman', auth=(USER, PWD), transport='ntlm')

def run(cmd):
    r = s.run_cmd(cmd)
    out = r.std_out.decode('utf-8', 'replace')
    err = r.std_err.decode('utf-8', 'replace')
    print(f'=== {cmd} ===')
    print(out[:6000])
    if err:
        print('ERR:', err[:500])
    print()

# Verificar el archivo p.exe
run('dir C:\\TMP\\p.exe')
run('dir C:\\TMP\\o2.txt 2>nul')

# Verificar el DNS cache para Q2 (servidor de actualizaciones malicioso)
run('ipconfig /displaydns | findstr /i "sophos\|dci\|update\|malicious"')

# Buscar el último comando PowerShell del atacante - buscar en eventos del sistema
run('wevtutil qe System /c:200 /f:text 2>nul | findstr /i "powershell\|command\|exe\|started\|error" | head -30')

# Verificar archivos en C:\Users\john
run('dir C:\\Users\\john /s /b 2>nul')

# Verificar archivos en C:\Users\emily
run('dir C:\\Users\\emily /s /b 2>nul')
