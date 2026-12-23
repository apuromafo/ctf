# Behind Every Door

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `directorybruteforcing-aoc2026-x8fj2k4rqp` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Web Enumeration / Directory Brute-forcing / Gobuster / Sensitive Files / Admin Panel | | **Impacto** | Día 08 del AoC 2026: descubrir un panel de administración oculto mediante fuerza bruta de directorios con Gobuster, leer una credencial expuesta en config.env y acceder al dashboard |


![Icono de la sala](<008 dia 8 - Behind Every Door.png>)

---

**Contexto:** Día 08 del calendario Advent of Cyber 2026 ("Behind Every Door"). Se introduce el **directory brute-forcing**: lanzar un diccionario de nombres de archivos y carpetas contra un sitio web para encontrar recursos que el desarrollador no enlazó públicamente. El reto pide localizar el panel de administración con Gobuster, aprovechar un archivo de configuración expuesto y entrar al dashboard.

---

## Solucionario

### Día 08: Behind Every Door

**Explicación:** Cuando un recurso no está enlazado en la web pero sí publicado en el servidor, un atacante puede descubrirlo probando nombres comunes. Con **Gobuster** (o herramientas similares como Feroxbuster/ffuf) se encuentra el panel oculto **`/admin`**. Dentro o junto a él aparece un archivo `config.env` que expone la contraseña de administrador **`Gazette2026!`**.

Al iniciar sesión en el panel con esas credenciales, el dashboard muestra la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What do we call it when a tool automatically tries thousands of possible folder or file names on a website to find ones the developer didn’t link publicly? | `directory brute-forcing` |
| 2 | What is the path of the hidden admin panel that Gobuster discovered? | `/admin` |
| 3 | What is the admin password disclosed in the config.env file? | `Gazette2026!` |
| 4 | What is the flag value after logging in to the admin panel’s dashboard? | `THM{WEBSITE_HACKED001}` |

---

**Metodología:**

1. Reconocimiento del sitio y elección de una wordlist de directorios/archivos
2. Ejecutar Gobuster contra el objetivo para descubrir rutas no enlazadas
3. Acceder a `/admin` y localizar el archivo `config.env` expuesto
4. Extraer la contraseña de administrador y autenticarse en el panel
5. Leer la flag en el dashboard

Comandos de apoyo:

```bash
gobuster dir -u http://<objetivo> -w /usr/share/wordlists/dirb/common.txt -x env,txt,php,html
curl -s http://<objetivo>/admin/config.env
```

**Learning chain:** Enumeración web -> directory brute-forcing -> Gobuster -> /admin -> config.env -> credenciales -> login -> flag

**Lección:** *Ocultar una ruta no es seguridad: cualquier archivo servido públicamente puede encontrarse con enumeración. Los secretos nunca deben estar en archivos de configuración accesibles desde la web y los paneles de administración deben protegerse con autenticación robusta y controles de acceso.*

**MITRE ATT&CK:**

- T1595.003 - Active Scanning: Wordlist Scanning
- T1190 - Exploit Public-Facing Application
- T1078 - Valid Accounts
- T1552.001 - Unsecured Credentials: Credentials In Files

**Fuente:** [TryHackMe - Behind Every Door](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
