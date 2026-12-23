# Box Office

| **Dificultad** | Medium | **Tipo** | Sidequest (File Forensics) | **Slug** | `sq2-box-office-4npjbgdt` | | **Link** | [TryHackMe](https://tryhackme.com/room/sq2-box-office-4npjbgdt) | | **Sección** | Advent of Cyber Tryhackme / Sidequest | | **Fuente** | texto oficial THM + guía PT-BR de RenatoCDM + write-up de b0urbonn + write-up de yashbhure009 + anotaciones propias | | **Componentes** | MP4 / Atomos / ELF / Sokoban / Forense de archivos | | **Impacto** | Sidequest 2 del AoC 2026: inspeccionar la estructura interna de un MP4, reconstruir un ELF oculto en un átomo `free` y resolver el juego Sokoban embebido para obtener un código con formato `ABC-DEFGH` |

> **Icono de la sala:** no se pudo descargar el icono oficial durante la preparación (la página de la sala devolvió errores 500/checkpoint en las fuentes consultadas el 2026-12-23). No se inventa una URL; se deja constancia para añadirlo cuando esté disponible.

---

**Contexto:** El Yeti interrumpió la emisión del diner con una rima y un único archivo MP4. No hay máquina objetivo: todo el reto está en el vídeo. La pista de la sala, **"Look deep within"**, apunta a la estructura del propio contenedor, no a los fotogramas ni al audio.

---

## Solucionario

### Sidequest 2: Box Office

**Explicación:** El MP4 contiene un átomo `free` añadido después de `mdat`. Dentro hay un poema y 128 caracteres hexadecimales que empiezan por `7f454c46` (`\x7fELF`), el tamaño exacto de una cabecera ELF de 64 bits. Al copiar el vídeo y sobrescribir sus primeros 64 bytes con esa cabecera se obtiene un ELF ejecutable: un Sokoban de terminal. Al resolver el tablero y leer la fila de casillas con las cajas colocadas se obtiene el código de la sala.

#### 1. Obtener y reconocer el vídeo

Descarga el MP4 desde **Download Task Files** y haz un triaje inicial:

```bash
mkdir -p ~/sq2-box-office && cd ~/sq2-box-office
file mensagem.mp4
ffprobe -v error -show_entries format=duration,size:stream=index,codec_type,codec_name -of json mensagem.mp4
exiftool mensagem.mp4
strings -a -t d mensagem.mp4 | grep -A5 'A video I leave'
```

- El vídeo es H.264 + AAC, de unos 46 segundos; no hay código visible en los fotogramas, el audio ni los metadatos.
- Al final del archivo hay una cadena con un poema sobre cambiar los primeros bytes y un **ELF**.

#### 2. Localizar el átomo `free` y la cabecera ELF

Un MP4 es una secuencia de cajas/átomos: 4 bytes de tamaño, 4 bytes de tipo y contenido. Un recorrido de los átomos superiores muestra un `free` inesperado de unos 7,5 KB después de `mdat`:

```python
import struct

d = open("mensagem.mp4", "rb").read()
off = 0
while off < len(d):
    size, typ = struct.unpack(">I4s", d[off:off + 8])
    print(typ, off, size)
    off += size
```

El poema indica que hay que reemplazar los primeros 64 bytes del vídeo por la cabecera hexadecimal que le sigue. La cadena empieza por `7f454c46` y tiene 128 caracteres hex (64 bytes).

#### 3. Reconstruir el ELF

El script [scripts/sq2_reconstruir_elf.py](scripts/sq2_reconstruir_elf.py) localiza la línea hexadecimal en el átomo `free` y sobrescribe los primeros 64 bytes de una **copia** del vídeo:

```bash
python3 scripts/sq2_reconstruir_elf.py mensagem.mp4 video-recuperado.elf
file video-recuperado.elf
readelf -h -l video-recuperado.elf
chmod +x video-recuperado.elf
./video-recuperado.elf
```

El resultado es un ELF x86-64 estáticamente enlazado; el vídeo original queda intacto. Antes de ejecutarlo en una máquina propia, audita sus llamadas al sistema: solo usa `ioctl`/`read`/`write`/`nanosleep`/`exit` para dibujar el juego en terminal.

#### 4. Resolver el Sokoban

- Controles: `WASD` o flechas para mover `@`; `U` o `Z` para deshacer; `R` para reiniciar; `Q` para salir.
- Objetivo: colocar las cajas `A`, `B`, `C`, `D` sobre sus casillas, dejando las posiciones finales en orden `A < B < C < D` de izquierda a derecha.
- La fila superior de casillas forma `BCD FGHIJ`; al colocar las cajas, la fila leída de izquierda a derecha (con la caja tapando la letra de su casilla) produce el código `BCA-BGHCD`.

El [resolvedor](scripts/sq2_resolver_sokoban.py) hace una búsqueda en anchura sobre posiciones de jugador y cajas (unos 357 000 estados, 32 empujes) y guarda la secuencia en `movimentos.txt`:

```bash
python3 scripts/sq2_resolver_sokoban.py
wc -c movimentos.txt
```

El [auxiliar de ejecución](scripts/sq2_jogar_sokoban.py) envía los movimientos uno a uno por un pseudo terminal (enviar todo el bloque de golpe no funciona) y lee la fila final:

```bash
python3 scripts/sq2_jogar_sokoban.py video-recuperado.elf movimentos.txt
```

El código de ocho letras con el patrón `ABC-DEFGH` es **`BCA-BGHCD`**.

- Tablero final: casillas `B C D | F G H I J`; posiciones de cajas `A -> (36, 6)`, `B -> (38, 6)`, `C -> (41, 6)`, `D -> (42, 6)`.
- Lectura: `BCA-BGHCD`.

---

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What is the code hidden in the video? (formato `ABC-DEFGH`) | `BCA-BGHCD` |
| 2 | Pregunta informativa de confirmación | `Check` |

---

**Metodología:**

1. Descargar el MP4 y descartar metadatos, audio y fotogramas con `file`, `ffprobe`, `exiftool` y `strings`
2. Recorrer los átomos MP4 y localizar el átomo `free` añadido tras `mdat`
3. Leer el poema y extraer los 128 caracteres hex que empiezan por `7f454c46`
4. Copiar el vídeo y sobrescribir sus primeros 64 bytes con la cabecera ELF
5. Ejecutar el ELF en un entorno de análisis y reconocer el Sokoban
6. Resolver el tablero con búsqueda en anchura y leer la fila de casillas `BCA-BGHCD`

Scripts de apoyo: `scripts/sq2_reconstruir_elf.py`, `scripts/sq2_resolver_sokoban.py` y `scripts/sq2_jogar_sokoban.py`.

**Learning chain:** MP4 → átomos (`free` tras `mdat`) → poema + cabecera ELF en hex → sobrescribir 64 bytes → ELF ejecutable → Sokoban → BFS de empujes → fila de casillas → `BCA-BGHCD`

**Lección:** *Los contenedores multimedia tienen una estructura que los reproductores ignoran en gran parte: un átomo `free` puede transportar carga útil sin afectar a la reproducción. Para analizar binarios extraídos de retos hay que inspeccionarlos estáticamente antes de ejecutarlos y trabajar siempre sobre copias del archivo original. Un polyglot demuestra que la extensión y el formato visible no definen todo el contenido de un archivo.*

**MITRE ATT&CK:**

- T1027 - Obfuscated Files or Information
- T1140 - Deobfuscate/Decode Files or Information
- T1027.009 - Obfuscated Files or Information: Embedded Payloads

**Fuente:** [TryHackMe - Box Office](https://tryhackme.com/room/sq2-box-office-4npjbgdt) · [Guía PT-BR de RenatoCDM](https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/main/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-02-box-office.md) · [Write-up de b0urbonn](https://github.com/b0urbonn/advent-2026-tryhackme-sq2-box-office) · [Write-up de yashbhure009](https://github.com/yashbhure009/AdventOfCyber2026)

---

## ?? Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
