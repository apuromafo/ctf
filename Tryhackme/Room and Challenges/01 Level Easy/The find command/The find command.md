# The find command

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Easy | Walkthrough | thefindcommand | https://tryhackme.com/room/thefindcommand | 01 Level Easy | TryHackMe | Linux, find, permisos, búsqueda de archivos, CLI | Dominio práctico del comando `find` para localizar archivos y directorios en CTFs y sistemas Linux |

---

## Contexto

Room tipo *walkthrough* enfocada en aprender a usar `find` de forma efectiva en contextos CTF. No hay VM que desplegar: el objetivo es ingresar los comandos correctos que responden a cada pregunta.

---

## Solucionario

### Task 1 — Start finding

**Explicación:** Introducción al comando `find` y su sintaxis básica: `find where what`. Si no se especifica dónde buscar, `find` recorre recursivamente el directorio de trabajo actual. También se pueden usar comodines para nombres y rutas.

Ejemplo:

```bash
touch file-1 file-2
find -name "file-*"
find -name "*1"
```

Respuestas de la tarea:

1. `No answer needed`

---

### Task 2 — Be more specific

**Explicación:** Se profundiza en los flags más comunes:
- `-type f` / `-type d` para archivos o directorios.
- `-name` para patrón exacto o con comodines (usar comillas).
- `-iname` para búsqueda case-insensitive.

Respuestas de la tarea:

1. Find all files whose name ends with ".xml"
   - `find / -type f -name "*.xml"`
2. Find all files in the /home directory (recursive) whose name is "user.txt" (case insensitive)
   - `find /home -type f -iname "user.txt"`
3. Find all directories whose name contains the word "exploits"
   - `find / -type d -name "*exploits*"`

---

### Task 3 — Know exactly what you're looking for

**Explicación:** Se incorporan criterios adicionales:
- `-user` para dueño del archivo.
- `-size` con sufijos `c` (bytes), `k` (KiB), `M` (MiB) y prefijos `-`, `+`, exacto.
- `-perm` en formato octal o simbólico (`/` y `-` para búsquedas más inclusivas).
- `-atime/-mtime/-ctime` y `-amin/-mmin/-cmin` para búsquedas por tiempo.

Respuestas de la tarea:

1. Find all files owned by the user "kittycat"
   - `find / -type f -user kittycat`
2. Find all files that are exactly 150 bytes in size
   - `find / -type f -size 150c`
3. Find all files in the /home directory (recursive) with size less than 2 KiB’s and extension ".txt"
   - `find /home -type f -size -2k -name "*.txt"`
4. Find all files that are exactly readable and writeable by the owner, and readable by everyone else (use octal format)
   - `find / -type f -perm 644`
5. Find all files that are only readable by anyone (use octal format)
   - `find / -type f -perm /444`
6. Find all files with write permission for the group "others", regardless of any other permissions, with extension ".sh" (use symbolic format)
   - `find / -type f -perm -o=w -name "*.sh"`
7. Find all files in the /usr/bin directory (recursive) that are owned by root and have at least the SUID permission (use symbolic format)
   - `find /usr/bin -type f -user root -perm -u=s`
8. Find all files that were not accessed in the last 10 days with extension ".png"
   - `find / -type f -atime +10 -name "*.png"`
9. Find all files in the /usr/bin directory (recursive) that have been modified within the last 2 hours
   - `find /usr/bin -type f -mmin -120`

---

### Task 4 — Have you found it?

**Explicación:** Cierre de la room con dos tips útiles:
- Redirigir errores para limpiar la salida: `2> /dev/null`
- Ejecutar comandos sobre resultados con `-exec`, por ejemplo: `-exec whoami \;` (potencialmente útil en escalada de privilegios).

Respuestas de la tarea:

1. `No answer needed`

---

## Metodología

1. Entender la sintaxis base `find <dónde> <qué>`.
2. Filtrar por tipo y nombre (`-type`, `-name`, `-iname`).
3. Refinar por propietario, tamaño y permisos (`-user`, `-size`, `-perm`).
4. Afinar por tiempos de acceso/modificación (`-atime`, `-mtime`, `-mmin`).
5. Limpiar salida y automatizar acciones (`2>/dev/null`, `-exec`).

## Learning Chain

Sintaxis básica de `find` ⇄ filtros por nombre/tipo ⇄ filtros por metadatos (owner/size/perm/time) ⇄ uso práctico en CTF/Linux.

## MITRE ATT&CK

- T1083 File and Directory Discovery

## Fuente

- TryHackMe — The find command: https://tryhackme.com/room/thefindcommand
- Acceso junior: https://tryhackme.com/jr/thefindcommand

---

## Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
