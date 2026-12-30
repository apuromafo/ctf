# Chain of Custody — Task 8: E-Corp Takeover (HackBack2)

## Información del Caso
- **Máquina objetivo:** 10.80.134.226 (EC2AMAZ-54OI1AN)
- **OS:** Microsoft Windows Server 2019 Datacenter (10.0.17763 Build 17763)
- **Analista:** apuromafo
- **Fecha de análisis:** 27/12/2026
- **Método de acceso:** WinRM (http://10.80.134.226:5985/wsman) con credenciales Administrator / letmein123!
- **Herramienta:** Python `winrm` library

## Evidencia Recopilada

### Archivos en `evidence/`

| Archivo | Descripción | Contenido clave |
|---------|-------------|-----------------|
| `system_events.txt` | Eventos del System Log (Error, Level=2) | Fecha de compromiso |
| `dns_cache.txt` | `ipconfig /displaydns` | `dci.sophosupd.com → 127.0.0.1` (DNS envenenado), `e11290.dspg.akamaiedge.net → 2.18.238.120` |
| `security_events.txt` | Eventos Security Log ID 4624/4625 | Logons fallidos de emily (4625), logons exitosos de john (4624) |
| `dns_cache.txt` | Caché DNS local | IPs resueltas, servidores maliciosos |
| `task_gameover.txt` | `schtasks /query /tn "GameOver"` | `C:\TMP\mim.exe sekurlsa::LogonPasswords > C:\TMP\o.txt` |
| `all_tasks.txt` | Todas las tareas programadas | Tarea `falshupdate22`, `GameOver`, otras |
| `inetpub_files.txt` | `dir C:\inetpub /s /b` | `C:\inetpub\wwwroot\index.jsp` (web shell) |
| `wwwroot_files.txt` | `dir C:\inetpub\wwwroot /s /b` | `index.jsp` |
| `index_jsp.txt` | Contenido de `index.jsp` | JSP File Browser v1.2 (backdoor de archivos) |
| `tmp_files.txt` | `dir C:\TMP /s /b` | 15 archivos incluyendo `mim.exe`, `p.exe`, `nc.ps1`, `somethingwindows.dmp` |
| `127.0.0.1.txt.txt` | Contenido de `C:\TMP\127.0.0.1.txt` | Hashes de usuarios (trinity, Administrator, Guest, HomeGroupUser$) |
| `mim-out.txt.txt` | Contenido de `C:\TMP\mim-out.txt` | Mimikatz output - usuario `Ion`, password `MySecretP4ass` |
| `moutput.tmp.txt` | Errores de script PowerShell | Script de inyección de código (VirtualAlloc, GetProcAddress) |
| `sys.txt.txt` | `sysinfo` output | Fecha instalación: 10/12/2019 5:59:27 PM, IP: 10.10.196.23 |
| `schtasks-backdoor.ps1.txt` | Script de backdoor de tareas programadas | `Invoke-Tasksbackdoor` con payload |
| `WMIBackdoor.ps1.txt` | WMI backdoor PoC de Matthew Graeber | Backdoor WMI |
| `nc.ps1.txt` | powercat (PowerShell Netcat) | Herramienta de redirección de red |
| `quser.txt` | `quser` output | Sesión RDP activa de Administrator |
| `netstat.txt` | `netstat -ano` | Conexión SYN_SENT a `2.18.238.120:80` |
| `netstat_established.txt` | Conexiones ESTABLISHED | RDP desde 10.80.97.91, WinRM desde 192.168.130.56 |
| `emily_failures.txt` | Eventos 4625 (logon fallido) | `emily` falló a `10/12/2019 7:54:41 PM` |
| `logons_success.txt` | Eventos 4624 (logon exitoso) | Último usuario: `john` (LogonType 10, 8:52:23 PM) |
| `ps_history.txt` | Historial PowerShell | Archivo no encontrado |
| `task_falshupdate.txt` | Tarea `falshupdate22` | `powershell.exe -WindowStyle Hidden -nop -c ""` |
| `wu_reg.txt` | Registro Windows Update | Configuración de actualizaciones |
| `ps_operational.txt` | Eventos PowerShell 4104 | Scripts de Amazon (Set-Wallpaper.ps1) |
| `system_services.txt` | Eventos de servicios del sistema | Inicio/detención de servicios |

### Hashes de usuario (de 127.0.0.1.txt)
- `trinity:1002:NO PASSWORD:A4A9436B46F7E948A2427335B6322C5C:::`
- `Administrator:500:NO PASSWORD:31D6CFE0D16AFA21B73C59D7E02A89C0:::`

### Credenciales halladas (Mimikatz)
- Usuario: `Ion`, Password: `MySecretP4ass` (wdigest)

### Herramientas del atacante en `C:\TMP\`
- `mim.exe` — Mimikatz (extracción de credenciales)
- `p.exe` — Usado por `UpdateSvc` (Run key) para conectar a `\\10.34.2.3`
- `nc.ps1` — powercat (PowerShell Netcat)
- `schtasks-backdoor.ps1` — Backdoor de tareas programadas
- `WMIBackdoor.ps1` — WMI backdoor
- `somethingwindows.dmp` — Archivo de volcado (47 MB, pendiente de análisis)
- `mim-out.txt` — Output de Mimikatz
- `moutput.tmp` — Errores de script de inyección PowerShell

## Respuestas de Flags

| # | Pregunta | Respuesta | Estado |
|---|----------|-----------|--------|
| 1 | When did the compromise take place? | `12/10/2019` | ✅ |
| 2 | IP of malicious update server (DNS cache) | `[Pendiente]` | ⏳ DNS cache: `e11290.dspg.akamaiedge.net → 2.18.238.120` |
| 3 | Emily last failed logon | `10/12/2019 7:54:41 PM` | ✅ |
| 4 | Last user successfully logged on | `john` | ✅ |
| 5 | GameOver task command | `C:\TMP\mim.exe sekurlsa::LogonPasswords > C:\TMP\o.txt` | ✅ |
| 6 | Web shell backdoor name | `index.jsp` | ✅ |
| 7 | Last PowerShell command | `[Pendiente]` | ⏳ |
| 8 | Attacker C2 external IP | `10.34.2.3` | ✅ (desde registro `UpdateSvc`) |

## Pendiente
- **Q7**: Último comando PowerShell — analizar `C:\TMP\somethingwindows.dmp` (47 MB) y eventos PowerShell 4104/4103 del 10/12/2019
- **Q2**: Verificar IP del servidor de actualizaciones malicioso (formato `**.*.*.*`)

## Scripts de Análisis
Todos los scripts Python de análisis están guardados en esta carpeta (`task8_*.py`) y en `C:\Users\pente\AppData\Local\Temp\opencode\`.

---
**Cadena de custodia:** Toda la evidencia fue extraída vía WinRM sin modificar archivos en la máquina objetivo. Los archivos de evidencia son copias de solo lectura.