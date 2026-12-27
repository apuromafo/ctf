# AV Glamour Gown — Web Security CTF

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Medium | Room | avglamourgownwebsecurityctf | https://tryhackme.com/jr/avglamourgownwebsecurityctf | 02 Level Medium | TryHackMe / GitHub | Flask, SQL Injection, Reflected XSS, Stored XSS, IDOR, Path Traversal, Unsafe File Upload | Explotación de vulnerabilidades OWASP Top 10 |

---

## Contexto

**AV Glamour Gown** es una aplicación web intencionalmente vulnerable desarrollada en Flask, diseñada para practicar la identificación y explotación de vulnerabilidades del OWASP Top 10 en un entorno educativo y aislado. Contiene fallos de inyección SQL, XSS (reflejado y almacenado), IDOR/control de acceso roto, traverso de directorios y subida insegura de archivos.

La aplicación corre en Flask y usa SQLite como base de datos. Incluye cuentas de prueba con credenciales conocidas: `admin/admin`, `alice/alice123`, `bob/bob123`, `windy_magon/windy123`, `james_karloe/james123`.

---

## Solucionario

### Task 1 — Introduction

**Explicación:** Presentación de la sala, objetivos de aprendizaje y alcance de seguridad. Se indica que el laboratorio es intencionalmente vulnerable y que solo debe usarse en entornos aislados con fines educativos.

Respuestas de la tarea:

1. `No answer needed`

---

### Task 2 — Recon & Mapping

**Explicación:** Se debe navegar por el sitio, inspeccionar el código fuente y buscar valores de `href=` y `action=` en el navbar y páginas de productos para identificar los parámetros controlados por el usuario.

Siguiendo el hint ("Look at the navbar and product pages..."), los parámetros identificados son:

| Parámetro | Contexto | Subcontexto |
|-----------|----------|-------------|
| `username` | login | — |
| `password` | login | — |
| `content` | product | comment |
| `path` | view | — |
| `file` | upload | — |

Respuestas de la tarea:

1. `username (login), password (login), content (product) (comment), path (view), file (upload)`

---

### Task 3 — Login SQLi

**Explicación:** El endpoint `/login` construye una consulta SQL concatenando directamente la entrada del usuario:

```sql
SELECT id, username FROM users WHERE username = '<user>' AND password = '<pass>'
```

Esto permite un bypass de autenticación usando un payload tipo tautología `OR 1=1 --`. Tras iniciar sesión exitosamente con inyección SQL, se accede al endpoint `/flag/sqli` para obtener la bandera.

Respuestas de la tarea:

1. `THM{sqli_login_bypass_success}`

---

### Task 4 — Search : Reflected XSS

**Explicación:** El buscador en la navbar (`<form action="/search" method="get">`, parámetro `q`) refleja la entrada del usuario sin sanitizar en `<h2>Search results for "{{ q }}"</h2>`. Al buscar un payload que contenga `<script` (por ejemplo `<script>alert("script")</script>`), el servidor activa `trigger_flag_xss` y emite un `alert('XSS in search: THM{reflected_xss_comment_pop_executed}')` en la respuesta.

El hint indica específicamente probar buscando la palabra `script`. Verificado contra el contenedor Docker local en `http://127.0.0.1:5003/search?q=%3Cscript%3Ealert(%22script%22)%3C%2Fscript%3E`.

Respuestas de la tarea:

1. `THM{reflected_xss_comment_pop_executed}`

---

### Task 5 — Stored XSS via Comments

**Explicación:** En la página de detalle de un producto (`/product/<id>`) existe un formulario de comentarios. El contenido se almacena en la base de datos y se renderiza sin escapar usando el filtro `|safe` en Jinja2, lo que permite almacenar un payload `<script>` que se ejecuta cada vez que se carga la página del producto.

Se debe loguear con una cuenta de prueba, publicar un comentario con un `<script>` que obtenga `/flag/xss`, y recargar la página para ejecutar el XSS almacenado.

Respuestas de la tarea:

1. `THM{stored_xss_comment_pop_executed}`

---

### Task 6 — IDOR: View Another User’s Profile

**Explicación:** La ruta `/profile/<int:user_id>` no implementa ningún control de autorización. Cualquier usuario autenticado puede cambiar el `user_id` en la URL para ver el perfil de otro usuario (por ejemplo, el administrador con `id=3`). Esto es un clásico Insecure Direct Object Reference (IDOR) mapeado a OWASP A01:2021 Broken Access Control.

Respuestas de la tarea:

1. `THM{insecure_direct_object_reference_profile}`

---

### Task 7 — Path Traversal: Read a Sensitive File

**Explicación:** La ruta `/view?path=<archivo>` lee archivos uniendolos al directorio base sin validar la ruta. Permite acceder a archivos sensibles mediante traverso de directorios, como `../app.py` o `../database.db`. Al solicitar `app.py`, la aplicación devuelve el código fuente y la bandera expuesta.

Respuestas de la tarea:

1. `THM{directory_traversal_exposed_sensitive_file}`

---

### Task 8 — Unsafe File Upload

**Explicación:** La ruta `/upload` permite subir archivos sin validar la extensión ni el nombre del archivo. Aunque las extensiones de imagen (`.png`, `.jpg`, `.jpeg`) se guardan normalmente, cualquier otro tipo de archivo (`.txt`, `.php`, `.html`) también se acepta y se sirve desde `/uploads/<nombre>`, lo que permite subir y ejecutar/acceder a archivos arbitrarios.

Respuestas de la tarea:

1. `THM{arbitrary_file_upload_and_execute}`

---

## Metodología

```
Recon (navbar, view-source, href= / action=)
    ⇓
Identificación de parámetros controlados por el usuario
    ⇓
Task 3: SQLi en /login  → THM{sqli_login_bypass_success}
Task 4: Reflected XSS en /search?q= → THM{reflected_xss_comment_pop_executed}
Task 5: Stored XSS en /product/<id> comentarios → THM{stored_xss_comment_pop_executed}
Task 6: IDOR en /profile/<id> → THM{insecure_direct_object_reference_profile}
Task 7: Path Traversal en /view?path= → THM{directory_traversal_exposed_sensitive_file}
Task 8: Unsafe File Upload en /upload → THM{arbitrary_file_upload_and_execute}
```

## Learning Chain

Recon de endpoints ⇄ SQLi login bypass ⇄ XSS reflejado en search ⇄ XSS almacenado en comentarios ⇄ IDOR en perfiles ⇄ Path traversal en `/view` ⇄ Subida insegura de archivos.

## MITRE ATT&CK

- T1190 Exploit Public-Facing Application (SQLi, XSS, Path Traversal, Unsafe Upload)
- T1059.007 JavaScript (XSS)
- T1083 File and Directory Discovery (Path Traversal)
- T1213.002 Information from Repositories (source disclosure via `/view?path=app.py`)
- T1068 Exploitation for Privilege Escalation (IDOR → acceso a perfil de administrador)

## Fuente

- TryHackMe — AV Glamour Gown — Web Security CTF: https://tryhackme.com/jr/avglamourgownwebsecurityctf
- Repositorio fuente: https://github.com/SamarasingheAVAV/ctf2
- Código fuente local: `app.py`, `templates/`, `requirements.txt`, `database.db`

---

## Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.

---

## Despliegue en Docker (opcional / local)

Se agregaron los archivos necesarios para desplegar la app localmente con Docker:

- `Dockerfile` — Imagen basada en `python:3.11-slim`, instala dependencias y expone el puerto 5003.
- `docker-compose.yml` — Levanta el servicio en `http://localhost:5003` con volúmenes para `database.db` y `uploads`.
- `.dockerignore` — Excluye caché, entornos virtuales y logs.

Comandos:

```bash
docker compose up -d
docker compose down
```

Verificación rápida de las banderas con la app desplegada en `http://127.0.0.1:5003`:

```powershell
# Task 3 (SQLi Login): flag
Invoke-WebRequest http://127.0.0.1:5003/flag/sqli
# Task 4 (Reflected XSS en /search?q=)
$u='http://127.0.0.1:5003/search?q=' + [System.Uri]::EscapeDataString('<script>alert("script")</script>')
Invoke-WebRequest $u
# Task 5 (Stored XSS): flag
Invoke-WebRequest http://127.0.0.1:5003/flag/xss
# Task 6 (IDOR): flag
Invoke-WebRequest http://127.0.0.1:5003/flag/idor
# Task 7 (Path Traversal): flag y código fuente expuesto
Invoke-WebRequest 'http://127.0.0.1:5003/view?path=app.py'
# Task 8 (Unsafe Upload): flag
Invoke-WebRequest http://127.0.0.1:5003/flag/upload
```

`app-source/` contiene el código fuente completo clonado de https://github.com/SamarasingheAVAV/ctf2 (`app.py`, `templates/`, `Dockerfile`, `docker-compose.yml`, `requirements.txt`, `database.db`, `uploads/`).

> ⚠️ Esta aplicación es intencionalmente insegura. No exponer a internet.
