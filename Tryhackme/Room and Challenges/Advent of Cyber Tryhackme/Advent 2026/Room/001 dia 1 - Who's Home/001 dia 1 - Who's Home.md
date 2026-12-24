# Who's Home?

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `useraccounts-aoc2026-cynuneio91` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Windows / Sistema operativo / Event Viewer / Cuentas / Logs / Blue Team | | **Impacto** | Día 01 del AoC 2026: fundamentos de Windows, identificación de cuentas legítimas e intrusas mediante Event Viewer (Event ID 4624) y deshabilitado de la cuenta impostora |


![Icono de la sala](<001 dia 1 - Who's Home.png>)

---

**Contexto:** Día 01 del calendario Advent of Cyber 2026 ("Who's Home?"). Reto introductorio de sistemas operativos y administración de cuentas en Windows. A partir de los registros del visor de eventos hay que distinguir al empleado legítimo del mes de un nuevo interno sospechoso, revisar el inicio de sesión exitoso (Event ID 4624) y deshabilitar la cuenta impostora para obtener la flag.

---

## Solucionario

### Día 01: Who's Home?

**Explicación:** El sistema operativo es la capa de software que dice al hardware qué hacer y gestiona usuarios, procesos y permisos. En Windows, el grupo **Administrators** concede control total sobre la máquina, y **Event Viewer** permite consultar el registro de eventos; en el log de seguridad, el **Event ID 4624** registra un inicio de sesión correcto.

Para resolver el reto se revisan las cuentas y la actividad registrada: **Vihari** es el empleado del mes y **Buzz** es el nuevo interno que se hace pasar por otra persona. Tras identificar la cuenta impostora se deshabilita desde la gestión de usuarios y el sistema muestra la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What tells hardware what to do? | `operating system` |
| 2 | Which group gives an account full control of a Windows machine? | `Administrators` |
| 3 | Which tool shows a record of events on a Windows machine? | `Event Viewer` |
| 4 | What Event ID shows a successful login? | `4624` |
| 5 | Who is the Employee of the Month? | `Vihari` |
| 6 | Who is the new intern? | `Buzz` |
| 7 | What is the flag you receive after disabling the imposter’s account? | `THM{b3tt1_d4ngs_l0ck3d_0ut}` |

---

**Metodología:**

1. Identificar el rol del sistema operativo y los grupos de permisos de Windows (`Administrators`)
2. Abrir **Event Viewer** y revisar el registro de seguridad, filtrando por **Event ID 4624** (inicio de sesión correcto)
3. Correlacionar cuentas y actividad: empleado del mes (`Vihari`) frente al nuevo interno (`Buzz`)
4. Deshabilitar la cuenta impostora y capturar la flag

**Learning chain:** Sistema operativo -> cuentas y permisos -> Event Viewer (4624) -> detección de cuenta impostora -> deshabilitar cuenta -> flag

**Lección:** *La gestión de identidades y el análisis de logs de Windows son controles básicos de seguridad: revisar qué cuentas existen, con qué privilegios y cuándo inician sesión permite detectar suplantaciones y deshabilitar accesos no autorizados a tiempo.*

**MITRE ATT&CK:**

- T1078 - Valid Accounts (uso de cuentas válidas o suplantadas)
- T1087 - Account Discovery
- T1098 - Account Manipulation (deshabilitado/gestión de cuentas)
- T1562.002 - Impair Defenses: Disable Windows Event Logging (relevancia defensiva del Event ID 4624)

**Fuente:** [TryHackMe - Who's Home?](https://tryhackme.com/room/adventofcyber2026)

---

## Actividad previa: Snow Trail

**Explicación:** Antes del inicio oficial del Día 1, se propone la actividad **"Snow Trail"** (static-site, tipo medio). McSkidy recupera su oficina desierta y debe identificar qué dispositivo procesó cada pieza de evidencia: el metraje de vigilancia, el log de red, el perfil del navegador recuperado, el archivo escaneado, el dispositivo que recibió el SMS de ubicación y la clase de dispositivo que hubo que deshabilitar para detener la intrusión.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Identify the machine that processed the surveillance footage. | `workstation` |
| 2 | Identify the machine that holds the network log. | `server` |
| 3 | Identify the machine that holds the recovered browser profile. | `laptop` |
| 4 | Identify the machine that scanned the archive. | `desktop` |
| 5 | Identify the device that received the location SMS. | `mobile` |
| 6 | Identify the class of device you had to disable to stop the intrusion. | `iot-devices` |

![Icono de la sala](<snowtrail.png>)

**Metodología:** Identificar cada dispositivo según el tipo de evidencia que manejó (surveillance footage, network log, browser profile, archive scan, SMS de ubicación) y la clase de dispositivo comprometido (IoT) que debió deshabilitarse.

**Fuente:** [TryHackMe - Snow Trail](https://tryhackme.com/room/snowtrail)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
