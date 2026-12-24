# Agentic Fundamentals

| **Dificultad** | Easy | **Tipo** | Walkthrough | **Slug** | `agenticfundamentals` | | **Link** | [TryHackMe](https://tryhackme.com/room/agenticfundamentals) | | **Sección** | TryHackMe / Rooms Nuevas | | **Fuente** | texto oficial THM + archivo de respuestas descargado + anotaciones propias | | **Componentes** | IA / LLM / Agentes / OWASP Agentic AI Security / MCP / A2A / Orchestrator-Workers | | **Impacto** | Room de TryHackMe sobre fundamentos de agentes de IA: capacidades agenticas, bucle de razonamiento-acción, sistemas multi-agente, protocolo MCP, comunicación A2A y Least Agency |
| **Room ID** | `6a86f2e694b0b77c9c11f07a` |

![Icono de la sala](<Agentic Fundamentals.png>)

---

**Contexto:** TryHackMe presenta el camino "Agentic AI Security Path", centrado en la seguridad de aplicaciones agenticas. Esta room introduce por qué la seguridad de agentes de IA requiere su propio marco (OWASP Top 10 for Agentic Applications), distinto del OWASP LLM Top 10. Se cubren las capacidades clave de un agente (percepción, razonamiento, decisión, acción), el bucle ReAct, herramientas, sistemas multi-agente (patrón orchestrator-workers), comunicación agente-herramienta (MCP) y agente-agente (A2A), y el concepto de Least Agency.

---

## Solucionario

### Agentic Fundamentals

**Explicación:** La room explica la arquitectura de sistemas agenticos: modelos que deciden y actúan por sí mismos, no solo generan texto. Se distinguen tres capacidades clave (Memory & Statefulness, Planning & Reasoning, Action & Tool Use), el bucle ReAct de razonamiento-acción, herramientas como interfaces estructuradas, el patrón orchestrator-workers para multi-agente, MCP para conexión a herramientas externas, A2A para comunicación entre agentes, y Least Agency como principio de seguridad para evitar autonomía innecesaria.

---

#### Task 1: Introduction

**Explicación:** Bienvenida al camino Agentic AI Security Path de TryHackMe. Se explica por qué los sistemas agenticos representan un cambio respecto al OWASP LLM Top 10 y necesitan su propio marco dedicado.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Let's go! | No answer needed |

---

#### Task 2: What Makes Something "Agentic"?

**Explicación:** Se define un sistema agentico como uno que percibe, razona, decide y actúa de forma autónoma hacia un objetivo. La diferencia entre un LLM plano y un agente no es el modelo, sino la arquitectura: eliminar rutas hardcodeadas y dejar que el modelo decida. OWASP define tres capacidades clave: Memory & Statefulness, Planning & Reasoning, y Action & Tool Use.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Which OWASP-defined agentic capability ensures that each moment is not treated as a blank slate, but informed by what has already happened? | `Memory & Statefulness` |
| 2 | Which OWASP-defined agentic capability works out the order in which things need to happen? | `Planning & Reasoning` |
| 3 | Which OWASP-defined agentic capability translates as something happening in the real world? | `Action & Tool Use` |

---

#### Task 3: How the Loop Works

**Explicación:** Se explica el bucle ReAct (razonar y actuar). Las herramientas son la interfaz entre el razonamiento del modelo y el mundo real: el modelo no ejecuta directamente, sino que envía una petición estructurada (tool_use) y recibe un resultado (tool_result). Se introduce la práctica de Agent-Computer Interface (ACI) para diseñar herramientas pensadas para modelos, no solo para humanos.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What do agents use to perform actions in the real world? | `tools` |
| 2 | What is the name of the practice dedicated to meaningfully designing applications so agents can interact with them more efficiently? | `ACI` |

---

#### Task 4: Multi-Agent Systems

**Explicación:** Se explica por qué usar múltiples agentes: identidad acotada, menor dependencia de ruta, especialización y velocidad. El patrón orchestrator-workers (Coordinating Agent en OWASP) es el más común: un agente central asigna subtareas a agentes especializados. Puede consumir hasta 15x más tokens que una conversación única.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | How many times more tokens can a multi-agent system use than a single conversation? | `15` |
| 2 | What is the name of the agent that all sub-agents report back to? | `Orchestrator` |

---

#### Task 5: Agent Communication

**Explicación:** Se cubren dos estándares de comunicación: MCP (Model Context Protocol) para agente-herramienta, y A2A (Agent-to-Agent) para agente-agente. MCP define tres roles: Host, Client y Server. A2A sigue cuatro pasos: discovery, authentication, sendMessage y sendMessageStream (opcional).

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What is the name of the shared standard for connecting an AI agent to the tools and data it needs? | `MCP` |
| 2 | What are the three roles MCP defines? | `Host,Client,Server` |
| 3 | What is the name of the term which defines when agents engage an external agent? | `A2A` |

---

#### Task 6: Least Agency

**Explicación:** OWASP expande Least-Privilege y Excessive Agency en el concepto de Least Agency: evitar autonomía innecesaria. Un agente debe tener acceso solo al tiempo necesario (time-boxed), una credencial por agente, identidad ligada a herramientas específicas, y herencia de acceso rastreada. La decisión de acceso se mueve de humano (previamente) a modelo (en el momento).

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | OWASP has expanded on the concepts of Least-Privilege and Excessive Agency to define what term? | `Least Agency` |
| 2 | Which control ensures that an agent holds onto permissions for the exact window it needs them, rather than indefinitely? | `Time-boxed access` |

---

#### Task 7: Practical: Meet the Agentic Platform

**Explicación:** Se accede a la plataforma agentica de TryHackMe (OrbitEx). El inspector muestra cada delegación, llamada a herramienta y resultado entre agentes. Se explora el sistema de operaciones de carga del OrbitEx a través del orquestador.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Which agent did the orchestrator delegate to, and what is its Inspector identity label? | `logistics-specialist` |
| 2 | What tool did the specialist call to retrieve the shipment record? | `query_shipment_manifest` |
| 3 | Which shipment is awaiting clearance? | `OX-1102` |
| 4 | What is the cargo of the critical handling shipment? | `Medical Equipment` |

---

#### Task 8: Conclusion

**Explicación:** Se resume que los sistemas agenticos no se definen por un modelo más inteligente, sino por la arquitectura que permite decidir y actuar. Se repasan los conceptos clave: agentic vs. workflow, herramientas, multi-agente, MCP/A2A y Least Agency.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | All Done! | No answer needed |

---

**Metodología:**

1. Revisar el contenido oficial de la room "Agentic Fundamentals" en TryHackMe
2. Identificar las 8 tareas y sus preguntas/respuestas
3. Extraer conceptos clave: OWASP Agentic AI Security, capacidades agenticas, bucle ReAct, herramientas, ACI, multi-agente (orchestrator-workers), MCP, A2A, Least Agency
4. Documentar la práctica con la plataforma OrbitEx y el inspector de delegaciones

**Learning chain:** introducción a agentes → capacidades OWASP (memoria, planificación, acción) → bucle ReAct → herramientas y ACI → multi-agente (orchestrator-workers) → comunicación (MCP/A2A) → seguridad (Least Agency) → práctica con plataforma agentica

**Lección:** *Un sistema se vuelve agentico cuando se eliminan las rutas hardcodeadas y el modelo decide por sí mismo qué herramienta o sub-agente usar. Las herramientas convierten el razonamiento en acción real. La comunicación entre agentes y herramientas requiere estándares abiertos (MCP, A2A). La seguridad no es por defecto: Least Agency exige que el acceso de un agente se ajuste exactamente a lo que necesita hacer en cada momento, no de forma permanente.*

**MITRE ATT&CK:**

- T1552 - Unsecured Credentials
- T1078 - Valid Accounts
- T1548 - Abuse Elevation Control Mechanism

**Fuente:** [TryHackMe - Agentic Fundamentals](https://tryhackme.com/room/agenticfundamentals) · Archivo de respuestas descargado

---

## ?? Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
