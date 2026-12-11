# Exploring Wazuh

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Medium | Walkthrough | `exploringwazuh` | [TryHackMe](https://tryhackme.com/room/exploringwazuh) | 02 Level Medium | tryhackme.com/room/exploringwazuh + simontaplin.net + akashjha518 (GitHub) | Wazuh, SIEM, agentes, IT Hygiene, CIS, Vulnerability Detection, decoders, rules | Plataforma unificada gratuita (XDR/SIEM) para monitoreo de endpoints, auditoría y cumplimiento |

---

**Contexto:** Sala educativa sobre **Wazuh**, plataforma open source que combina EDR/HIDS, SIEM, vulnerabilidad y cloud security. Se despliega el Wazuh manager (indexer OpenSearch + manager + Filebeat + dashboards) y se exploran dos agentes (Windows y Linux), IT Hygiene, Configuration Assessment (CIS), Vulnerability Detection, Discover, dashboards, decoders, rules y notificaciones.

> **ES:** Sala sobre Wazuh (founded 2015): modelo manager-agent, agentes Windows/Linux, IT Hygiene, CIS benchmarks, vulnerabilidades, logs vs rules vs alerts, dashboards, decoders, rules, notificaciones, Active Response, FIM, integraciones YARA/VirusTotal y mapeos de cumplimiento.
> **EN:** Room about Wazuh (founded 2015): manager-agent model, Windows/Linux agents, IT Hygiene, CIS benchmarks, vulnerabilities, logs vs rules vs alerts, dashboards, decoders, rules, notifications, Active Response, FIM, YARA/VirusTotal integrations and compliance mappings.

## Solucionario

### Task 1: Introduction

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Let's get started! | `No answer needed` |

### Task 2: Wazuh Architecture (Lab Setup)

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Start the VM and let's go! | `No answer needed` |

*Lab: URL `https://LAB_WEB_URL.p.thmlabs.com:8443` — credenciales `thmuser` / `TryHackMe!`.*

### Task 3: Wazuh Agents

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| What is the status of the agents managed by this Wazuh? | `Disconnected` |
| Click on the Windows agent. What is the CPU field value? | `AMD EPYC 7571` |

> Nota: el campo **CPU** del agente muestra el procesador del host físico del lab (AMD EPYC 7571); es el valor aceptado por la sala pese a su nombre engañoso.

### Task 4: Wazuh and IT Hygiene / CIS Benchmarks

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Open the Windows agent and navigate to its IT Hygiene tab. What custom text editor is installed there (Software > Packages)? | `Notepad++` |
| Now open the Linux agent and its Configuration Assessment tab. What is the CIS Benchmark score of the Linux agent (e.g., 65%)? | `46%` |

### Task 5: Vulnerability Detection

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| What is the latest Notepad++ vulnerability found on the Windows agent? Provide the most recent CVE number. | `CVE-2026-25926` |
| What is the earliest critical vulnerability found on the Linux agent? Provide the oldest CVE number. | `CVE-2021-3773` |

### Task 6: Logging / Dashboards and Reports

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Navigate to Discover and search for Defender alerts for the last 5 years (query `data.win.system.eventID: 1116`). What is the threat name of the detected malware? | `Trojan:Win32/CobaltStrike.PU!MTB` |
| Navigate to the Demo Dashboard. How many total events are shown? | `5495` |

### Task 7: Agent Configuration / Decoders / Rules / Alerts

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| How do you call the Wazuh element that extracts fields from raw logs? | `Decoder` |
| What Wazuh alert is more critical, the one with rule.level set to 10 or 15? | `15` |

*Recuerda: los rules van de nivel 1 a 15; 15 es el más crítico posible.*

### Task 8: Conclusion (Explored Features)

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Complete the room | `No answer needed` |

### Tabla de preguntas y respuestas

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Agent status | `Disconnected` |
| 2 | CPU field (Windows agent) | `AMD EPYC 7571` |
| 3 | Custom text editor (IT Hygiene) | `Notepad++` |
| 4 | CIS Benchmark score (Linux) | `46%` |
| 5 | Latest Notepad++ CVE | `CVE-2026-25926` |
| 6 | Earliest critical CVE (Linux) | `CVE-2021-3773` |
| 7 | Defender malware threat name | `Trojan:Win32/CobaltStrike.PU!MTB` |
| 8 | Demo Dashboard total events | `5495` |
| 9 | Elemento que extrae campos de logs crudos | `Decoder` |
| 10 | rule.level más crítico (10 o 15) | `15` |

> **Nota de validación:** valores contrastados con la página de respuestas de Simon Taplin (simontaplin.net, 29/08/2026 "Answers for the TryHackMe Exploring Wazuh Room" con las 10 respuestas completas), el repositorio akashjha518/exploring-wazuh (GitHub, lab documentado con evidencias) y el texto oficial del room (preguntas visibles coinciden 1:1). English: answers cross-checked against Simon Taplin's answer page, the lab repo and the official room text.

---

**Metodología:**

1. **Paso / Step - Desplegar el manager:** lanzar la VM del lab y entrar al dashboard con `thmuser` / `TryHackMe!`.
2. **Paso / Step - Inspeccionar agentes:** Overview → Agents (estado Disconnected esperado), fichas System, Software, Network e Identity por agente.
3. **Paso / Step - Higiene y auditoría:** IT Hygiene (paquetes instalados) y Configuration Assessment (puntaje CIS).
4. **Paso / Step - Vulnerabilidades:** Vulnerability Detection filtrando por CVE Notepad++ / Linux críticas más antiguas.
5. **Paso / Step - SIEM básico:** Discover (query `decoder.name: sshd`, `data.win.system.eventID: 1116`), dashboards preconstruidos y Demo Dashboard.
6. **Paso / Step - Configuración avanzada:** Groups (logs custom), Decoders, Rules (niveles 1-15), Alerting/Notifications; explorar Active Response, FIM, YARA/VirusTotal y cumplimiento.

### Cadena de ataque / Attack Chain

```
Agentes (Windows + Linux)
        │ logs crudos
        ▼
Wazuh Manager ──(Filebeat)──► Indexer (OpenSearch)
        │ decoders → rules (1-15)
        ▼
Alerts ──► Dashboards / Discover / Vulnerability Detection
        │ Notificaciones + Active Response + FIM (+ YARA/VirusTotal)
        ▼
Visibilidad y respuesta (SOC / GRC / cumplimiento)
```

**Learning chain:** Wazuh manager → agentes Disconnected → IT Hygiene (Notepad++) → CIS 46% → CVEs (Notepad++/Linux) → Discover (CobaltStrike) → Decoder → rule.level 15.

**Lección:** *Wazuh centraliza higiene, auditoría CIS, vulnerabilidades y SIEM en una sola plataforma; la visibilidad viene de la cadena decoder → rule → alert, y sin ella los logs son solo ruido.*

**MITRE ATT&CK:** cobertura defensiva — detección y monitoreo de T1082 System Information Discovery (IT Hygiene), T1016 System Network Configuration Discovery, T1059 Command and Scripting Interpreter (reglas/alerting) y persistencia (T1547) vía decoders + rules.

**Fuente:** [TryHackMe - Exploring Wazuh](https://tryhackme.com/room/exploringwazuh)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
