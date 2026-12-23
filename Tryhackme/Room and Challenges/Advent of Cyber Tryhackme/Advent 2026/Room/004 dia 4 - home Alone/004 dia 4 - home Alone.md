# /home Alone

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `linuxcli-aoc2026-h0bct7wopg` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Linux / Filesystem / Home Directory / Scripts / Hidden Files / Enumeration | | **Impacto** | Día 04 del AoC 2026: explorar el directorio home de Linux, localizar archivos ocultos o scripts y extraer el secreto que contienen |


![Icono de la sala](<004 dia 4 - home Alone.png>)

---

**Contexto:** Día 04 del calendario Advent of Cyber 2026 ("/home Alone"). Reto de fundamentos de Linux centrado en el directorio `/home`: usuarios, archivos ocultos y scripts. El enunciado indica que el secreto está revelado en un archivo de script, por lo que la tarea consiste en navegar por el sistema, listar el contenido con permisos y leer el script correcto.

---

## Solucionario

### Día 04: /home Alone

**Explicación:** En Linux, el directorio personal de cada usuario suele estar en `/home/<usuario>`. Los archivos y carpetas que empiezan por punto (`.`) están ocultos y no aparecen con un `ls` normal; para verlos se usa `ls -la`. Los scripts (habitualmente con extensión `.sh`) pueden contener secretos, credenciales o pistas en texto plano, por lo que conviene enumerar el home, localizar los scripts y revisar su contenido.

Tras inspeccionar el script del reto, el secreto que revela es la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What is the secret revealed in the script file? | `THM{m3rry_chr1stm4s_mcsk1dy}` |

---

**Metodología:**

1. Acceder a la máquina Linux del reto y localizar el directorio home (`pwd`, `cd`, `ls -la`)
2. Enumerar archivos y carpetas ocultas con `ls -la` y buscar scripts con `find`
3. Leer el script candidato con `cat` o revisar su contenido con `grep`
4. Extraer el secreto/flag del script

Comandos de apoyo:

```bash
ls -la
ls -la /home
find /home -maxdepth 3 -type f -name "*.sh" 2>/dev/null
cat <archivo_script>
```

**Learning chain:** Linux filesystem -> directorio home -> archivos ocultos -> scripts -> lectura del secreto -> flag

**Lección:** *En Linux, revisar los directorios home y los archivos ocultos o scripts es una parte esencial de la enumeración: secretos, credenciales y configuraciones suelen quedar en texto plano donde el usuario no espera que sean visibles.*

**MITRE ATT&CK:**

- T1083 - File and Directory Discovery
- T1552.001 - Unsecured Credentials: Credentials In Files
- T1059.004 - Command and Scripting Interpreter: Unix Shell

**Fuente:** [TryHackMe - /home Alone](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
