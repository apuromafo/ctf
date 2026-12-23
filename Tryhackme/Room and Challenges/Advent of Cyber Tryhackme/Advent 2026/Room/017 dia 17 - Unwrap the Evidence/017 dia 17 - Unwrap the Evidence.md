# Unwrap the Evidence

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `digitalforensics-aoc2026-0hl4xr6ed8` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | File Forensics / Magic Bytes / EXIF / Steganography / Binwalk / Evidence Recovery | | **Impacto** | Día 17 del AoC 2026: reparar la cabecera de una imagen JPEG dañada, extraer metadatos EXIF/GPS, descubrir un ZIP oculto con binwalk y recuperar la nota del atacante |


![Icono de la sala](<017 dia 17 - Unwrap the Evidence.png>)

---

**Contexto:** Día 17 del calendario Advent of Cyber 2026 ("Unwrap the Evidence"). La evidencia (`grid_dump`) ha sido dañada para ocultar su contenido. El reto guía un análisis forense de archivos: determinar el tipo real con `file`, restaurar la firma de magic bytes de JPEG, leer fecha y coordenadas GPS en los metadatos, encontrar una contraseña oculta, extraer un archivo ZIP embebido con binwalk y analizar la nota recuperada.

---

## Solucionario

### Día 17: Unwrap the Evidence

**Explicación:** `file` reconoce el archivo como **`data`** porque su cabecera mágica ha sido alterada. El tipo real es **JPEG**, cuya firma inicial es **`FF D8 FF`** (y termina en `FF D9`). Restaurando esos bytes con un editor hexadecimal el archivo vuelve a abrirse como imagen.

Los metadatos indican que la operación se llamó **`OPERATION-BLACKOUT`**, la foto `grid_dump` fue tomada el **`2026:12:15 03:47:22`** y sus coordenadas GPS apuntan a **London**. Dentro del archivo hay una contraseña oculta (**`bl4ck0ut`**) y, según `binwalk`, un archivo **ZIP** embebido. La nota recuperada del ZIP menciona la IP del servidor de control de los GET Bandits (**`10.10.13.37`**) y que debe deshabilitarse el **grid lockout** para restaurar la energía.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | When you first run the file command on the evidence (before repairing it), what does the system report the file type as? | `data` |
| 2 | What type of file is the evidence? | `JPEG` |
| 3 | What is the full magic byte signature (in hex) you restored to revive the evidence file? | `FF D8 FF` |
| 4 | What did the bandits name this operation? | `OPERATION-BLACKOUT` |
| 5 | What is the original date and time the grid_dump photo was taken? (Format: YYYY:MM:DD HH:MM:SS) | `2026:12:15 03:47:22` |
| 6 | Paste the GPS coordinates into a mapping service. Which city do they point to? | `London` |
| 7 | What password did you find hidden inside the file? | `bl4ck0ut` |
| 8 | According to the binwalk output, what type of file is hidden inside the image? | `ZIP` |
| 9 | According to the recovered note, what is the IP address of the GET Bandits’ control server? | `10.10.13.37` |
| 10 | According to the note, what must be disabled to restore the power? | `grid lockout` |

---

**Metodología:**

1. Ejecutar `file` sobre la evidencia dañada y confirmar que se detecta como `data`
2. Inspeccionar los primeros bytes con un editor hexadecimal (`xxd`/HxD) y restaurar la cabecera JPEG `FF D8 FF`
3. Verificar el tipo con `file` y leer los metadatos con `exiftool` (fecha original, GPS -> Londres)
4. Buscar cadenas/contraseñas ocultas en la imagen (`strings`, `exiftool`, esteganografía)
5. Ejecutar `binwalk` para identificar el ZIP embebido y extraerlo (con la contraseña encontrada si aplica)
6. Leer la nota recuperada y anotar C2 (`10.10.13.37`) y la acción necesaria (`grid lockout`)

Comandos de apoyo:

```bash
file evidence
xxd -l 32 evidence
# restaurar los primeros bytes a FF D8 FF con editor hex
file evidence
exiftool evidence
strings -n 6 evidence | less
binwalk evidence
binwalk -e evidence
```

**Learning chain:** `file` -> magic bytes -> reparación JPEG -> EXIF/GPS -> contraseña oculta -> binwalk -> ZIP embebido -> nota -> C2 y mitigación

**Lección:** *Los magic bytes y los metadatos son evidencia forense de primer nivel: alterar una cabecera no destruye la información, y archivos aparentemente inofensivos pueden ocultar archivos comprimidos, contraseñas y notas del atacante. Documentar y preservar la evidencia original es esencial.*

**MITRE ATT&CK:**

- T1027 - Obfuscated Files or Information
- T1070 - Indicator Removal (daño/ocultación de evidencia)
- T1005 - Data from Local System
- T1486 - Data Encrypted for Impact (contexto del apagón)

**Fuente:** [TryHackMe - Unwrap the Evidence](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
