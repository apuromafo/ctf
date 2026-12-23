# Open House

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `osint-aoc2026-ux3m6ejgdy` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | OSINT / Web Recon / robots.txt / Metadata / Identidad | | **Impacto** | Día 05 del AoC 2026: reconocimiento web pasivo con robots.txt y metadatos de un informe para identificar a un miembro del personal del Gazette |


![Icono de la sala](<005 dia 5 - Open House.png>)

---

**Contexto:** Día 05 del calendario Advent of Cyber 2026 ("Open House"). El reto introduce el reconocimiento web y OSINT: un archivo `robots.txt` revela rutas que el propietario intenta ocultar a los buscadores y los metadatos de un informe publicado filtran el nombre de usuario del autor. A partir de ese username hay que identificar a qué miembro de la plantilla del Gazette pertenece.

---

## Solucionario

### Día 05: Open House

**Explicación:** `robots.txt` es el archivo que indica a los rastreadores de motores de búsqueda qué rutas no deben indexar; **no es un control de acceso** y cualquiera puede leerlo, por lo que a menudo revela paneles, copias de seguridad o directorios internos. Por otro lado, los documentos publicados pueden incluir metadatos (autor, nombre de usuario, software, fechas): al inspeccionar el informe aparece el username `jfrostwood`, que corresponde a **Jamie Frostwood**, miembro del personal del Gazette.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What is the name of the file that tells search engines which pages to skip? | `robots.txt` |
| 2 | Which username is stored in the report’s metadata? | `jfrostwood` |
| 3 | Which member of Gazette staff does that username belong to? | `Jamie Frostwood` |

---

**Metodología:**

1. Reconocimiento web: solicitar `/robots.txt` y revisar las rutas listadas
2. Localizar el informe publicado y descargarlo
3. Inspeccionar los metadatos del documento (propiedades del archivo, `exiftool`, cadenas visibles) para extraer el autor/username
4. Correlacionar `jfrostwood` con la lista de personal del Gazette

Comandos de apoyo:

```bash
curl -s http://<objetivo>/robots.txt
exiftool informe.*
strings informe.* | grep -iE "author|creator|user|jfrostwood"
```

**Learning chain:** Reconocimiento web -> robots.txt -> descarga de informe -> metadatos -> username -> identificación del empleado

**Lección:** *`robots.txt` y los metadatos de documentos son fuentes pasivas de inteligencia: ocultar una ruta a los buscadores no la protege, y publicar archivos sin limpiar sus propiedades puede exponer identidades y usuarios internos.*

**MITRE ATT&CK:**

- T1595 - Active Scanning (enumeración de rutas web)
- T1595.003 - Wordlist Scanning
- T1589.003 - Gather Victim Identity Information: Employee Names
- T1596 - Search Open Technical Databases (metadatos públicos)

**Fuente:** [TryHackMe - Open House](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
