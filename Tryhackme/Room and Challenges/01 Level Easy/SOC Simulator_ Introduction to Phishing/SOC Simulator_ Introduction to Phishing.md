# SOC Simulator: Introduction to Phishing

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Easy | Walkthrough (Simulator) | `socsimulatorintroductiontophishing` | [TryHackMe](https://tryhackme.com/room/socsimulatorintroductiontophishing) | 01 Level Easy | tryhackme.com/room/socsimulatorintroductiontophishing + jalblas.com + sala oficial (texto) | SOC Simulator, triage de alertas, SIEM (email/firewall logs), TryDetectThis, case reports, TP/FP, escalamiento | Primer escenario SOC: triage phishing alerta por alerta hasta cerrar todos los true positives |

---

**Contexto:** Primer escenario del **SOC Simulator** (empresa simulada: **The Try Daily**). Cola de alertas (5 en total, el escenario termina al cerrar todos los TP), SIEM con logs de email y firewall, threat intel **TryDetectThis** (estilo VirusTotal controlado por THM) y documentación de la empresa (tablas de empleados/inventario de assets). Cada alerta se clasifica TP/FP con reporte de caso (los denominados "5 W"); la escalamiento solo cuando algo quedó comprometido o pendiente de remediación.

> **ES:** Se juega el escenario Introduction to Phishing: regla "Inbound Email Containing Suspicious External Link", diferenciar TP/FP investigando logs (¿el enlace fue accedido?, ¿blocked o allowed?), clasificar y escribir case reports; la clave del caso es una sola palabra en el firewall: `blocked` vs `allowed`.
> **EN:** Play the Introduction to Phishing scenario: rule "Inbound Email Containing Suspicious External Link", distinguish TP/FP by investigating logs (was the link clicked? blocked or allowed?), classify and write case reports; the whole call hinges on one firewall word: `blocked` vs `allowed`.

## Solucionario (clasificación del escenario)

### Task 1: Introduction

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| I'm ready to play my first SOC Simulator scenario! | `No answer needed` |

### Task 2: Starting the Scenario

*Elegir SIEM (Splunk si duda; el room usa Splunk), arrancar y esperar "Building detection rules".*

### Task 3: How a Scenario Works

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| An alert fires on activity that turns out to be completely legitimate. Is it a true positive or a false positive? | `false positive` |
| I'm ready, find all the true positives | `No answer needed` |

### Tasks 4-7: Alerts 8814-8818 (triage)

| # | Alerta | Subject | Clasificación / Call | ¿Escalar? | Evidencia |
|---|--------|---------|----------------------|-----------|-----------|
| 8814 | Email onboarding `onboarding@hrconnex.thm` → j.garcia | "Action Required: Finalize Your Onboarding Profile" | **False positive** | No | HR confirma que `hrconnex.thm` es su partner externo (email en el SIEM de IT) |
| 8815 | Fake Amazon `urgents@amazon.biz` → h.harris | "Your Amazon Package Couldn't Be Delivered" (bit.ly) | **True positive** | No | Phishing, el usuario clicó pero el firewall **blocked** |
| 8816 | Firewall — acceso a URL blacklisteada | bit.ly/3sHkX3da12340 (67.199.248.11:80) | **True positive** | No | El mismo clic detenido: action `blocked`, source 10.20.2.17 |
| 8817 | Fake Microsoft `no-reply@m1crosoftsupport.co` → c.allen | "Unusual Sign-In Activity on Your Microsoft Account" | **True positive** | **Yes** | Phishing; la conexión **went through** (allowed) — único caso con remediación pendiente |
| 8818 | Email onboarding repetido (hrconnex.thm) | igual que 8814 | False positive | No | Casi idéntico al 8814; queda abierto si no se tomó antes |

*Regla del simulador: el escenario termina cuando todos los TP están cerrados; si tomas propiedad de otra alerta y cierras con "Write case report", se cierran juntas — trabaja una alerta a la vez.*

### Task 9: Conclusion

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Complete the scenario | `No answer needed` |

*Recap oficial del room (Task 8/9): "Fake Amazon delivery email → TP, No escalate; Blocked connection to the bit.ly link → TP, No escalate; Fake Microsoft sign-in email → TP, Escalate: Yes".*

### Tabla de preguntas y respuestas

| # | Pregunta / Escenario | Respuesta |
|---|----------|-----------|
| 1 | Actividad legítima que dispara una regla | `false positive` |
| 2 | Alerta 8814 (onboarding hrconnex.thm) | `false positive` (no escalar) |
| 3 | Alerta 8815 (fake Amazon, clicado y bloqueado) | `true positive` (no escalar) |
| 4 | Alerta 8816 (bit.ly blockeada por firewall) | `true positive` (no escalar) |
| 5 | Alerta 8817 (fake Microsoft, conexión permitida) | `true positive` + **escalar** |
| 6 | Alerta 8818 (onboarding repetido) | `false positive` |

> **Nota de validación:** clasificaciones contrastadas con el texto oficial del room (recap de Task 9 "What We Did", tabla de 4 alertas con TP/FP y escalado) y el walkthrough de Jasper Alblas (jalblas.com, 24/11/2025, triage alerta por alerta 8814-8818). Sin flags: el caso se evalúa con el AI grader del simulador (los case reports descansan en los "5 Ws"). English: classification cross-checked against the official room recap and Jasper Alblas's walkthrough.

---

**Metodología:**

1. **Paso / Step - Leer la documentación primero:** Company information (empleados, hosts, IPs) y Asset Inventory — sin la tabla no se sabe quién es `10.20.2.25`.
2. **Paso / Step - Tomar una alerta a la vez:** assign yourself → investigar en SIEM (email + firewall logs) → TryDetectThis para el indicador.
3. **Paso / Step - Decide con evidencia:** ¿se accedió al enlace? ¿`blocked` o `allowed`? El firewall decide el escalado, no "tuvo suerte".
4. **Paso / Step - Clasificar y reportar:** TP requiere remediación/escalamiento si el atacante ya entró (incluso si fue bloqueado después); FP se cierra con la razón documentada.
5. **Paso / Step - Case report con los 5 Ws:** who, what, when, where, why — más detalle, mejor nota del AI grader.

### Cadena de ataque / Attack Chain

```
Alerta 8814 FP (partner legítimo HR)
   │
   ▼
Alerta 8815 TP — fake Amazon + bit.ly ──clic──► 8816 TP (firewall blocked) → sin escalar
   │
   ▼
Alerta 8817 TP — fake Microsoft ──clic──► conexión ALLOWED ──► ESCALAR (cuenta dominio comprometible)
   │
   ▼
Alerta 8818 FP (onboarding repetido, se cierra sola/abierta)
```

**Learning chain:** The Try Daily → regla inbound email link → triage 8814-8818 → TP solo si hubieron intentos o intención maliciosa → escalar solo cuando la conexión pasó o queda remediación pendiente → fines del escenario al cerrar todos los TP.

**Lección:** *Un FP catalogado como TP sigue siendo una decisión incorrecta; la clasificación se basa en la evidencia del SIEM (blocked vs allowed), no en las primeras impresiones del email, y la escalamiento depende del daño real, no del intento.*

**MITRE ATT&CK:** T1566.002 Spearphishing Link · T1204.001 Malicious Link · T1071.001 Web Protocols (outbound).

**Fuente:** [TryHackMe - SOC Simulator: Introduction to Phishing](https://tryhackme.com/room/socsimulatorintroductiontophishing)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
