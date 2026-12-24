# Advent 2026 Sidequest

| **Dificultad** | N/A | **Tipo** | Guía/Índice (Evento Advent of Cyber 2026 - Side Quests) | **Slug** | `readme` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme / Sidequest | | **Fuente** | texto oficial THM + guías PT-BR de RenatoCDM + write-ups de referencia + anotaciones propias | | **Componentes** | side quests / índice / write-ups | | **Impacto** | Documento índice de los Side Quests de AoC 2026: lista los 10 side quests con sus write-ups dedicados, iconos oficiales, scripts de apoyo y notas de autoría/fuente |

---

**Contexto:** Página índice del evento **Advent of Cyber 2026 Side Quests**. Contiene los 10 side quests de la edición 2026, cada uno con su propia carpeta `NNN sidequest N - Título/` que incluye el write-up (contexto, solucionario, metodología, cadena de aprendizaje, lección y técnicas MITRE ATT&CK) y el icono oficial de la sala descargado junto a él. Los sidequests 9 y 10 ya estaban armados en este repositorio; se movieron a su nueva numeración conservando su contenido, `img\` y `scripts\`.

**Tabla de contenidos / Table of contents**

- Sidequest 1 [The Unwinnable Game](#sidequest-1-the-unwinnable-game)
- Sidequest 2 [Box Office](#sidequest-2-box-office)
- Sidequest 3 [Doctor's Orders](#sidequest-3-doctors-orders)
- Sidequest 4 [Hand-Me-Down](#sidequest-4-hand-me-down)
- Sidequest 5 [Silent Night](#sidequest-5-silent-night)
- Sidequest 6 [The Matryoshka](#sidequest-6-the-matryoshka)
- Sidequest 7 [Peak 404](#sidequest-7-peak-404)
- Sidequest 8 [The Stream](#sidequest-8-the-stream)
- Sidequest 9 [Dashing Through the CAN-mas](#sidequest-9-dashing-through-the-can-mas)
- Sidequest 10 [The Scaling of Mt. Ransummit](#sidequest-10-the-scaling-of-mt-ransummit)

---

## Tabla de Sidequests

| # | Sidequest | Título | Dificultad | Tipo | Puntos | Slug | Write-up | Icono |
|---|-----------|--------|------------|------|--------|------|----------|-------|
| 1 | Sidequest 1 | The Unwinnable Game | Easy | Boot2Root | 30 | `sq1-the-unwinnable-game-se4d` | <001 sidequest 1 - The Unwinnable Game/001 sidequest 1 - The Unwinnable Game.md> | <001 sidequest 1 - The Unwinnable Game/001 sidequest 1 - The Unwinnable Game.png> |
| 2 | Sidequest 2 | Box Office | Medium | File Forensics | 60 | `sq2-box-office-4npjbgdt` | <002 sidequest 2 - Box Office/002 sidequest 2 - Box Office.md> | — |
| 3 | Sidequest 3 | Doctor's Orders | Medium | OSINT + Priv Esc | 60 | `sq3-doctors-orders-4dtbmvsp` | <003 sidequest 3 - Doctor's Orders/003 sidequest 3 - Doctor's Orders.md> | <003 sidequest 3 - Doctor's Orders/003 sidequest 3 - Doctor's Orders.png> |
| 4 | Sidequest 4 | Hand-Me-Down | Medium | Windows Reverse Engineering | 60 | `sq4-hand-me-down-t18` | <004 sidequest 4 - Hand-Me-Down/004 sidequest 4 - Hand-Me-Down.md> | — |
| 5 | Sidequest 5 | Silent Night | Hard | Forensics | 120 | `sq5-silent-night-h2rt6drm` | <005 sidequest 5 - Silent Night/005 sidequest 5 - Silent Night.md> | <005 sidequest 5 - Silent Night/005 sidequest 5 - Silent Night.png> |
| 6 | Sidequest 6 | The Matryoshka | Hard | Boot 2 Root + Nesting | 90 | `sq6-the-matryoshka-h34s` | <006 sidequest 6 - The Matryoshka/006 sidequest 6 - The Matryoshka.md> | <006 sidequest 6 - The Matryoshka/006 sidequest 6 - The Matryoshka.png> |
| 7 | Sidequest 7 | Peak 404 | Hard | Boot2Root | 90 | `sq7-peak404-hb8ahdfo` | <007 sidequest 7 - Peak 404/007 sidequest 7 - Peak 404.md> | <007 sidequest 7 - Peak 404/007 sidequest 7 - Peak 404.png> |
| 8 | Sidequest 8 | The Stream | Hard | AI & Cloud | 90 | `sq8-the-stream-z3rx` | <008 sidequest 8 - The Stream/008 sidequest 8 - The Stream.md> | <008 sidequest 8 - The Stream/008 sidequest 8 - The Stream.png> |
| 9 | Sidequest 9 | Dashing Through the CAN-mas | Insane | Boot2Root | 120 | `sq9-dashing-through-the-canmas-gffgrw` | <009 sidequest 9 - Dashing Through the CAN-mas/009 sidequest 9 - Dashing Through the CAN-mas.md> | <009 sidequest 9 - Dashing Through the CAN-mas/009 sidequest 9 - Dashing Through the CAN-mas.png> |
| 10 | Sidequest 10 | The Scaling of Mt. Ransummit | Insane | Network | 120 | `sq10-the-scaling-of-mt-ransummit-3d4r` | <010 sidequest 10 - The Scaling of Mt. Ransummit/010 sidequest 10 - The Scaling of Mt. Ransummit.md> | <010 sidequest 10 - The Scaling of Mt. Ransummit/010 sidequest 10 - The Scaling of Mt. Ransummit.png> |

> **Nota sobre iconos:** los iconos oficiales de SQ1, SQ3, SQ5, SQ6, SQ7, SQ8, SQ9 y SQ10 se descargaron del CDN de TryHackMe (`cdn-images.tryhackme.com/room-icons/...`). Los de SQ2 y SQ4 no pudieron obtenerse durante la preparación (la página de la sala devolvió errores 500/checkpoint); se deja constancia para añadirlos cuando estén disponibles. No se inventó ninguna URL.

---

## Sidequest 1: The Unwinnable Game

**Explicación:** Cypher Creek lleva cinco años secuestrado por un portal de rescate que propone un juego imposible: si lo ganas, recuperas los archivos del pueblo. La máquina expone SSH en el puerto 22 y un portal web en el 31337. El objetivo es encadenar cinco flags: abrir el cofre del portal, obtener acceso al servicio de recuperación, encontrar las notas del relay, derivar la contraseña de la cuenta de mantenimiento y alcanzar la prueba protegida por root.

Área: Boot2Root / Easy.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| — | ¿Dónde está el write-up completo? | <001 sidequest 1 - The Unwinnable Game/001 sidequest 1 - The Unwinnable Game.md> |

Scripts de apoyo: `scripts/sq1_recuperar.py`.

---

## Sidequest 2: Box Office

**Explicación:** El Yeti interrumpió la emisión del diner con una rima y un único archivo MP4. No hay máquina objetivo: todo el reto está en el vídeo. La pista de la sala, "Look deep within", apunta a la estructura del propio contenedor. El MP4 contiene un átomo `free` con un poema y una cabecera ELF embebida que, al reconstruirse, revela un Sokoban de terminal. Al resolver el tablero se obtiene un código con formato `ABC-DEFGH`.

Área: File Forensics / Medium.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| — | ¿Dónde está el write-up completo? | <002 sidequest 2 - Box Office/002 sidequest 2 - Box Office.md> |

Scripts de apoyo: `scripts/sq2_reconstruir_elf.py`, `scripts/sq2_resolver_sokoban.py`, `scripts/sq2_jogar_sokoban.py`.

---

## Sidequest 3: Doctor's Orders

**Explicación:** El Sheriff Hashley pide ayuda para averiguar qué le pasa al Dr. Will de la Cypher Creek Clinic. La investigación atraviesa publicaciones en redes sociales del pueblo, un perfil oculto, un console DICOM (RadiantView Modality Console) y el servidor Orthanc de la clínica. La sala pide tres respuestas: el AE Title del PACS, la prueba de usuario (`user.txt`) y la prueba de administrador (`root.txt`).

Área: OSINT + Priv Esc / Medium.

> **Nota:** las flags de usuario y root aparecen redactadas en las fuentes públicas consultadas (`THM{th1...}` / `THM{d4s...}`); los valores exactos deben leerse de tu propia instancia activa de la sala.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What is the AE title? | `CCPACS7QK2XM4RT9` |
| 2 | What is the user.txt flag? | `THM{...}` (leer en tu instancia) |
| 3 | What is the root.txt flag? | `THM{...}` (leer en tu instancia) |

| — | ¿Dónde está el write-up completo? | <003 sidequest 3 - Doctor's Orders/003 sidequest 3 - Doctor's Orders.md> |

Scripts de apoyo: `scripts/sq3_dicom_store.py`.

---

## Sidequest 4: Hand-Me-Down

**Explicación:** El servicio de salud del dispositivo `TimberlineDHS` ejecuta una DLL (`TimberlineHealthCore`) dentro de `svchost.exe` como LocalSystem. Un crash dump contiene la clave de licencia (primer flag) y la DLL del servicio. Al crear `TDHADEBUG.log`, el servicio carga `TimberlineHealthExt.dll` y lanza el aplicativo de bandeja `TimberlineHealthTray.exe /debug`, que hereda un handle con acceso total al proceso SYSTEM. Ese handle permite lanzar un proceso hijo con el padre SYSTEM y leer la flag de administrador.

Área: Windows Reverse Engineering / Medium.

> **Nota:** la flag de root aparece truncada en las fuentes públicas (`THM{4_d00r_k3pt_0p3n_f0r_y...}`); el valor exacto debe leerse de tu propia instancia.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What is the monitoring agent's licence key? | `THM{cr4sh_dump5_n3v3r_f0rg3t}` |
| 2 | What is the root flag? | `THM{4_d00r_k3pt_0p3n_f0r_y...}` (truncado en fuentes públicas) |

| — | ¿Dónde está el write-up completo? | <004 sidequest 4 - Hand-Me-Down/004 sidequest 4 - Hand-Me-Down.md> |

Scripts de apoyo: `scripts/sq4_modules.py`, `scripts/sq4_recover.py`, `scripts/sq4_fix_pe.py`, `scripts/sq4_parent.c`, `scripts/sq4_root.ps1`.

---

## Sidequest 5: Silent Night

**Explicación:** La investigación combina una imagen de memoria de Windows con una captura de red. El programa `DepotView.exe` revela el dominio consultado por la víctima, pero la clave necesaria para abrir la respuesta del servidor queda en la DLL `VERSION.dll` cargada por el programa. El tráfico TLS usa una clave RSA débil, cuyos factores pueden recuperarse por Fermat.

Área: Forensics / Hard.

> **Nota:** la flag completa aparece como `THM{Th3...}` en las fuentes; el valor exacto debe leerse de tu propia instancia.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What is the flag? | `THM{Th3...}` (leer en tu instancia) |

| — | ¿Dónde está el write-up completo? | <005 sidequest 5 - Silent Night/005 sidequest 5 - Silent Night.md> |

Scripts de apoyo: `scripts/sq5_recover.py`.

---

## Sidequest 6: The Matryoshka

**Explicación:** La cadena atraviesa seis capas —portal vulnerable, pipeline de telemetría, shell restringido, red administrativa, cofre del host y servicio Redis aislado— para obtener seis flags. Cada capa entrega una flag independiente.

Área: Boot 2 Root + Nesting / Hard.

> **Nota:** la guía oficial presenta las seis flags como `THM{...}` con el texto completo omitido ("Este guía omite las respuestas completas para preservar el ejercicio"); los valores exactos deben leerse de tu propia instancia.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Through the first wall | `THM{...}` (leer en tu instancia) |
| 2 | Feed the stream and see what it builds | `THM{...}` (leer en tu instancia) |
| 3 | A shell that isn't a shell | `THM{...}` (leer en tu instancia) |
| 4 | Out of the box | `THM{...}` (leer en tu instancia) |
| 5 | Past the last wall | `THM{...}` (leer en tu instancia) |
| 6 | The one service standing all alone | `THM{...}` (leer en tu instancia) |

| — | ¿Dónde está el write-up completo? | <006 sidequest 6 - The Matryoshka/006 sidequest 6 - The Matryoshka.md> |

---

## Sidequest 7: Peak 404

**Explicación:** El desafío divide la escalada entre los caminos RED y BLUE y exige intercambio de datos entre ambos. Cada capa entrega un "permit" guardado como texto tras el chunk `IEND` de un PNG; los permits se canjean en el Permit Office desde el IP del camino correspondiente.

Área: Boot2Root / Hard.

> **Nota sobre discrepancias entre fuentes:** dos write-ups públicos difieren en la flag 3 (`peak404_camp_red_6cdb89b25060` vs `peak404_camp_red_6cdb09b25060`) y la flag 6 (`peak404_blue_rope_engineer_e38359c97d46` vs `peak404_blue_rope_engineer_e30359c97d46`). Las fuentes consultadas no permiten dirimir cuál corresponde a cada instancia activa; lee el valor exacto de tu propia sala.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What is the RED path's base permit flag? | `THM{...}` (leer en tu instancia) |
| 2 | What is the BLUE path's base permit flag? | `THM{...}` (leer en tu instancia) |
| 3 | What is the Camp Red permit flag? | `THM{...}` (ver nota de discrepancia) |
| 4 | What is the Camp Blue permit flag? | `THM{...}` (leer en tu instancia) |
| 5 | What is the High Camp Red flag (engineer-red)? | `THM{...}` (leer en tu instancia) |
| 6 | What is the High Camp Blue flag (engineer-blue)? | `THM{...}` (ver nota de discrepancia) |
| 7 | What is the summit flag? | `THM{...}` (leer en tu instancia) |

| — | ¿Dónde está el write-up completo? | <007 sidequest 7 - Peak 404/007 sidequest 7 - Peak 404.md> |

Scripts de apoyo: `scripts/sq7_md5ext.py`, `scripts/sq7_blue_sqli.py`, `scripts/sq7_maint_pid_race.c`, `scripts/sq7_keylock_schedule.py`, `scripts/sq7_keylock_turn.py`, `scripts/sq7_keylock_blue_note.py`, `scripts/sq7_keylock_final_abort.py`.

---

## Sidequest 8: The Stream

**Explicación:** La cadena comienza en el rastreador de problemas del Stream Works, pasa por una identidad federada en Azure y por un acceso temporal de prestador de servicio en Azure DevOps, cruza una relación de confianza con AWS y termina en la recuperación del libro de registros de la ciudad.

Área: AI & Cloud / Hard.

> **Nota:** las cinco respuestas aparecen como `THM{t4t...}`, `THM{tsp...}`, `THM{o84...}`, `THM{d2c...}`, `THM{6sy...}` (solo prefijos) en la guía oficial; los valores exactos deben leerse de tu propia instancia.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | The Stream's Public Face (stream-web) | `THM{t4t...}` (leer en tu instancia) |
| 2 | The Midnight Sweep (stream-broker) | `THM{tsp...}` (leer en tu instancia) |
| 3 | Where the stream leaves the town (creek-gw) | `THM{o84...}` (leer en tu instancia) |
| 4 | The Town's Records (creek-fs) | `THM{d2c...}` (leer en tu instancia) |
| 5 | The Town's Keeper (DC-CREEK) | `THM{6sy...}` (leer en tu instancia) |

| — | ¿Dónde está el write-up completo? | <008 sidequest 8 - The Stream/008 sidequest 8 - The Stream.md> |

Scripts de apoyo: `scripts/sq8_contractor_token.py`, `scripts/sq8_restore_ebs.py`, `scripts/sq8_recover_ledger.py`.

---

## Sidequest 9: Dashing Through the CAN-mas

**Explicación:** La máquina es una simulación de una operación de montaña («Cypher Creek Mountain Operations») con tres objetivos encadenados: portal web (PeakBoard), defensas de red (Registry) y vehículo / bus CAN. Write-up dedicado con `img\` y `scripts\` conservados de la versión previa.

Área: Boot2Root / Insane.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| — | ¿Dónde está el write-up completo? | <009 sidequest 9 - Dashing Through the CAN-mas/009 sidequest 9 - Dashing Through the CAN-mas.md> |

---

## Sidequest 10: The Scaling of Mt. Ransummit

**Explicación:** La sala presenta una red con múltiples fronteras. Usa una Kali local conectada al perfil VPN proporcionado por la propia red. En la versión completada, el texto narrativo mencionaba 13 flags, pero la interfaz presentó ocho preguntas. Las ocho respuestas correctas completaron la sala al 100 % y otorgan 120 puntos.

Área: Active Directory / Network / Insane.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| — | ¿Dónde está el write-up completo? | <010 sidequest 10 - The Scaling of Mt. Ransummit/010 sidequest 10 - The Scaling of Mt. Ransummit.md> |

---

**Metodología:**

1. Listar los 10 side quests del AoC 2026 con sus títulos oficiales, slugs, dificultades y puntos
2. Documentar cada side quest con su write-up dedicado, icono oficial y scripts de apoyo
3. Anotar las flags conocidas y marcar como pendientes/redactadas las que no aparecen en fuentes públicas
4. Conservar sin reescribir los walkthroughs existentes de SQ9 y SQ10

**Learning chain:** Índice Sidequest -> SQ1 The Unwinnable Game -> SQ2 Box Office -> SQ3 Doctor's Orders -> SQ4 Hand-Me-Down -> SQ5 Silent Night -> SQ6 The Matryoshka -> SQ7 Peak 404 -> SQ8 The Stream -> SQ9 Dashing Through the CAN-mas -> SQ10 The Scaling of Mt. Ransummit

**Lección:** *Los side quests del AoC 2026 cubren áreas variadas (web, forense, Windows, cloud, Active Directory, CAN bus) y grados de dificultad creciente; documentar cada uno con su molde propio y sus scripts de apoyo permite reutilizar el conocimiento y mantener el índice consistente con las carpetas numeradas de los días del Room.*

**MITRE ATT&CK:**

- T1190 - Exploit Public-Facing Application
- T1059 - Command and Scripting Interpreter
- T1068 - Exploitation for Privilege Escalation
- T1552 - Unsecured Credentials
- T1021 - Remote Services

**Fuente:** [TryHackMe - Advent of Cyber 2026 Side Quests](https://tryhackme.com/room/adventofcyber2026) · [Guías PT-BR de RenatoCDM](https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/tree/main/series/advent-of-cyber/advent-of-cyber-2026-sidequest)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
