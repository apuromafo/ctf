# hLLM Alone

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `llmfundamentals-aoc2026-2plxn2049t` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | LLM / AI Assistant / Prompting / Email Analysis / Security Research / Typosquatting | | **Impacto** | Día 06 del AoC 2026: funcionamiento básico de un LLM (predicción del siguiente token y alucinaciones) y uso de un asistente ELF/AIDE para analizar correos y documentación técnica |


![Icono de la sala](<006 dia 6 - hLLM Alone.png>)

---

**Contexto:** Día 06 del calendario Advent of Cyber 2026 ("hLLM Alone"). Se explica cómo genera texto un LLM: predice el **siguiente token** en cada paso y puede producir **alucinaciones** (respuestas que suenan correctas pero son falsas). Después se usa el asistente **ELF** para analizar un correo sospechoso (AIDE) y para investigar cómo asegurar un sensor de faro.

---

## Solucionario

### Día 06: hLLM Alone

**Explicación:** Un LLM no "razona" como una base de datos: genera la salida prediciendo el **next token** uno detrás de otro, lo que explica tanto su fluidez como su tendencia a inventar datos. Al preguntar a ELF cómo funciona esa predicción, su explicación termina con la frase **"one token at a time"**.

En el análisis del correo con AIDE, la URL sospechosa destacada es `https://tbfc-holiday-2026.thm/confirm`; el remitente parece confiable porque se ha usado **typosquatting** (un dominio que imita al legítimo). En la parte de investigación de seguridad, tras aprender a proteger el sensor del faro se obtiene la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What does an LLM predict at each step to generate its output? | `next token` |
| 2 | What do we call it when an LLM produces something that sounds correct but is actually wrong? | `hallucination` |
| 3 | Ask ELF: “How does next-token prediction work?” ELF ends its explanation with a specific phrase. What is it? | `one token at a time` |
| 4 | Follow the steps in the LLM for Email Analysis section. What suspicious URL did AIDE highlight in the email? | `https://tbfc-holiday-2026.thm/confirm` |
| 5 | The AIDE confirmed the sender email is suspicious. What attack has been used to make the sender look trusted? | `Typosquatting` |
| 6 | Follow the steps in the LLM for Security Research section and dig deeper. What flag did you get after learning how to secure the lighthouse sensor? | `THM{lighthouse_secured!}` |

---

**Metodología:**

1. Estudiar el funcionamiento del LLM: predicción del siguiente token y limitaciones (alucinaciones)
2. Interactuar con ELF y pedir la explicación de la predicción token a token
3. Analizar el correo con AIDE: identificar la URL sospechosa y el dominio con typosquatting
4. Investigar con el asistente la seguridad del sensor del faro y obtener la flag

**Learning chain:** LLM -> next-token prediction -> hallucination -> asistente ELF/AIDE -> análisis de correo -> typosquatting -> investigación de seguridad -> flag

**Lección:** *Un LLM es un generador estadístico de texto, no una fuente de verdad: sirve como apoyo para analizar correos o investigar, pero sus respuestas deben verificarse siempre, especialmente URLs, dominios y datos técnicos que pueden ser alucinados o manipulados.*

**MITRE ATT&CK:**

- T1566.002 - Phishing: Spearphishing Link
- T1583.001 - Acquire Infrastructure: Domains (typosquatting)
- T1598 - Phishing for Information
- T1071.001 - Application Layer Protocol: Web Protocols (URL maliciosa)

**Fuente:** [TryHackMe - hLLM Alone](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
