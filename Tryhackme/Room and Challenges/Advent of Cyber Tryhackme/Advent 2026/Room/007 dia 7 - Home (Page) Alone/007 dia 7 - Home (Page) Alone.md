# Home (Page) Alone

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `webbasics-aoc2026-hap1rzb4an` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Web Basics / HTML / CSS / JavaScript / DNS / HTTP Headers / DevTools | | **Impacto** | Día 07 del AoC 2026: fundamentos de páginas web, inspección de código HTML/CSS/JS, resolución DNS de un dominio malicioso y análisis de una petición HTTP |


![Icono de la sala](<007 dia 7 - Home (Page) Alone.png>)

---

**Contexto:** Día 07 del calendario Advent of Cyber 2026 ("Home (Page) Alone"). Reto introductorio de tecnologías web: qué lenguaje define la estructura (HTML), cuál aporta animación e interactividad (JavaScript), cómo inspeccionar el código fuente y los estilos, y cómo analizar una conexión a un dominio malicioso (`tbfc-holiday-2026.thm`) viendo su IP, el User-Agent del navegador y el código de estado devuelto.

---

## Solucionario

### Día 07: Home (Page) Alone

**Explicación:** **HTML** define la estructura de la página mediante etiquetas; **CSS** controla la presentación (colores, fondos, tipografías) y **JavaScript** añade animación e interactividad. En la vista de código de la web de demostración, el color de fondo de la página es `#fdf6e3`.

Al analizar la conexión al dominio malicioso `tbfc-holiday-2026.thm`, la resolución devuelve la IP `10.10.87.42`; la petición del navegador envía el User-Agent `Mozilla/5.0` y el servidor responde con código de estado **200** (OK).

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What language defines the structure of web pages and uses tags like | `HTML` |
| 2 | In the demo site (View Site → The Code — What the developer sees), what is the hex value of the page’s background (e.g., #AB2CD5)? | `#fdf6e3` |
| 3 | What language can be used for web page animation and interactivity? | `JavaScript` |
| 4 | What is the IP address of the malicious tbfc-holiday-2026.thm domain? | `10.10.87.42` |
| 5 | What User-Agent header did the browser provide? | `Mozilla/5.0` |
| 6 | And what status code did the web server return? | `200` |

---

**Metodología:**

1. Revisar la página de demostración y su código fuente para diferenciar HTML, CSS y JavaScript
2. Localizar en el CSS/estilos el valor hexadecimal del fondo (`#fdf6e3`)
3. Resolver el dominio `tbfc-holiday-2026.thm` para obtener su IP (`10.10.87.42`) mediante `nslookup`/`dig` o el laboratorio
4. Inspeccionar la petición HTTP (DevTools -> Network o proxy) para leer el User-Agent (`Mozilla/5.0`) y el status code (`200`)

Comandos de apoyo:

```bash
nslookup tbfc-holiday-2026.thm
curl -i http://tbfc-holiday-2026.thm/
```

**Learning chain:** HTML/CSS/JS -> inspección de código -> resolución DNS -> petición HTTP -> headers y status code -> indicadores del dominio malicioso

**Lección:** *Entender la estructura de una web (HTML/CSS/JS) y saber leer una petición HTTP (URL, IP, User-Agent, status) permite identificar dominios sospechosos y analizar el tráfico del navegador con evidencia objetiva.*

**MITRE ATT&CK:**

- T1583.001 - Acquire Infrastructure: Domains
- T1566.002 - Phishing: Spearphishing Link
- T1071.001 - Application Layer Protocol: Web Protocols
- T1204.001 - User Execution: Malicious Link

**Fuente:** [TryHackMe - Home (Page) Alone](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
