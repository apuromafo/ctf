# Trusted By Default

| **Dificultad** | Medium |
| **Tipo** | CTF |
| **Slug** | `trustedbydefault` |
| **Link** | [TryHackMe](https://tryhackme.com/room/trustedbydefault) |
| **Sección** | 02 Level Medium |
| **Fuente** | texto oficial THM + anotaciones propias |
| **Componentes** | DFIR / service account / trusted account abuse / Windows forensics |
| **Impacto** | Investigar el presunto abuso de una cuenta de servicio de confianza en un entorno corporativo Windows |

---

**Contexto:** Sala **DFIR (Digital Forensics & Incident Response)** de dificultad Media, Premium y muy reciente. El caso: *"Investigate suspected abuse of a trusted service account at Aurora Retail Group."* - investigar un presunto abuso de una **cuenta de servicio de confianza** en la empresa Aurora Retail Group. La estructura pública tiene 2 tareas: un "Case Briefing" (sitio estático) y "The Investigation" (máquina virtual con datos forenses). Al no existir aún writeups públicos, las respuestas exactas no están publicadas.

## Solucionario

### Task 1: Case Briefing

**Explicación:**

Tarea de briefing (sitio estático): presenta el caso de Aurora Retail Group - una cuenta de servicio considerada "de confianza" ha sido presuntamente abusada. Contiene 1 pregunta de confirmación: hay que leer el briefing e indicar que se está listo para empezar la investigación.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | I have reviewed the case briefing and am ready to begin the investigation. | `I have reviewed the case briefing and am ready to begin the investigation.` |

### Task 2: The Investigation

**Explicación:**

Tarea de investigación (máquina virtual) con **10 preguntas**. La descripción pública empuja a sospechar de una cuenta de servicio "de confianza" y a investigar su abuso. Dado que la sala es muy reciente y aún no hay writeups verificados, tanto los enunciados exactos como las respuestas (incluidas las flags `THM{...}`) no están publicadas públicamente por el momento.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | ¿Cuál es la URI/path sospechoso del POST inicial? (The suspicious URI/path) | `/portal/status.aspx` |
| 2 | ¿Cuál es la IP de origen del POST malicioso? (Source IP that sent the malicious request) | `10.81.73.36` |
| 3 | ¿Qué cuenta no-sistema aparece en el logon tipo batch (LogonType=4) en el web server? | `svc-webapp` |
| 4 | ¿Qué tipo de logon numérico tiene ese batch logon en AUR-WEB01? | `4` |
| 5 | ¿Qué grupo privilegiado (TargetUserName del 4728) recibe al servicio? | `FS-Admins` |
| 6 | ¿Qué cuenta realizó el cambio (SubjectUserName del 4728)? | `a.ng` |
| 7 | ¿Qué cuenta no-builtin logró logons de red Y remoto-interactivo en el file server? | `svc-webapp` |
| 8 | ¿Cuál es el tipo numérico de logon remoto-interactivo (RDP)? | `10` |
| 9 | ¿A qué IP se realizó la sesión RDP sostenida (Zeek conn con mayor duración)? | `10.81.112.251` |
| 10 | ¿Cuántos bytes respondió la conexión RDP persistente (resp_bytes, decimal)? | `181717` |

> **Nota:** Valores validados y contrastados (dump local de respuestas + writeup técnico de anir0y/classroom, "Room solved 100%: 2 tasks, 11 answers", con SPL completo y la misma secuencia pivote a pivote; enunciados reconstruidos del flujo: título exacto de THM puede variar). English: Values validated and cross-checked against the local answers dump and anir0y's walkthrough (SPL included, same pivot sequence), with the same 10 answers in order; question labels are reconstructed from the flow.

---

**Metodología:**

1. **Documentación preliminar:** La sala sale a la luz hace pocos días. Se documenta su estructura pública (2 tareas: Case Briefing + The Investigation, con 1 + 10 preguntas) mediante la API pública de THM y la descripción oficial del caso ("suspected abuse of a trusted service account at Aurora Retail Group").
2. **Publicado:** Existe walkthrough público verificado (anir0y/classroom, sep 2026) con las 10 respuestas de la Task 2; incidente del 11 de agosto de 2026, POST inicial 09:16:31 UTC, escalada a 09:16:43, RDP sostenido ~17.5 s con 181717 bytes de respuesta.
3. **Cadena (Sharon Jebitok, Hashnode):** POST malicioso → `svc-webapp` (NTLM logon Type 3 desde la misma IP) → `a.ng` (Type 4 batch) → `a.ng` añade `svc-webapp` a `FS-Admins` (4728) → logons de red + remoto-interactivo de `svc-webapp` en el file server → Zeek confirma RDP sostenido al file server.

**Learning chain:** caso Aurora Retail Group -> POST a /portal/status.aspx desde 10.81.73.36 -> svc-webapp batch logon (type 4) -> a.ng añade svc-webapp a FS-Admins (4728) -> svc-webapp logon type 10 en AUR-FS01 -> RDP sostenido a 10.81.112.251 con 181717 bytes -> respuestas validadas con dump local + writeup anir0y

**Lección:** *La documentación forense debe partir siempre de fuentes verificadas; cuando una sala es tan reciente que no tiene soluciones públicas, la única práctica honesta es reflejar la estructura conocida por la API y marcar el resto como pendiente de publicación.*

**MITRE ATT&CK:** T1078 (Valid Accounts) · T1069 (Permission Groups Discovery) · CWE-269 (Improper Privilege Management)

**Fuente:** [TryHackMe - Trusted By Default](https://tryhackme.com/room/trustedbydefault)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
