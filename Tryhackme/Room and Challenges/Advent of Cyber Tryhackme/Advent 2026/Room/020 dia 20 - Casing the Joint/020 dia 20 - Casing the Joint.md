# Casing the Joint

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `nmap-aoc2026-qd4d569xun` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Network Enumeration / Nmap / Banner Grabbing / Service Version / Recon | | **Impacto** | Día 20 del AoC 2026: enumerar los puertos TCP abiertos del objetivo, identificar la versión del servicio en el 8080 y capturar la flag filtrada en el banner del servicio Techo-relay en el 3000 |


![Icono de la sala](<020 dia 20 - Casing the Joint.png>)

---

**Contexto:** Día 20 del calendario Advent of Cyber 2026 ("Casing the Joint"). Empieza la fase de reconocimiento activo sobre el objetivo de los bandidos: un escaneo inicial con **nmap** descubre cuatro puertos TCP abiertos, se identifica la versión del servicio en el puerto **8080** y se inspecciona el banner del servicio **Techo-relay** en el puerto **3000**, que filtra información sensible.

---

## Solucionario

### Día 20: Casing the Joint

**Explicación:** El escaneo inicial con `nmap` muestra **4** puertos TCP abiertos. El servicio del puerto **8080** informa la versión **`1.6.1`**. Al conectar con el servicio **Techo-relay** del puerto **3000** (por ejemplo con `nc` o `curl`), su banner revela la flag **`THM{b4nd1t_c0mms_l3ak3d}`**.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | How many TCP ports were open on the initial nmap scan? | `4` |
| 2 | What version string does the service on port 8080 report? | `1.6.1` |
| 3 | What flag does the Techo-relay service on port 3000 reveal in its banner? | `THM{b4nd1t_c0mms_l3ak3d}` |

---

**Metodología:**

1. Ejecutar un escaneo inicial de puertos TCP con nmap y contar los abiertos
2. Identificar los servicios y versiones con `-sV` (en especial el puerto 8080 -> `1.6.1`)
3. Conectar al puerto 3000 y leer el banner del servicio Techo-relay
4. Extraer la flag del banner

Comandos de apoyo:

```bash
nmap -Pn -sT -p- --open <IP>
nmap -Pn -sV -p 8080,3000 <IP>
nc -nv <IP> 3000
curl -v http://<IP>:3000/
```

**Learning chain:** Reconocimiento -> nmap -> puertos abiertos -> versiones -> banner grabbing -> Techo-relay -> flag

**Lección:** *La enumeración de servicios y la lectura de banners deben hacerse siempre antes de intentar explotar: una versión expuesta permite buscar vulnerabilidades conocidas y un banner mal configurado puede filtrar información confidencial. Los servicios internos no deberían mostrar datos sensibles ni estar expuestos sin necesidad.*

**MITRE ATT&CK:**

- T1046 - Network Service Discovery
- T1595 - Active Scanning
- T1592 - Gather Victim Host Information

**Fuente:** [TryHackMe - Casing the Joint](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
