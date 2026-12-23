# The Pickpocket

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `malwareawareness-aoc2026-593d0b1e31` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Malware / Infostealer / Credential Theft / Password Manager / MFA / Browser Security | | **Impacto** | Día 14 del AoC 2026: entender cómo un infostealer roba credenciales del navegador, por qué el gestor de contraseñas resiste el robo y revisar los logins exfiltrados para hallar la flag |


![Icono de la sala](<014 dia 14 - The Pickpocket.png>)

---

**Contexto:** Día 14 del calendario Advent of Cyber 2026 ("The Pickpocket"). Se analiza un **infostealer** (malware ladrón de información) que recopila credenciales guardadas en el navegador. El reto explica conceptos de malware (malicious software, troyano, spyware), la importancia de un gestor de contraseñas y MFA, por qué el cifrado del navegador es débil frente al malware que corre en la misma máquina y qué ocurre al apuntar la herramienta al vault de un gestor.

---

## Solucionario

### Día 14: The Pickpocket

**Explicación:** "Malware" es la abreviatura de **Malicious Software**. Un **Trojan** se disfraza de algo legítimo para que el usuario lo abra; el **Spyware** vigila y roba datos en silencio. En lugar de guardar contraseñas en el navegador conviene usar un **Password Manager** y activar **Multi-Factor Authentication (MFA)**.

El infostealer puede descifrar las contraseñas del navegador porque la clave que las desbloquea se guarda en el **mismo ordenador** que las contraseñas: si el malware se ejecuta con los permisos del usuario, puede acceder a ambas. Descargar copias "crackeadas" de software caro es **Nay** (no es seguro). La flag está oculta entre los logins robados. Al apuntar la herramienta al vault del gestor de contraseñas, no consigue robar **nada**.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What two words is “malware” short for? | `Malicious Software` |
| 2 | Which type of malware pretends to be something safe so that you’ll open it? | `Trojan` |
| 3 | Which type of malware quietly watches and steals your data? (One word) | `Spyware` |
| 4 | According to this task, what should you use instead of your browser to store your passwords? (Two words) | `Password Manager` |
| 5 | What is the name of the security habit, often called “two-step verification,” that requires a second thing besides your password to log in? (Two words, or its three-letter abbreviation) | `Multi-Factor Authentication` |
| 6 | The info stealer can read your scrambled browser passwords because the key that unlocks them is kept on the same [ ? ] as the passwords. (One word) | `Computer` |
| 7 | Is a cracked copy of expensive software a safe way to save money? (Yea/Nay) | `Nay` |
| 8 | What is the flag hidden among the stolen logins? | `THM{y0ur_br0ws3r_sp1lls_secr3ts}` |
| 9 | When you pointed the tool at the password manager vault, what did it manage to steal? (One word) | `Nothing` |

---

**Metodología:**

1. Repasar los tipos de malware y sus definiciones (malicious software, troyano, spyware)
2. Analizar la salida del infostealer sobre el perfil del navegador y localizar los logins robados
3. Encontrar la flag oculta entre esas credenciales exfiltradas
4. Apuntar la herramienta al vault del gestor de contraseñas y comprobar que no puede extraer nada
5. Identificar las medidas de protección: password manager, MFA y evitar software pirata

**Learning chain:** Malware -> infostealer -> credenciales del navegador -> clave local -> robo -> flag en los logins -> resistencia del vault -> mitigaciones (gestor + MFA)

**Lección:** *Guardar contraseñas en el navegador es cómodo pero arriesgado: cualquier malware que se ejecute en el equipo puede descifrarlas porque la clave vive en el mismo host. Un gestor de contraseñas con buena contraseña maestra, MFA y la prevención de software pirata reducen drásticamente el impacto de un infostealer.*

**MITRE ATT&CK:**

- T1555.003 - Credentials from Password Stores: Credentials from Web Browsers
- T1555 - Credentials from Password Stores
- T1204.002 - User Execution: Malicious File
- T1556 - Modify Authentication Process (evasión de MFA)

**Fuente:** [TryHackMe - The Pickpocket](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
