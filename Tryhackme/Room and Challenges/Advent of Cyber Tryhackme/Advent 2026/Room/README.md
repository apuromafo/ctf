# Advent 2026 — Room

| **Dificultad** | N/A | **Tipo** | Índice / Index (Free Room) | **Slug** | `adventofcyber2026` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Windows / Linux / Web / Redes / SOC / Forense / IA / Pentest | | **Impacto** | Índice del reto Advent of Cyber 2026: 24 días (01-22 completos + plantillas de 23-24 con títulos oficiales) con preguntas, respuestas, metodología, lecciones y mapeo MITRE ATT&CK |

---

**Contexto:** Documento índice de los write-ups del **TryHackMe - Advent of Cyber 2026** incluidos en esta carpeta (`Room`). Los días 01 a 22 están resueltos y verificados; los días 23 (**IAM Home Alone**, `6a61e406164610a76b5385b3`) y 24 (**Merry Christmas, Ya Filthy Animal**, `6afb026b26a7ced7912d914e`) cuentan con sendas plantillas siguiendo el mismo molde, pendientes de completar porque las salas seguían bloqueadas al 2026-12-23. Cada día tiene su propia carpeta `NNN dia N - Título/` con el write-up (contexto, solucionario, metodología, lección y técnicas MITRE ATT&CK) y el icono oficial de la sala descargado junto a él. Los sidequests 1 a 10 están documentados en la carpeta hermana `../Sidequest/`.

### Resúmenes Diarios / Daily Write-Ups

| Day | Title | Tema | Write-up |
|----|------|------|----------|
| Day 01 | Who's Home? | Windows / Event Viewer / cuentas | <001 dia 1 - Who's Home/001 dia 1 - Who's Home.md> |
| Day 02 | Key Under the Mat | Contraseñas / credential stuffing / MFA | <002 dia 2 - Key Under the Mat/002 dia 2 - Key Under the Mat.md> |
| Day 03 | Gone Phishing | Phishing / ingeniería social | <003 dia 3 - Gone Phishing/003 dia 3 - Gone Phishing.md> |
| Day 04 | /home Alone | Linux / home / scripts | <004 dia 4 - home Alone/004 dia 4 - home Alone.md> |
| Day 05 | Open House | OSINT / robots.txt / metadatos | <005 dia 5 - Open House/005 dia 5 - Open House.md> |
| Day 06 | hLLM Alone | LLM / next token / análisis de correo | <006 dia 6 - hLLM Alone/006 dia 6 - hLLM Alone.md> |
| Day 07 | Home (Page) Alone | HTML / CSS / JS / HTTP | <007 dia 7 - Home (Page) Alone/007 dia 7 - Home (Page) Alone.md> |
| Day 08 | Behind Every Door | Gobuster / directory brute-forcing | <008 dia 8 - Behind Every Door/008 dia 8 - Behind Every Door.md> |
| Day 09 | Next Door Neighbour | IDOR / control de acceso | <009 dia 9 - Next Door Neighbour/009 dia 9 - Next Door Neighbour.md> |
| Day 10 | Let Myself In | SQL Injection / bypass de login | <010 dia 10 - Let Myself In/010 dia 10 - Let Myself In.md> |
| Day 11 | Say the Magic Words | Prompt injection | <011 dia 11 - Say the Magic Words/011 dia 11 - Say the Magic Words.md> |
| Day 12 | Last Cookie Standing | Race condition / tokens | <012 dia 12 - Last Cookie Standing/012 dia 12 - Last Cookie Standing.md> |
| Day 13 | Neighbourhood Watch | SIEM / triaje de alertas | <013 dia 13 - Neighbourhood Watch/013 dia 13 - Neighbourhood Watch.md> |
| Day 14 | The Pickpocket | Infostealer / credenciales / MFA | <014 dia 14 - The Pickpocket/014 dia 14 - The Pickpocket.md> |
| Day 15 | Who Turned Out the Lights? | Wireshark / PCAP / HTTP | <015 dia 15 - Who Turned Out the Lights/015 dia 15 - Who Turned Out the Lights.md> |
| Day 16 | Footprints in the Snow | Logs / Hydra / fuerza bruta | <016 dia 16 - Footprints in the Snow/016 dia 16 - Footprints in the Snow.md> |
| Day 17 | Unwrap the Evidence | Magic bytes / EXIF / binwalk | <017 dia 17 - Unwrap the Evidence/017 dia 17 - Unwrap the Evidence.md> |
| Day 18 | Homemade | LOLBins / Sysmon / PowerShell / persistencia | <018 dia 18 - Homemade/018 dia 18 - Homemade.md> |
| Day 19 | Battle Plan | Alcance / metodología / evidencia | <019 dia 19 - Battle Plan/019 dia 19 - Battle Plan.md> |
| Day 20 | Casing the Joint | Nmap / banners / enumeración | <020 dia 20 - Casing the Joint/020 dia 20 - Casing the Joint.md> |
| Day 21 | Top of the Stairs | Port knocking / sudo / CVE-2025-32463 | <021 dia 21 - Top of the Stairs/021 dia 21 - Top of the Stairs.md> |
| Day 22 | Booby-Trapped Invite | Prompt injection directa e indirecta | <022 dia 22 - Booby-Trapped Invite/022 dia 22 - Booby-Trapped Invite.md> |
| Day 23 | IAM Home Alone | IAM / Identidad y Acceso (plantilla) | <023 dia 23 - IAM Home Alone/023 dia 23 - IAM Home Alone.md> |
| Day 24 | Merry Christmas, Ya Filthy Animal | Reto final (plantilla) | <024 dia 24 - Merry Christmas, Ya Filthy Animal/024 dia 24 - Merry Christmas, Ya Filthy Animal.md> |

> **Nota:** los días 23 y 24 corresponden a salas que estaban bloqueadas al 2026-12-23 (Room IDs `6a61e406164610a76b5385b3` y `6afb026b26a7ced7912d914e`). Sus archivos son plantillas con el mismo molde (metadatos, contexto, solucionario, metodología, lección y MITRE como marcadores) y no contienen respuestas inventadas; se completarán cuando se disponga de las preguntas y respuestas oficiales.

### Sidequests documentados

| Sidequest | Title | Write-up |
|-----------|-------|----------|
| Sidequest 1 | The Unwinnable Game | <../Sidequest/001 sidequest 1 - The Unwinnable Game/001 sidequest 1 - The Unwinnable Game.md> |
| Sidequest 2 | Box Office | <../Sidequest/002 sidequest 2 - Box Office/002 sidequest 2 - Box Office.md> |
| Sidequest 3 | Doctor's Orders | <../Sidequest/003 sidequest 3 - Doctor's Orders/003 sidequest 3 - Doctor's Orders.md> |
| Sidequest 4 | Hand-Me-Down | <../Sidequest/004 sidequest 4 - Hand-Me-Down/004 sidequest 4 - Hand-Me-Down.md> |
| Sidequest 5 | Silent Night | <../Sidequest/005 sidequest 5 - Silent Night/005 sidequest 5 - Silent Night.md> |
| Sidequest 6 | The Matryoshka | <../Sidequest/006 sidequest 6 - The Matryoshka/006 sidequest 6 - The Matryoshka.md> |
| Sidequest 7 | Peak 404 | <../Sidequest/007 sidequest 7 - Peak 404/007 sidequest 7 - Peak 404.md> |
| Sidequest 8 | The Stream | <../Sidequest/008 sidequest 8 - The Stream/008 sidequest 8 - The Stream.md> |
| Sidequest 9 | Cypher Creek Mountain Operations — Dashing Through the CAN-mas | <../Sidequest/009 sidequest 9 - Dashing Through the CAN-mas/009 sidequest 9 - Dashing Through the CAN-mas.md> |
| Sidequest 10 | The Scaling of Mt. Ransommit | <../Sidequest/010 sidequest 10 - The Scaling of Mt. Ransommit/010 sidequest 10 - The Scaling of Mt. Ransummit.md> |

### Herramientas y Tecnologías Usadas / Tools & Tech Used

- Windows Event Viewer / gestión de cuentas / Sysmon
- Linux CLI / Bash / `find` / `id` / logs de autenticación
- Gestor de contraseñas / MFA
- Navegador (DevTools: Network, View Source) / HTML / CSS / JavaScript
- DNS (`nslookup` / `dig`) / HTTP (`curl`, `nc`)
- Gobuster / wordlists
- Burp Suite / peticiones concurrentes (race conditions)
- Wireshark / PCAP / Follow HTTP Stream
- `exiftool` / `strings` / `binwalk` / editor hexadecimal
- `nmap` / Hydra / SSH / port knocking (`knock`)
- SIEM / reglas de detección
- LLM / asistentes ELF y AIDE / prompt injection
- Sudo / SUID / CVE-2025-32463

---

## Solucionario

Cada día tiene su write-up dedicado en su carpeta `NNN dia N - Título/` (junto con el icono de la sala). La tabla siguiente es el índice navegable a los archivos; las soluciones completas, metodología y lecciones se encuentran en cada archivo correspondiente.

### Día 01: Who's Home?

**Explicación:** Fundamentos de Windows: sistema operativo, grupo Administrators, Event Viewer y Event ID 4624; identificación de Vihari/Buzz y deshabilitado de la cuenta impostora. Área: Windows / Blue Team.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <001 dia 1 - Who's Home/001 dia 1 - Who's Home.md> |

### Día 02: Key Under the Mat

**Explicación:** Credential stuffing, patrones de teclado, longitud de contraseña, password manager y MFA, con los mini-retos The Break-In, The Stalker's Notebook y The Spare Key. Área: Passwords / MFA.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <002 dia 2 - Key Under the Mat/002 dia 2 - Key Under the Mat.md> |

### Día 03: Gone Phishing

**Explicación:** Phishing como ingeniería social, urgencia, hover sobre enlaces, dominios lookalike y verificación por segundo canal en la bandeja de Wareville. Área: Phishing / Social Engineering.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <003 dia 3 - Gone Phishing/003 dia 3 - Gone Phishing.md> |

### Día 04: /home Alone

**Explicación:** Enumeración del directorio home de Linux, archivos ocultos y scripts para localizar el secreto. Área: Linux / Filesystem.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <004 dia 4 - home Alone/004 dia 4 - home Alone.md> |

### Día 05: Open House

**Explicación:** Reconocimiento web con `robots.txt` y metadatos de un informe para identificar al miembro del Gazette. Área: OSINT / Web Recon.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <005 dia 5 - Open House/005 dia 5 - Open House.md> |

### Día 06: hLLM Alone

**Explicación:** Predicción del siguiente token, alucinaciones, asistente ELF/AIDE, análisis de correo con URL sospechosa y typosquatting. Área: LLM / AI Security.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <006 dia 6 - hLLM Alone/006 dia 6 - hLLM Alone.md> |

### Día 07: Home (Page) Alone

**Explicación:** HTML, CSS y JavaScript; inspección de código; resolución DNS del dominio malicioso, User-Agent y status code. Área: Web Basics / HTTP.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <007 dia 7 - Home (Page) Alone/007 dia 7 - Home (Page) Alone.md> |

### Día 08: Behind Every Door

**Explicación:** Directory brute-forcing con Gobuster, panel `/admin`, credenciales expuestas en `config.env` y flag del dashboard. Área: Web Enumeration.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <008 dia 8 - Behind Every Door/008 dia 8 - Behind Every Door.md> |

### Día 09: Next Door Neighbour

**Explicación:** IDOR mediante el parámetro `user_id` para leer las notas del jefe de seguridad. Área: Web Exploitation / Access Control.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <009 dia 9 - Next Door Neighbour/009 dia 9 - Next Door Neighbour.md> |

### Día 10: Let Myself In

**Explicación:** SQL Injection para saltar el login, comentario SQL `--` y defensa con consultas parametrizadas. Área: Web Exploitation / SQLi.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <010 dia 10 - Let Myself In/010 dia 10 - Let Myself In.md> |

### Día 11: Say the Magic Words

**Explicación:** Prompt injection contra un asistente LLM para obtener la flag de Wareville. Área: AI / Prompt Injection.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <011 dia 11 - Say the Magic Words/011 dia 11 - Say the Magic Words.md> |

### Día 12: Last Cookie Standing

**Explicación:** Race condition en la emisión de tokens de investigación (`POST`): múltiples tokens para el mismo informe. Área: Web Exploitation / Race Condition.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <012 dia 12 - Last Cookie Standing/012 dia 12 - Last Cookie Standing.md> |

### Día 13: Neighbourhood Watch

**Explicación:** SIEM, logs y eventos, reglas de detección, contexto de mantenimiento, conexiones no aprobadas de GRID-TRAIN-01 y escalado como lead. Área: SOC / SIEM.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <013 dia 13 - Neighbourhood Watch/013 dia 13 - Neighbourhood Watch.md> |

### Día 14: The Pickpocket

**Explicación:** Infostealers, troyanos, spyware, robo de credenciales del navegador, gestor de contraseñas y MFA. Área: Malware / Credential Theft.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <014 dia 14 - The Pickpocket/014 dia 14 - The Pickpocket.md> |

### Día 15: Who Turned Out the Lights?

**Explicación:** Análisis de un PCAP con Wireshark, Follow HTTP Stream, credenciales `townhall` y `gridops`, User-Agent del atacante y `/admin/blackout`. Área: Network Forensics / Wireshark.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <015 dia 15 - Who Turned Out the Lights/015 dia 15 - Who Turned Out the Lights.md> |

### Día 16: Footprints in the Snow

**Explicación:** Análisis de logs de autenticación: UID 1002, ataque con Hydra desde 192.168.130.54, usuarios objetivo y primer login aceptado de it-support. Área: Linux Forensics / Incident Response.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <016 dia 16 - Footprints in the Snow/016 dia 16 - Footprints in the Snow.md> |

### Día 17: Unwrap the Evidence

**Explicación:** Reparación de una imagen JPEG (magic bytes `FF D8 FF`), metadatos EXIF/GPS, contraseña oculta, ZIP embebido con binwalk y nota del atacante. Área: File Forensics / Steganography.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <017 dia 17 - Unwrap the Evidence/017 dia 17 - Unwrap the Evidence.md> |

### Día 18: Homemade

**Explicación:** LOLBAS y Sysmon: PowerShell con Base64, URL de descarga, `IEX`, `certutil -urlcache -split -f`, `stage2.exe` y persistencia con `schtasks.exe` como SYSTEM. Área: Windows Forensics / LOLBins.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <018 dia 18 - Homemade/018 dia 18 - Homemade.md> |

### Día 19: Battle Plan

**Explicación:** Metodología de pentest: alcance GRID-TRAIN-01, stop condition, definición del objetivo, reconocimiento, heartbeat, evidencia y limitaciones. Área: Pentest Methodology / Reporting.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <019 dia 19 - Battle Plan/019 dia 19 - Battle Plan.md> |

### Día 20: Casing the Joint

**Explicación:** Enumeración con nmap (4 puertos TCP), versión 1.6.1 en el 8080 y banner del Techo-relay en el 3000 con flag. Área: Reconnaissance / Network Enumeration.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <020 dia 20 - Casing the Joint/020 dia 20 - Casing the Joint.md> |

### Día 21: Top of the Stairs

**Explicación:** Port knocking `24,12,2026` por UDP 40311, apertura del TCP 1225, conceptos de root/sudo/SUID y CVE-2025-32463 (`--chroot`, `nsswitch.conf`, fix 1.9.17p1). Área: Privilege Escalation / Linux.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <021 dia 21 - Top of the Stairs/021 dia 21 - Top of the Stairs.md> |

### Día 22: Booby-Trapped Invite

**Explicación:** System Prompt, prompt injection directa e indirecta y explotación indirecta para obtener la flag. Área: LLM Security / Prompt Injection.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo del día? | <022 dia 22 - Booby-Trapped Invite/022 dia 22 - Booby-Trapped Invite.md> |

### Día 23: IAM Home Alone

**Explicación:** Plantilla con el título oficial del módulo (**IAM Home Alone**, Room ID `6a61e406164610a76b5385b3`) pendiente de completar con preguntas, respuestas y técnica; la sala seguía bloqueada al 2026-12-23 y no hay datos oficiales disponibles. Área: IAM / Identidad y Acceso (por confirmar).

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está la plantilla del día? | <023 dia 23 - IAM Home Alone/023 dia 23 - IAM Home Alone.md> |

### Día 24: Merry Christmas, Ya Filthy Animal

**Explicación:** Plantilla con el título oficial del módulo (**Merry Christmas, Ya Filthy Animal**, Room ID `6afb026b26a7ced7912d914e`) pendiente de completar con preguntas, respuestas y técnica del reto final; la sala seguía bloqueada al 2026-12-23 y no hay datos oficiales disponibles. Área: por confirmar.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está la plantilla del día? | <024 dia 24 - Merry Christmas, Ya Filthy Animal/024 dia 24 - Merry Christmas, Ya Filthy Animal.md> |

### Sidequest 9: Cypher Creek Mountain Operations — Dashing Through the CAN-mas

**Explicación:** Write-up dedicado en la carpeta Sidequest: cadena web/LFI/object injection/LD_PRELOAD, pivote al Registry, WAF bypass con JSON y bus CAN/UDS. Área: Boot2Root / Insane.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo de la sidequest? | <../Sidequest/009 sidequest 9 - Dashing Through the CAN-mas/009 sidequest 9 - Dashing Through the CAN-mas.md> |

### Sidequest 10: The Scaling of Mt. Ransommit

**Explicación:** Write-up dedicado en la carpeta Sidequest: ViewState, DataBus, pivotes, RBCD, bosques y cartera Shamir. Área: Active Directory / Insane.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| — | ¿Dónde está el write-up completo de la sidequest? | <../Sidequest/010 sidequest 10 - The Scaling of Mt. Ransummit/010 sidequest 10 - The Scaling of Mt. Ransummit.md> |

---

**Metodología:**

1. Índice general del evento AoC 2026 (24 días: 01-22 completos y 23-24 como plantillas)
2. Write-up diario dedicado por cada reto, con preguntas y respuestas verificadas en los días 01-22
3. Sidequests 9 y 10 documentados en la carpeta `../Sidequest/`
4. Herramientas transversales: Wireshark, nmap, Burp Suite, Gobuster, binwalk/exiftool, Hydra, SIEM, asistentes LLM y sudo

**Learning chain:** Índice -> Días 01-22 -> Plantillas 23-24 -> Sidequests 9-10

**Lección:** *El AoC 2026 recorre fundamentos de Windows/Linux y web, defensa (SIEM, forense, logs), IA (LLM/prompt injection) y explotación (SQLi, IDOR, race conditions, sudo); documentar cada día con evidencia, método y lección facilita repasar la progresión y reutilizar el conocimiento.*

**MITRE ATT&CK:**

- No aplica: documento índice de la colección Advent of Cyber 2026 (el mapeo TTP por día está en cada write-up dedicado).

**Fuente:** [TryHackMe - Advent of Cyber 2026](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
