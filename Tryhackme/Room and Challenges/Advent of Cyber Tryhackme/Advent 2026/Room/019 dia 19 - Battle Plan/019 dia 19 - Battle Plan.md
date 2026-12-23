# Battle Plan

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `offensivefundamentals-aoc2026-b9j7b9y7dh` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Pentest Methodology / Scope / Rules of Engagement / Reconnaissance / Reporting / Evidence | | **Impacto** | Día 19 del AoC 2026: planificar y ejecutar una prueba de penetración autorizada sobre GRID-TRAIN-01 respetando el alcance, las condiciones de parada y documentando evidencia y limitaciones |


![Icono de la sala](<019 dia 19 - Battle Plan.png>)

---

**Contexto:** Día 19 del calendario Advent of Cyber 2026 ("Battle Plan"). El reto plantea una evaluación de seguridad formal: leer **The Signed Brief**, definir el alcance y las reglas, ejecutar reconocimiento y pruebas activas solo dentro de lo autorizado, detenerse cuando se cumple la condición de parada y registrar evidencia y limitaciones. Se usa un tablero de operaciones para completar el plan y obtener la flag.

---

## Solucionario

### Día 19: Battle Plan

**Explicación:** El sistema en alcance es **`GRID-TRAIN-01`**; `WAREVILLE-GRID-PROD` aparece como **out of scope** y el brief **no** permite probarlo aunque Echo encuentre una vía de entrada. El término de dos palabras que indica cuándo detener las pruebas es **stop condition**. El método convierte el brief en una pregunta precisa en **define the goal**; la siguiente pregunta debe decidirse por la **evidence**, y el paso de reconocimiento es **gather information** (reconocimiento).

La cuenta aprobada para llegar al controlador de entrenamiento es **`test-grid-operator`** y el destino de las tres señales de prueba inofensivas es **`10.10.24.19`**. Para demostrar el riesgo se pausa el **heartbeat**, y tras registrar la interrupción hay que **restore the heartbeat** inmediatamente. En el informe, **evidence** registra lo observado y **limitation** lo que no se probó o demostró. Al completar el Operation Board se revela la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | Which system is in scope for this assessment? | `GRID-TRAIN-01` |
| 2 | In The Signed Brief, which two-word term tells the tester when to stop testing? | `stop condition` |
| 3 | Halfway through the test, Echo spots a likely way into WAREVILLE-GRID-PROD. Does the brief permit testing it? (yes/no) | `No` |
| 4 | Which step of the method turns the brief into one precise question? | `define the goal` |
| 5 | What should decide the tester’s next question? | `evidence` |
| 6 | Which step of the method is reconnaissance? | `gather information` |
| 7 | What do we call gathering information before active testing? | `reconnaissance` |
| 8 | Which approved account reaches the training controller? | `test-grid-operator` |
| 9 | Which destination receives the three harmless test signals? | `10.10.24.19` |
| 10 | What was paused to prove the risk? | `heartbeat` |
| 11 | What must the tester do immediately after the interruption is recorded? | `restore the heartbeat` |
| 12 | Once the heartbeat is restored and the proof is recorded, the test must end. In The Signed Brief in Task 1, what two-word term names the rule that tells you when to stop testing? | `stop condition` |
| 13 | Which part of a finding records what was directly observed? | `evidence` |
| 14 | Which part of a finding records what the assessment did not test or prove? | `limitation` |
| 15 | Under which scope label does Techo’s production-grid card appear? | `out of scope` |
| 16 | Finish the operation on the Operation Board. What is the flag revealed on the operation-closed screen? | `THM{SC0PE_1S_THE_L1NE}` |

---

**Metodología:**

1. Leer **The Signed Brief** y extraer alcance, cuentas autorizadas, destinos permitidos y **stop condition**
2. Definir el objetivo de la prueba (**define the goal**) y planificar el reconocimiento (**gather information / reconnaissance**)
3. Ejecutar solo las pruebas autorizadas con la cuenta **`test-grid-operator`** hacia `10.10.24.19`
4. Demostrar el riesgo pausando el **heartbeat** y restaurarlo inmediatamente tras registrar la prueba
5. Detenerse al cumplir la condición de parada; rechazar cualquier objetivo fuera de alcance como `WAREVILLE-GRID-PROD`
6. Redactar el hallazgo separando **evidence** y **limitation** y cerrar la operación en el tablero

**Learning chain:** Brief firmado -> alcance y stop condition -> define the goal -> reconnaissance -> pruebas autorizadas -> restore heartbeat -> evidence/limitation -> cierre -> flag

**Lección:** *Un pentest profesional empieza y termina en el alcance: el brief firmado define qué se puede tocar, con qué cuentas y cuándo parar. La evidencia debe describir solo lo observado, las limitaciones deben ser explícitas y cualquier interrupción debe revertirse de inmediato.*

**MITRE ATT&CK:**

- No aplica una técnica ofensiva concreta: es metodología de evaluación y gobernanza
- T1595 - Active Scanning (reconocimiento autorizado)
- T1046 - Network Service Discovery (enumeración dentro de alcance)

**Fuente:** [TryHackMe - Battle Plan](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
