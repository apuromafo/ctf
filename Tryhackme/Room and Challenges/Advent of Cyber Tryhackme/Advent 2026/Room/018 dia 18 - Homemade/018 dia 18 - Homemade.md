# Homemade

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `livingofftheland-aoc2026-c6bd7rx4o6` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | LOLBins / Sysmon / PowerShell / Base64 / Certutil / Scheduled Tasks / Persistence | | **Impacto** | Día 18 del AoC 2026: analizar logs de Sysmon y una cadena de abuso de binarios legítimos de Windows (LOLBins): PowerShell ofuscado, descarga con certutil y persistencia con schtasks |


![Icono de la sala](<018 dia 18 - Homemade.png>)

---

**Contexto:** Día 18 del calendario Advent of Cyber 2026 ("Homemade"). El atacante usa herramientas nativas de Windows (**LOLBins**) para pasar desapercibido: PowerShell lanzado desde `explorer.exe`, un comando Base64 que descarga un script, ejecución en memoria con `IEX`, descarga con `certutil` y persistencia mediante una tarea programada. El análisis parte de los eventos de **Sysmon**.

---

## Solucionario

### Día 18: Homemade

**Explicación:** **LOLBAS** es el proyecto que cataloga binarios legítimos de Windows (LOLBins) y sus técnicas de abuso documentadas. En el log de Sysmon, el proceso padre de `powershell.exe` es **`explorer.exe`**. Al decodificar el comando Base64, el script intenta descargar **`http://179.197.236.7/update.ps1`**, y la ejecución directa en memoria se hace con **`IEX`** (Invoke-Expression).

Para descargar el archivo a disco se abusa de `certutil` con la combinación de flags **`-urlcache -split -f`** (en lugar de gestionar certificados), dejando el archivo en **`C:\Windows\stage2.exe`**. La persistencia se logra con la utilidad nativa **`schtasks.exe`**, creando una tarea programada que se ejecuta como **`SYSTEM`**.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What is the name of the project that catalogs known Windows LOLBins and their documented abuse techniques? | `LOLBAS` |
| 2 | Which process is the parent of powershell.exe in the Sysmon log? | `explorer.exe` |
| 3 | After decoding the Base64 command, what URL does the script attempt to download from? | `http://179.197.236.7/update.ps1` |
| 4 | Which PowerShell command did the attacker use to run the downloaded script directly in memory? | `IEX` |
| 5 | What certutil flag combination is being abused here to download a file instead of caching a certificate? | `-urlcache -split -f` |
| 6 | Where is the file written to disk as a result of the command? | `C:\Windows\stage2.exe` |
| 7 | What native Windows utility is used to establish persistence in this stage? | `schtasks.exe` |
| 8 | What user context does the scheduled task run as? | `SYSTEM` |

---

**Metodología:**

1. Revisar los eventos de Sysmon y localizar la creación de `powershell.exe`; anotar el proceso padre (`explorer.exe`)
2. Extraer el comando codificado en Base64 y decodificarlo (CyberChef, PowerShell o `base64 -d`)
3. Identificar la URL de descarga del script (`http://179.197.236.7/update.ps1`) y el uso de `IEX` para ejecutarlo en memoria
4. Analizar la ejecución de `certutil` con `-urlcache -split -f` y el archivo resultante (`C:\Windows\stage2.exe`)
5. Revisar la creación de la tarea programada con `schtasks.exe` y el contexto de ejecución (`SYSTEM`)
6. Relacionar toda la cadena con el catálogo LOLBAS

**Learning chain:** Sysmon -> proceso padre -> Base64 -> URL maliciosa -> `IEX` en memoria -> `certutil` -> `stage2.exe` -> `schtasks` -> SYSTEM

**Lección:** *Los binarios firmados y legítimos de Windows también pueden ser abusados (LOLBins). Detectar cadenas como PowerShell ofuscado, `certutil -urlcache`, `IEX` y creación de tareas programadas como SYSTEM, y restringir esas herramientas, es clave para la defensa.*

**MITRE ATT&CK:**

- T1059.001 - Command and Scripting Interpreter: PowerShell
- T1140 - Deobfuscate/Decode Files or Information
- T1105 - Ingress Tool Transfer (certutil -urlcache)
- T1053.005 - Scheduled Task/Job: Scheduled Task
- T1218 - System Binary Proxy Execution (LOLBins)

**Fuente:** [TryHackMe - Homemade](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
