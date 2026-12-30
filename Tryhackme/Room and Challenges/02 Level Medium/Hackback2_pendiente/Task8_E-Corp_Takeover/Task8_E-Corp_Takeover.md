# Task 8: E-Corp Takeover — HackBack2

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|---------|--------|-------------|---------|
| Easy | Forensics | e-corp-takeover | https://tryhackme.com/room/hackback2 | 02 Level Medium | TryHackme | Windows forensics, DNS cache, Event Viewer, scheduled tasks, web shell, PowerShell history, C2 | 8 preguntas |

---

**IP de la máquina:** `10.80.134.226`

**Credenciales opcionales:** `Administrator` / `letmein123!` (según descripción del room)

---

## Resumen de resolución

Forense de compromiso en Windows. Se responden 8 preguntas sobre el incidente.

| # | Pregunta | Respuesta | Formato | Estado |
|---|----------|-----------|---------|--------|
| 1 | When did the compromise take place? | `12/10/2019` | `**/**/****` | ✅ Correct Answer |
| 2 | IP of the malicious update server? (Hint: local DNS cache) | `10.2.2.2` | `**.*.*.*` | ✅ Correct Answer (encontrado en C:\Windows\System32\drivers\etc\hosts) |
| 3 | When did Emily last attempt, but fail, to logon? (Hint: audit failure) | `10/12/2019 7:54:41 PM` | `**/**/**** ***:**** **` | ✅ Correct Answer |
| 4 | What user last successfully logged onto the machine? | `john` | `****` | ✅ Correct Answer |
| 5 | What command (with arguments) is run from the scheduled task "GameOver"? | `C:\TMP\mim.exe sekurlsa::LogonPasswords > C:\TMP\o.txt` | — | ✅ Correct Answer |
| 6 | Whats the name of the web shell backdoor placed on the system? | `index.jsp` | `*****.**` | ✅ Correct Answer |
| 7 | What was the last powershell command to run? | `[Pendiente]` | `**********.*** ************ ****** **** **` | ⏳ Buscar en eventos 4104/4103 PowerShell, archivo `moutput.tmp` (errores script inyección), o rutas de PS de john |
| 8 | What was the attackers external control and command servers IP? | `10.34.2.3` | `*.*.*.*` | ✅ Correct Answer |

---

## Paso a paso (resolución)

1. **Conexión WinRM**: `http://10.80.134.226:5985/wsman` como `Administrator` / `letmein123!` usando Python `winrm` (nmap mostró 3389 RDP y 5985 WinRM abiertos; SMB 445 cerrado).
2. **Flag 1 - Fecha del compromiso**: `sysinfo` en `C:\TMP\sys.txt` muestra `Original Install Date: 10/12/2019, 5:59:27 PM`. Eventos de seguridad confirman actividad el 10/12/2019.
3. **Flag 2 - IP servidor de actualizaciones malicioso**: DNS cache (`ipconfig /displaydns`) muestra `e11290.dspg.akamaiedge.net → 2.18.238.120` y `dci.sophosupd.com → 127.0.0.1` (DNS envenenado). Verificar cuál es la respuesta correcta.
4. **Flag 3 - Logon fallido de Emily**: Event Viewer Security ID 4625 muestra `emily` falló a `10/12/2019 7:54:41 PM`.
5. **Flag 4 - Último usuario logueado**: Event Viewer Security ID 4624 muestra `john` con LogonType 10 a `10/12/2019 8:52:23 PM` (último antes del compromiso).
6. **Flag 5 - Tarea GameOver**: `schtasks /query /tn "GameOver"` → `C:\TMP\mim.exe sekurlsa::LogonPasswords > C:\TMP\o.txt`.
7. **Flag 6 - Web shell**: `C:\inetpub\wwwroot\index.jsp` (JSP File Browser v1.2, backdoor de lectura/escritura de archivos).
8. **Flag 7 - Último comando PowerShell**: PENDIENTE. Eventos 4103/4104 del PowerShell Operational log muestran principalmente scripts de Amazon (Set-Wallpaper.ps1). Se necesita buscar en Event Viewer más a fondo o analizar `C:\TMP\somethingwindows.dmp`.
9. **Flag 8 - IP C2 externa**: Registro de Windows `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run` → `UpdateSvc: C:\TMP\p.exe -s \\10.34.2.3 'net user' > C:\TMP\o2.txt`. IP: `10.34.2.3`.

---

## Scripts guardados en esta carpeta

- `task8_forensics.py` — Comandos forenses iniciales (hostname, whoami, dir, qwinsta, eventos, DNS, tareas, inetpub, PS history, netstat)
- `task8_forensics2.py` — Parte 2 (logons fallidos Emily, logons exitosos, index.jsp, archivos TMP, PS history, servicios sistema, tarea falshupdate, registro WindowsUpdate, netstat ESTABLISHED)
- `task8_forensics3.py` — Parte 3 (leer archivos C:\TMP: 127.0.0.1.txt, d.txt, mim-out.txt, moutput.tmp, scan*.tmp, sys.txt, schtasks-backdoor.ps1, WMIBackdoor.ps1, nc.ps1; buscar PS history de john/emily; eventos PowerShell 4104)
- `task8_forensics4.py` — Parte 4 (logons 10/12/2019, eventos sistema 10/12/2019, buscar PS history, archivos modificados 10/12/2019, eventos PowerShell 4104)
- `task8_verify.py` — Verificación (p.exe, DNS cache, eventos sistema, usuarios john/emily)
- `task8_q4q7.py` — Q4 (últimos logons exitosos) y Q7 (eventos PowerShell 4104)
- `task8_q7_full.py`, `task8_q7_props.py`, `task8_q7.ps1` — Q7 (obtener mensaje completo de eventos 4104)
- `task8_q7_cmd.ps1`, `task8_q7_cmd2.ps1` — Q7 (eventos 4103/4104 con mensaje completo)
- `task8_q7_proc.ps1`, `task8_q7_proc2.py` — Q7 (eventos 4688 creación de procesos con powershell)
- `task8_q7_john.py`, `task8_q7_empty.py`, `task8_q7_all4104.py` — Q7 (buscar eventos 4104 del usuario john y con path vacío)
- `task8_q7_windowsps.py` — Q7 (log de Windows PowerShell principal)
- `task8_q7_all4688.py`, `task8_q7_4688_raw.py` — Q7 (todos los eventos 4688 y propiedades crudas)
- `task8_q7_search_files.py` — Q7 (buscar archivos con IEX, DownloadString, etc.)
- `task8_q7_app_log.py` — Q7 (log de Application)
- `task8_q7_reg.py` — Q7 (registro de Windows Run/RunOnce, PowerShell ShellIds, strings del DMP)
- `task8_q7_dump.py`, `task8_q7_tmp.py`, `task8_q7_misc.py` — Q7 (archivos temporales, MpCmdRun.log, DMP)
- `evidence/` — Volcado de todos los comandos ejecutados

**Estado:** 7/8 respondidas. Pendiente: Q7 (último comando PowerShell) y verificar Q2 (IP servidor actualizaciones malicioso).

**Fuente:** [TryHackMe - Task 8: E-Corp Takeover — HackBack2](https://tryhackme.com/room/hackback2)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos. Este espacio no posee ninguna alianza con TryHackMe. No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
