# Threat Hunting Simulator: Health Hazard

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Easy | Walkthrough (Simulator) | `threathuntingsimulatorhealthhazard` | [TryHackMe](https://tryhackme.com/room/threathuntingsimulatorhealthhazard) | 01 Level Easy | tryhackme.com/room/threathuntingsimulatorhealthhazard + blog.redtrib3.in | Threat Hunting, Splunk, SIEM, IoCs, MITRE ATT&CK Timeline, threat report, supply chain | Primer escenario del Threat Hunting Simulator: de la hipótesis al informe final |

---

**Contexto:** Primer escenario del **Threat Hunting Simulator** (plataforma aparte del room; escenario "Health Hazard", 300 pts). Se juega junto al escenario en otra pestaña: threat intel (TryDetectThis) anuncia una **campaña de supply chain attack** contra repositorios `npm`/Python; el SIEM es Splunk empresarial con logs de red; Documentation tiene usuarios y assets; Timeline mapea la cadena en 3 stages con validación paso a paso; Threat Report es el informe final que **prueba o refuta** la hipótesis.

> **ES:** Escenario Health Hazard: ataque de supply chain vía el paquete npm comprometido `healthchk-lib@1.0.1` instalado por `tom@pawpress.me`; el postinstall corre un PowerShell EncodeCommand que descarga `SystemHealthUpdater.exe` desde `http://global-update.wlndows.thm` y persiste en `HKCU\...\Run` con el valor "Windows Update Monitor". La cadena completa: Initial Access (T1195) → Execution (T1059) → Persistence (T1547).
> **EN:** Health Hazard scenario: supply chain cure via the compromised npm package `healthchk-lib@1.0.1` installed by `tom@pawpress.me`; the postinstall runs an encoded PowerShell command that downloads `SystemHealthUpdater.exe` from `http://global-update.wlndows.thm` and persists in `HKCU\...\Run` ("Windows Update Monitor"). Full chain: Initial Access → Execution → Persistence.

## Solucionario (cadena del escenario — sin flags, evaluado por AI grader)

### Task 1: Introduction

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Complete the pre-visit interactions | `No answer needed` |

### Task 2: Starting the Scenario / Dashboard

*No hay preguntas fijas: puntaje por **AI grader** sobre Timeline + Threat Report. Paneles: Dashboard (executive summary, mission, IoCs), SIEM (Splunk), My Computer, Documentation, Timeline (3 stages), Threat Report.*

### Timeline — Cadena de 3 stages (contenido validado)

| Stage | Tactic (MITRE) | Technique | Usuario | Artefactos clave |
|-------|----------------|-----------|---------|------------------|
| 1 — Initial Access | Initial Access (TA0001) | Supply Chain Compromise (T1195) | `tom@pawpress.me` (asset `paw-tom`) | npm package `healthchk-lib@1.0.1`; `"postinstall"` en `package.json` |
| 2 — Execution | Execution (TA0002) | Command and Scripting Interpreter (T1059) | `tom@pawpress.me` | PowerShell `-NoP -W Hidden -EncodedCommand`; `Invoke-WebRequest` descarga `SystemHealthUpdater.exe` a `%APPDATA%` |
| 3 — Persistence | Persistence (TA0003) | Boot or Logon Autostart Execution (T1547) | `tom@pawpress.me` | `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` → valor `Windows Update Monitor` = `powershell.exe -NoP -W Hidden -EncodedCommand <base64>` |

### IoCs del caso (host / network)

- **Host-based:** `healthchk-lib@1.0.1`; registry path `HKCU\Software\Microsoft\Windows\CurrentVersion\Run`; valor `Windows Update Monitor`; `%APPDATA%\SystemHealthUpdater.exe`; `Invoke-WebRequest -Uri ... -OutFile ...`; script en `"postinstall"` de `package.json`.
- **Network-based:** `http://global-update.wlndows.thm/SystemHealthUpdater.exe`; hostname `global-update.wlndows.thm`; protocolo **HTTP** sin cifrar; puerto **80**; outbound download a `%APPDATA%` vía PowerShell.

### Flujo de análisis (SIEM Splunk)

1. Filtrar eventos que contengan `npm` **OR** `python` (reduce a ~5 eventos).
2. Evento instala `healthchk-lib@1.0.1` (coincide con el IoC).
3. Evento ejecución de PowerShell EncodeCommand — decodificar base64 (CyberChef) → script que descarga el exe y crea la persistencia.
4. Timeline: submitir stage 1 → válido → stage 2 → stage 3 (la validación es incremental).
5. Threat Report: submitir el informe final probando la hipótesis (el IA genera el informe; revisar antes de enviar).

### Tabla de preguntas y respuestas (equivalencias del escenario)

| # | Qué se valida | Respuesta (contenido) |
|---|----------|-----------|
| 1 | Stage 1 Timeline | Initial Access — Supply Chain Compromise (T1195), usuario `tom@pawpress.me`, npm `healthchk-lib@1.0.1` |
| 2 | Stage 2 Timeline | Execution — Command and Scripting Interpreter (T1059), PowerShell EncodeCommand + Invoke-WebRequest |
| 3 | Stage 3 Timeline | Persistence — Boot or Logon Autostart Execution (T1547), secara `HKCU\...\Run` "Windows Update Monitor" |
| 4 | Threat Report | Informe AI que prueba la hipótesis de supply chain attack (revisar antes de submitir) |

> **Nota de validación:** la cadena, IoCs y descripciones de stage provienen del writeup de **redtrib3** (blog.redtrib3.in "Threat Hunting Simulator: Health Hazard", con capturas de cada submit y el informe IA completo); el texto oficial del room describe la misma estructura (hipótesis, paneles, Timeline 3 stages, Threat Report). Recordar: **no hay flags** — la sala se completa con puntaje del AI grader y/o el informe correcto. English: contents cross-checked against redtrib3's full walkthrough; no flags — scoring is AI-graded.

---

**Metodología:**

1. **Paso / Step - Partir de la hipótesis:** todo hunt arranca con la hipótesis que la intel (IoCs de la campaña npm/Python) nos entrega.
2. **Paso / Step - Familiarize con los paneles:** Dashboard (IoCs y misión), SIEM (Splunk), Documentation (usuarios/assets), Timeline, Threat Report.
3. **Paso / Step - Filtrar con criterio:** keywords del briefed ataque (`npm` OR `python`) para reducir ruido en Splunk.
4. **Paso / Step - Conexión de kde de evidencia:** decode base64 (CyberChef) del EncodeCommand → artifact de dónde viene el payload y cómo persiste.
5. **Paso / Step - Timeline incremental:** submitir cada stage (desc, tactic, technique, user, timestamp, IoCs) y corregir si no pasa.
6. **Paso / Step - Informe final:** levar lo descubierto (5 Ws) al Threat Report y submitir; revisar feedback del grader para pulir lo faltante.

### Cadena de ataque / Attack Chain

```
Threat intel: campaña supply chain (npm/Python)
        │ hipótesis
        ▼
Splunk: filter npm OR python (~5 eventos)
        │
        ▼
npm postinstall (healthchk-lib@1.0.1) ──► PowerShell EncodeCommand
        │ CyberChef decode
        ▼
Invoke-WebRequest ──► http://global-update.wlndows.thm/SystemHealthUpdater.exe
        │
        ▼
%APPDATA%\SystemHealthUpdater.exe ──► HKCU\...\Run "Windows Update Monitor" (persistencia)
        │
        ▼
Timeline (T1195 → T1059 → T1547) ──► Threat Report aprobado
```

**Learning chain:** threat intel crea la hipótesis → Splunk filtra el ruido → IoC npm → decode del EncodeCommand → descarga + persistencia → cadena de 3 stages validada → informe final con la hipótesis probada.

**Lección:** *Un threat hunt progresa igual que una investigación IR pero al revés: se parte de la hipótesis (IoCs de intel) y se demuestra con evidencia del SIEM; la disciplina está en documentar tactic/technique/timestamp/IoC en cada paso y en convertir hallazgos en informe accionable.*

**MITRE ATT&CK:** T1195.002 Compromise Software Supply Chain · T1059.001 PowerShell · T1547.001 Registry Run Keys · T1043 (no vigente) — download inbound HTTP desde C2 staging.

**Fuente:** [TryHackMe - Threat Hunting Simulator: Health Hazard](https://tryhackme.com/room/threathuntingsimulatorhealthhazard)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
