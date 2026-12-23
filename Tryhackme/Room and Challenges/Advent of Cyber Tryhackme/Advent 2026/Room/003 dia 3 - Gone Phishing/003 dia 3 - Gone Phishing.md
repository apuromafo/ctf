# Gone Phishing

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `phishing-aoc2026-o2380uhfet` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Phishing / Social Engineering / Lookalike Domain / Email Analysis / Verification | | **Impacto** | Día 03 del AoC 2026: identificar phishing en la bandeja de Wareville, reconocer palancas de persuasión y dominios parecidos, y verificar por un canal alternativo |


![Icono de la sala](<003 dia 3 - Gone Phishing.png>)

---

**Contexto:** Día 03 del calendario Advent of Cyber 2026 ("Gone Phishing"). El reto presenta una bandeja de correo de Wareville con correos sospechosos y pide distinguir los indicios de phishing: presión de tiempo, dominios visualmente parecidos, enlaces que no coinciden con el texto mostrado y peticiones urgentes. La defensa combina observación técnica (pasar el cursor sobre el enlace) y verificación por un **canal secundario**.

---

## Solucionario

### Día 03: Gone Phishing

**Explicación:** El phishing es un ataque de **ingeniería social**: no rompe el software, convence a la persona para que actúe. En el correo de Wareville la presión para actuar antes de que caduque la oferta es una palanca de **urgencia**; el caso de fraude a Google y Facebook demuestra que el objetivo son las **personas** (quienes pagan facturas), no las máquinas.

En escritorio, **pasar el cursor (hover)** sobre un enlace muestra su destino real sin hacer clic. El dominio `wareviIle.thm` usa una **I mayúscula** en lugar de una **l minúscula** para imitar `wareville.thm`: es un **lookalike domain**. Ante una petición inesperada y urgente que dice venir del empleador, hay que confirmarla por una ruta separada y conocida de antemano, el **Second Channel**.

Al limpiar la bandeja y superar el umbral de aciertos, el reto revela la flag.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | Phishing tricks a person into acting rather than breaking into software. What is the general category of attack this makes it? | `social engineering` |
| 2 | The Wareville email pushes readers to act before the offer disappears. Which persuasion lever does that time pressure create? | `urgency` |
| 3 | The Google and Facebook fraud reached the staff who paid the invoices, never the security teams. Phishing therefore targets ______ rather than machines? | `people` |
| 4 | On a desktop, what action lets you preview a link’s true destination without clicking it? | `hover` |
| 5 | An email’s display name reads TBFC HR, but the real address ends in @wareviIle.thm with a capital I (I) where the lowercase l (l) should be used instead. What kind of deceptive domain is this? | `lookalike domain` |
| 6 | You get an unexpected, urgent request that claims to be from your employer. Before acting, you should confirm it through a separate, known-good route. What is this route called? | `Second Channel` |
| 7 | What is the flag the Wareville inbox reveals once you clear the pass threshold? | `THM{wareville_mcskidy_last_line_of_defense}` |

---

**Metodología:**

1. Revisar la bandeja de Wareville y clasificar cada correo por señales de phishing
2. Identificar las palancas de persuasión (urgencia, autoridad) y el objetivo real: las personas
3. Pasar el cursor sobre los enlaces para comprobar el destino real sin hacer clic
4. Comparar remitente y dominio: detectar el dominio lookalike con `I` mayúscula en lugar de `l`
5. Verificar la petición por un **canal secundario** conocido antes de actuar
6. Completar la bandeja y superar el umbral para obtener la flag

**Learning chain:** Phishing -> ingeniería social -> palancas de persuasión -> hover sobre enlaces -> dominio lookalike -> verificación por segundo canal -> flag

**Lección:** *Un correo convincente explota la prisa y la confianza, no un fallo técnico; comprobar el dominio real, pasar el cursor por los enlaces y verificar cualquier petición sensible por un canal independiente son hábitos que detienen el phishing antes del clic.*

**MITRE ATT&CK:**

- T1566.001 - Phishing: Spearphishing Attachment
- T1566.002 - Phishing: Spearphishing Link
- T1598 - Phishing for Information
- T1583.001 - Acquire Infrastructure: Domains (dominios lookalike)

**Fuente:** [TryHackMe - Gone Phishing](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
