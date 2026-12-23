# Who Turned Out the Lights?

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `networktrafficanalysis-aoc2026-f9nsphgbrg` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Network Forensics / Wireshark / PCAP / HTTP / Credentials / Incident Analysis | | **Impacto** | Día 15 del AoC 2026: analizar una captura PCAP con Wireshark, seguir streams HTTP, identificar credenciales de login y descubrir cómo el atacante cortó la luz en Wareville |


![Icono de la sala](<015 dia 15 - Who Turned Out the Lights.png>)

---

**Contexto:** Día 15 del calendario Advent of Cyber 2026 ("Who Turned Out the Lights?"). Se entrega una captura de tráfico de red (`.pcap`) para investigar un apagón en Wareville. El reto repasa conceptos básicos de redes (paquete, IP, pcap), el filtrado de Wireshark (`http`), la columna Destination, el seguimiento de flujos HTTP y la búsqueda de credenciales y peticiones maliciosas.

---

## Solucionario

### Día 15: Who Turned Out the Lights?

**Explicación:** Un **paquete** es la unidad de datos que viaja por la red; las direcciones **IP** identifican origen y destino. Una grabación del tráfico es un **pcap**. En Wireshark, el filtro de visualización `http` muestra solo tráfico web y la columna **Destination** indica el equipo al que se envía cada paquete.

Al seguir el flujo HTTP del archivo de entrenamiento aparece la palabra **welcome** en el título de la página. En el login del personal, una petición es rechazada y la siguiente es aceptada con las credenciales **`townhall:gingerbread`**. El atacante usa el User-Agent **`GET-Bandits/1.0`**, solicita la página **`/admin/blackout`** y utiliza las credenciales **`gridops:black0ut`** para entrar en la administración de Wareville Power Grid. Siguiendo los streams se encuentra la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What do we call a single “envelope” of data sent across a network? | `packet` |
| 2 | What piece of information acts like the “from” and “to” address on that envelope? | `IP address` |
| 3 | What is the name for a saved recording of network traffic? (Four-letter term) | `pcap` |
| 4 | Which display filter shows only web (website) traffic? | `http` |
| 5 | In the packet list, which column tells us which computer a packet was sent to? | `Destination` |
| 6 | Using Follow HTTP Stream on the training file, what single word appears in the page title? | `welcome` |
| 7 | The staff login page rejects one request and accepts the next. What credentials does the accepted request use to log in? | `townhall:gingerbread` |
| 8 | What User-Agent is the attacker using on their requests? | `GET-Bandits/1.0` |
| 9 | What page did the attacker request to cut the power? | `/admin/blackout` |
| 10 | What credentials did the attacker use to log into the Wareville Power Grid admin page? | `gridops:black0ut` |
| 11 | Following the streams, what flag did you find? | `THM{gr1d_g03s_d4rk_1n_w4r3v1ll3}` |

---

**Metodología:**

1. Abrir el `.pcap` en Wireshark y aplicar el filtro de visualización `http`
2. Localizar la columna Destination y revisar las peticiones/respuestas HTTP
3. Usar **Follow HTTP Stream** sobre el tráfico de entrenamiento para leer el título de la página (`welcome`)
4. Inspeccionar el login del personal: comparar la petición rechazada con la aceptada y extraer `townhall:gingerbread`
5. Identificar el User-Agent del atacante (`GET-Bandits/1.0`) y sus peticiones
6. Seguir los streams del ataque: petición a `/admin/blackout` y login en la administración eléctrica con `gridops:black0ut`
7. Leer la flag en el contenido del flujo

**Learning chain:** Redes -> paquete/IP -> pcap -> filtro `http` -> Follow HTTP Stream -> credenciales y User-Agent -> petición `/admin/blackout` -> flag

**Lección:** *El tráfico HTTP sin cifrar expone credenciales, User-Agents y acciones completas. Analizar un PCAP con filtros y flujos permite reconstruir un incidente paso a paso; la defensa exige cifrado (HTTPS), minimizar privilegios de las cuentas administrativas y monitorizar accesos anómalos.*

**MITRE ATT&CK:**

- T1071.001 - Application Layer Protocol: Web Protocols
- T1078 - Valid Accounts (credenciales de `townhall` y `gridops`)
- T1190 - Exploit Public-Facing Application
- T0831 - Manipulation of Control (apagón en entorno ICS)

**Fuente:** [TryHackMe - Who Turned Out the Lights?](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
