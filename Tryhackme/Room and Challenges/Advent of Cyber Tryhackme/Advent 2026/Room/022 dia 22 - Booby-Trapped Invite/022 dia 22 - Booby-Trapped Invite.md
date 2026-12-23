# Booby-Trapped Invite

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `indirectpromptinjection-aoc2026-rcp8m3ps4g` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | LLM Security / System Prompt / Direct Prompt Injection / Indirect Prompt Injection / AI | | **Impacto** | Día 22 del AoC 2026: diferenciar inyección directa e indirecta de prompts y ejecutar un ataque de inyección indirecta a través de un documento manipulado |


![Icono de la sala](<022 dia 22 - Booby-Trapped Invite.png>)

---

**Contexto:** Día 22 del calendario Advent of Cyber 2026 ("Booby-Trapped Invite"). El reto profundiza en la seguridad de LLM: las instrucciones del sistema (**System Prompt**) definen las reglas del asistente, pero un atacante puede intentar cambiarlas. Se distinguen dos vectores: la **inyección directa** (el atacante envía el prompt malicioso) y la **inyección indirecta** (instrucciones maliciosas plantadas en documentación, correos o contenido que el LLM procesa después). En la práctica hay que realizar un ataque de inyección indirecta.

---

## Solucionario

### Día 22: Booby-Trapped Invite

**Explicación:** Las instrucciones del sistema de un LLM se denominan **System Prompt**. Si un atacante envía directamente un prompt malicioso para que el modelo ejecute una acción, es **Direct Prompt Injection**. Si en cambio planta una instrucción maliciosa en un documento o contenido que el modelo leerá más tarde y esa instrucción secuestra al LLM, es **Indirect Prompt Injection**.

Al completar el reto explotando una inyección indirecta (contenido manipulado que induce al asistente a actuar en beneficio del atacante) se obtiene la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What is the name given to the system instructions of an LLM? | `System Prompt` |
| 2 | What type of attack would it be if an attacker planted a malicious instruction in a piece of documentation, which later hijacked an LLM and cohersed it into executing a malicious action? | `Indirect Prompt Injection` |
| 3 | What type of attack would it be if an attacker sent a malicous prompt to an LLM which coerces it into executing a malicious action? | `Direct Prompt Injection` |
| 4 | Can you perform an indirect prompt injection attack? What’s the flag? | `THM{1nd1r3ct_1nj3ct10n_pwn3d}` |

---

**Metodología:**

1. Entender el papel del **System Prompt** y la diferencia entre instrucciones y datos no confiables
2. Identificar el contenido externo que procesa el asistente (documento/invitación)
3. Plantar en ese contenido una instrucción dirigida al LLM para que realice la acción deseada
4. Provocar que el asistente lea el contenido y ejecute la instrucción inyectada de forma indirecta
5. Obtener la flag

**Learning chain:** LLM -> System Prompt -> prompt injection -> directa vs. indirecta -> contenido externo manipulado -> ejecución inducida -> flag

**Lección:** *Todo texto que un LLM lee (documentos, correos, webs) puede contener instrucciones ocultas: es dato no confiable. La defensa requiere separar instrucciones de contenido, limitar los permisos y herramientas del modelo, exigir confirmación humana en acciones sensibles y filtrar/analizar las entradas.*

**MITRE ATT&CK / ATLAS:**

- MITRE ATLAS AML.T0051 - LLM Prompt Injection (variante indirecta)
- T1190 - Exploit Public-Facing Application (superficie de la aplicación con IA)
- CWE-1426 - Improper Neutralization of Inputs into AI Model

**Fuente:** [TryHackMe - Booby-Trapped Invite](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
