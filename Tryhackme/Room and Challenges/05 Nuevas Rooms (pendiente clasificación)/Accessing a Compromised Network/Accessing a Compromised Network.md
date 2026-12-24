# Accessing a Compromised Network

| **Dificultad** | Medium | **Tipo** | Walkthrough | **Slug** | `accessingacompromisednetwork` | | **Link** | [TryHackMe](https://tryhackme.com/room/accessingacompromisednetwork) | | **Sección** | TryHackMe / Rooms Nuevas | | **Fuente** | texto oficial THM + archivo de respuestas descargado + anotaciones propias | | **Componentes** | Red / VPN / RDP / WinRM / WMI / Análisis de red / DFIR / Windows | | **Impacto** | Room de TryHackMe sobre acceso a red comprometida para DFIR: identificación de ingenieros de red, credenciales VPN, puertos, archivos, acceso por WinRM/WMI y flags ocultas |
| **Room ID** | `6a29eb4ecb670b60f57ecff1` |

![Icono de la sala](<Accessing a Compromised Network.png>)

---

**Contexto:** OpenDoor LTD, una empresa inmobiliaria del Reino Unido con una red de Active Directory de 2,500 usuarios, ha sido comprometida y sus datos han sido exfiltrados. El equipo de TI notó el ataque e isoló la red antes del cifrado de ransomware. Como especialista externo en DFIR, se debe acceder a la red comprometida para recolectar artefactos forenses de forma segura. Se exploran diferentes métodos de acceso: VPN, Remote Desktop (RustDesk/RDP), WinRM y WMI, considerando los riesgos de OPSEC y la contaminación de evidencia.

---

## Solucionario

### Accessing a Compromised Network

**Explicación:** La room guía a través del proceso de acceso a una red comprometida desde una perspectiva de DFIR. Primero se establece contacto con Jesse (Network Engineer de OpenDoor) para obtener acceso VPN y credenciales. Luego se configura acceso por Remote Desktop (RustDesk) a servidores fuera de la infraestructura VPN. Se solicita acceso a Active Directory (Domain Admin) y finalmente se accede a hosts mediante RDP, WinRM y WMI para recolectar artefactos forenses e identificar persistencia maliciosa.

---

#### Task 1: Introduction

**Explicación:** Se presenta el escenario: OpenDoor LTD ha sufrido un ataque de ransomware. La red de 2,500 usuarios de Active Directory ha sido comprometida y los datos exfiltrados. El objetivo es aprender métodos para alcanzar el entorno comprometido y recolectar artefactos forenses a escala de forma segura.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Let's begin! | No answer needed |

---

#### Task 2: Network Access Options

**Explicación:** Se deben explorar diferentes métodos para acceder a los hosts comprometidos: VPN, Remote Desktop o visita in-situ. Se recomienda VPN para exploración de red y acceso amplio, pero requiere convencer al equipo de TI de OpenDoor para obtener acceso completo considerando riesgos de OPSEC.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Who is responding to you? (Full name, role) | `Jesse Moore, Network Engineer` |
| 2 | What is the address of OpenDoor's VPN portal? | `vpn.opendoor.thm:10443` |
| 3 | What password was "created" for your VPN profile? | `kyWy213z` |

---

#### Task 3: Remote Desktop Scenario

**Explicación:** Se configura acceso por Remote Desktop usando RustDesk para conectarse a servidores fuera de la infraestructura VPN (como WEB-SRV01, posible "patient zero"). Se debe configurar el servidor de ID y Relay de RustDesk, obtener el código de conexión y contraseña de Jesse, y conectar a la máquina objetivo.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What is the RustDesk access code you received? | `448 236 499` |
| 2 | What is the provided Administrator's password? | `Secure!` |
| 3 | Access the host and navigate to the IIS root (C:\inetpub). What PHP file was backdoored with a web shell? | `contacts.php` |

---

#### Task 4: Access With EDR & RMM

**Explicación:** Se presenta una visión general de métodos alternativos de acceso usando EDR (CrowdStrike, Microsoft Defender) o herramientas RMM (MeshCentral, Intune). Se discuten los riesgos de usar herramientas no probadas o comprometidas durante una respuesta a incidentes.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | _(Informativo: EDR y RMM como métodos alternativos de acceso)_ | No answer needed |

---

#### Task 5: Requesting AD Credentials

**Explicación:** El acceso VPN permite llegar a los hosts pero no autenticarse en ellos. Se deben solicitar credenciales de Active Directory (Domain Admin) a Jesse para autenticar en los hosts. Se discuten políticas de seguridad vs necesidades de DFIR y la selección de objetivos iniciales (Domain Controllers, servidores expuestos a Internet, hosts señalados, estaciones de trabajo de admins de TI).

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Does the VPN profile already grant you AD access? (Yea/Nay) | `Nay` |
| 2 | What DA username have you received from Jesse? | `da.ext-incident` |

---

#### Task 6: WinRM and WMI Access

**Explicación:** Se explora cómo autenticarse en hosts mediante RDP, WinRM y WMI. WinRM permite ejecución de comandos sin almacenar credenciales en el host objetivo y soporta ejecución a escala. WMI es útil cuando WinRM no está disponible pero no soporta transferencia de archivos ni shell interactivo. Se identifican procesos de sesión, flags y persistencia maliciosa mediante WMI Win32_StartupCommand.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Open a RDP session as Administrator. What session name does the `quser` command show? | `rdp-tcp#0` |
| 2 | Now open a WinRM session as ServiceUser. Does `quser` show your session in the list? (Yea/Nay) | `Nay` |
| 3 | Open flag.txt in the ServiceUser's Documents. What is the flag's value? | `THM{similar_to_ssh_right?}` |
| 4 | WMI's `Win32_StartupCommand` shows a suspicious entry. What is the full malicious command persisting in startup? | `C:\Users\Public\Pictures\shell.exe` |

---

#### Task 7: Conclusion

**Explicación:** Se resume el flujo para alcanzar y acceder a hosts comprometidos, identificando los riesgos en cada etapa. Se enfatiza el factor humano en DFIR: la comunicación y cooperación con el equipo de TI del cliente son críticas para una respuesta a incidentes exitosa.

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Complete the room! | No answer needed |

---

**Metodología:**

1. Establecer contacto con Jesse (Network Engineer de OpenDoor) para obtener información inicial
2. Obtener credenciales y URL de la VPN portal (`vpn.opendoor.thm:10443`, contraseña `kyWy213z`)
3. Configurar RustDesk para acceso por Remote Desktop a hosts fuera de la VPN (código `448 236 499`, contraseña `Secure!`)
4. Identificar archivo backdooreado en IIS (`contacts.php`)
5. Solicitar credenciales de Domain Admin a Jesse (`da.ext-incident`)
6. Acceder a hosts mediante RDP, WinRM y WMI para recolectar artefactos forenses
7. Identificar procesos de sesión (`rdp-tcp#0`), flag oculta (`THM{similar_to_ssh_right?}`) y persistencia maliciosa (`C:\Users\Public\Pictures\shell.exe`)

**Learning chain:** contacto con Jesse → credenciales VPN → acceso por VPN → RustDesk/RDP → archivo backdooreado → credenciales AD (Domain Admin) → acceso por RDP/WinRM/WMI → artefactos forenses → flags → persistencia maliciosa

**Lección:** *El acceso a una red comprometida desde una perspectiva de DFIR requiere combinar múltiples métodos (VPN, RDP, WinRM, WMI) según el escenario. La comunicación con el equipo de TI del cliente es crítica para obtener credenciales y evitar la contaminación de evidencia. Las herramientas de acceso remoto (AnyDesk, TeamViewer, RustDesk) deben usarse con cuidado para no mezclar huellas del investigador con las del atacante.*

**MITRE ATT&CK:**

- T1021 - Remote Services
- T1078 - Valid Accounts
- T1552 - Unsecured Credentials
- T1555 - Credentials from Password Stores
- T1059 - Command and Scripting Interpreter
- T1547.001 - Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder

**Fuente:** [TryHackMe - Accessing a Compromised Network](https://tryhackme.com/room/accessingacompromisednetwork) · Archivo de respuestas descargado

---

## ?? Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
