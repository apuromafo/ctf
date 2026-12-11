# Red Queen Protocol

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Easy | CTF | `redqueenprotocol` | [TryHackMe](https://tryhackme.com/room/redqueenprotocol) | 01 Level Easy | tryhackme.com/room/redqueenprotocol + simontaplin.net + Sudoroot (Medium) | Reverse engineering, strings, Ghidra, GDB/GEF, angr, XOR, symbolic execution, ELF | Progresión guiada a través de 4 niveles de análisis de binarios |

---

**Contexto:** Sala guiada (Linux, ELF binaries) de introducción al **reverse engineering**: los 4 niveles ilustran la progresión "empieza con la técnica más simple y sube solo cuando sea necesario": Level 1 simple analysis (`strings`), Level 2 static analysis (Ghidra, XOR con clave `0x5A`), Level 3 dynamic analysis (GDB/GEF, extraer flag de registros antes del `strcmp`), Level 4 symbolic execution (`angr` + Z3). Escenario temático: una IA llamada **Red Queen** mantiene la instalación en "Lockdown" — "Red Queen Protocol in effect".

> **ES:** Sala de RE progresiva: análisis simple con `strings` sobre `hive_terminal`, estático con Ghidra (lógica de decode + XOR 0x5A), dinámico con GDB/GEF (breakpoints y registros para ver el valor comparado), y simbólico con `angr task5_solve.py` para resolver restricciones. La máquina se accede por Split View o VNC (usuario `emp7749`, puerto 5901).
> **EN:** Progressive RE room: simple analysis with `strings`, static with Ghidra (decode logic + 0x5A XOR key), dynamic with GDB/GEF (breakpoints/registers before `strcmp`), and symbolic execution with `angr` to solve constraints. Machine over Split View or VNC.

## Solucionario

### Task 1: Level 1 — Simple Analysis (strings)

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 1. What string stands out in the list you extracted from the `hive_terminal` binary? | `THM{WELCOME_TO_THE_HIVE}` |

### Task 3: Level 2 — Static Analysis (Ghidra)

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 2. Once the values are decoded, what is the flag they reveal? | `THM{THERE_WAS_AN_INCIDENT}` |

*Ghidra revela el loop y la clave XOR `0x5A`; el decode se automatiza en Python una vez entendida la lógica.*

### Task 4: Level 3 — Dynamic Analysis (GDB/GEF)

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 3. What is the flag found in one of the registers? | `THM{LOCKDOWN_PROTOCOLS_INITIATED}` |

*Breakpoint antes del `strcmp` y lectura del valor comparado en registros (RSI/RDI).*

### Task 5: Level 4 — Symbolic Execution (angr)

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 5. After running the Python `angr` solver, what is the revealed flag? | `THM{I_REMEMBER_EVERYTHING}` |

*Se ejecuta el script entregado `task5_solve.py`: angr crea input simbólico, explora rutas y usa Z3 para resolver las restricciones del validador.*

### Tabla de preguntas y respuestas

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | String destacado en `strings hive_terminal` | `THM{WELCOME_TO_THE_HIVE}` |
| 2 | Flag revelada decode (Ghidra XOR 0x5A) | `THM{THERE_WAS_AN_INCIDENT}` |
| 3 | Flag en registros (GDB) | `THM{LOCKDOWN_PROTOCOLS_INITIATED}` |
| 5 | Flag revelada por solver `angr` | `THM{I_REMEMBER_EVERYTHING}` |

> **Nota de validación:** valores contrastados con la página de respuestas de Simon Taplin (simontaplin.net, 29/09/2026, 4 flags con evidencias) y el writeup técnico de Sudoroot (Medium, 04/10/2026) que documenta la clave XOR `0x5A`, el flujo Ghidra→Python y la respuesta del nivel 2 literal. La numeración de la sala salta la 4 (sub-tarea práctica sin respuesta escrita). English: flags cross-checked against Simon Taplin's answers page and Sudoroot's walkthrough.

---

**Metodología:**

1. **Paso / Step - Clasificar el binario:** `file` / `xxd` / `checksec` antes de abrir herramienta alguna.
2. **Paso / Step - Simple analysis (Level 1):** `strings hive_terminal` — si el dato está en plaintext, ya terminaste (`THM{WELCOME_TO_THE_HIVE}`).
3. **Paso / Step - Static analysis (Level 2):** Ghidra, leer `decode_code`; identificar encoded values + XOR `0x5A`; decodificar con Python.
4. **Paso / Step - Dynamic analysis (Level 3):** GDB + GEF; breakpoint en la crítico comparación y leer registros.
5. **Paso / Step - Symbolic execution (Level 4):** angr cuando el input no está almacenado en ninguna parte: restricciones → solver Z3 (`task5_solve.py`).

### Cadena de ataque / Attack Chain

```
Unknown Binary
   │ file/xxd/checksec
   ▼
strings (plaintext) ──► THM{WELCOME_TO_THE_HIVE}
   │ no plaintext
   ▼
Ghidra (logic + XOR 0x5A) ──Python──► THM{THERE_WAS_AN_INCIDENT}
   │ complejidad en runtime
   ▼
GDB/GEF (registers @ strcmp) ──► THM{LOCKDOWN_PROTOCOLS_INITIATED}
   │ input nunca almacenado
   ▼
angr + Z3 (constraints) ──► THM{I_REMEMBER_EVERYTHING}
```

**Learning chain:** nivel 1 encuentra los datos → nivel 2 entiende la transformación → nivel 3 observa la ejecución → nivel 4 resuelve las restricciones; cada técnica solo cuando la anterior no responde.

**Lección:** *En RE, no hagas el problema más difícil de lo que es: empezar con `strings` es gratis, y subir la complejidad analítica solo cuando la evidencia lo exige — exactamente como se aborda malware en el mundo real.*

**MITRE ATT&CK:** T1027 Obfuscated Files or Information / T1027.001 Binary Padding (binarios protegidos con XOR) · T1140 Deobfuscate/Decode Files or Information · T1195 Supply Chain Compromise (contexto de análisis).

**Fuente:** [TryHackMe - Red Queen Protocol](https://tryhackme.com/room/redqueenprotocol)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
