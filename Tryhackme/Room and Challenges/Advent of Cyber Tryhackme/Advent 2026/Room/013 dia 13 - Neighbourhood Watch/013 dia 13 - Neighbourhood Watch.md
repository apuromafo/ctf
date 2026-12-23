# Neighbourhood Watch

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `socfundamentals-aoc2026-ta70kvk9k1` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | SOC / SIEM / Logs / Detection Rules / Alert Triage / Context / Escalation | | **Impacto** | Día 13 del AoC 2026: triaje de alertas en un SIEM, diferenciación entre log y evento, uso del contexto (mantenimiento) y escalado de un posible incidente en la red eléctrica |


![Icono de la sala](<013 dia 13 - Neighbourhood Watch.png>)

---

**Contexto:** Día 13 del calendario Advent of Cyber 2026 ("Neighbourhood Watch"). El reto simula la vigilancia de una red en Wareville: un **SIEM** recopila logs de distintos orígenes y aplica **reglas de detección** para generar alertas. Hay que investigar una conexión normal, entender cuándo una alerta es esperada (mantenimiento programado), analizar conexiones no aprobadas de `GRID-TRAIN-01` y decidir el tratamiento correcto: escalar para investigación sin afirmar aún que sea un incidente confirmado.

---

## Solucionario

### Día 13: Neighbourhood Watch

**Explicación:** Un **SIEM** centraliza logs de toda la red y los evalúa con **reglas de detección**; los logs procedentes del propio dispositivo (portátil, servidor) son fuentes de tipo **host**. Un **log** es un registro almacenado de uno o más eventos; el acceso individual al controlador del generador a las 08:05 es un **evento** antes de que una regla lo convierta en alerta.

El contexto de **Maintenance Schedule** muestra que la alerta del generador era esperada. Una alerta por sí sola **no** confirma un incidente. En el caso de `GRID-TRAIN-01`, el destino no aprobado es `10.10.24.19`; inmediatamente después de las conexiones repetidas, **el heartbeat del controlador se detuvo**. McSkidy debe **escalar para investigación**; aun así, la actividad es un **lead** (pista) y no un incidente confirmado, y el hand-off **no** debe nombrar a quien causó la actividad.

Al completar la patrulla en Wareville Watch se revela la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | Which device started the normal connection? | `SCHOOL-LAPTOP-03` |
| 2 | Where was the connection going? | `school.wareville.local` |
| 3 | What is the platform that collects logs from across the network and applies detection rules to them? | `SIEM` |
| 4 | Logs that come from a device itself, such as a laptop or server, are which kind of log source? | `host` |
| 5 | What does a SIEM apply to the collected logs to decide what needs a person’s attention? | `detection rules` |
| 6 | What do we call a stored record of one or more events? | `Log` |
| 7 | Before any detection rule matches it, what do we call the single generator controller access at 08:05? | `event` |
| 8 | Which context showed that the generator alert was expected? | `Maintenance Schedule` |
| 9 | Does an alert alone confirm that an incident has happened? | `No` |
| 10 | Which destination was not approved for GRID-TRAIN-01? | `10.10.24.19` |
| 11 | What happened immediately after the repeated connections? | `The controller heartbeat stopped` |
| 12 | What should McSkidy do with the alert? | `Escalate for investigation` |
| 13 | At this point, is the grid activity a confirmed incident, or still a lead to investigate? | `lead` |
| 14 | Should the hand-off name who caused the activity? | `No` |
| 15 | Complete the patrol in Wareville Watch. What is the flag revealed on the case-closed screen? | `THM{EV1DENCE_B4_CL41MS}` |

---

**Metodología:**

1. Revisar las conexiones normales y identificar origen (`SCHOOL-LAPTOP-03`) y destino (`school.wareville.local`)
2. Repasar los conceptos de SIEM, fuentes host, reglas de detección, log y evento
3. Triage de la alerta del generador: consultar el contexto de mantenimiento para descartar falso positivo
4. Investigar `GRID-TRAIN-01`: detectar conexiones repetidas al destino no aprobado `10.10.24.19` y la parada del heartbeat
5. Escalar el hallazgo como lead para investigación, sin atribuir culpables
6. Completar la patrulla en Wareville Watch y leer la flag

**Learning chain:** SIEM -> logs/eventos -> reglas de detección -> triaje con contexto -> alerta esperada vs. lead -> escalado -> evidencia antes que afirmaciones

**Lección:** *Una alerta no es un incidente: el triaje exige contexto y correlación. Hay que distinguir actividades esperadas (mantenimiento) de indicios reales, documentar la evidencia antes de sacar conclusiones, no atribuir culpables sin pruebas y escalar el caso para investigación.*

**MITRE ATT&CK:**

- T1071 - Application Layer Protocol (conexiones de red anómalas)
- T1021 - Remote Services
- T0816 - Device Restart/Shutdown (parada del heartbeat en entorno ICS)
- T1562 - Impair Defenses (relevancia defensiva)

**Fuente:** [TryHackMe - Neighbourhood Watch](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
