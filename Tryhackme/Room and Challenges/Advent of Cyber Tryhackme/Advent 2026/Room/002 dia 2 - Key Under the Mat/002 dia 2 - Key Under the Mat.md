# Key Under the Mat

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `passwordsecurity-aoc2026-vo0cxhha12` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Passwords / Credential Stuffing / Password Manager / MFA / OSINT / Checklist | | **Impacto** | Día 02 del AoC 2026: higiene de contraseñas, credential stuffing, patrones de teclado, gestor de contraseñas y MFA a través de tres mini-retos |


![Icono de la sala](<002 dia 2 - Key Under the Mat.png>)

---

**Contexto:** Día 02 del calendario Advent of Cyber 2026 ("Key Under the Mat"). Se repasan los errores más comunes al crear contraseñas (patrones de teclado como `qwerty` o `tyuiop`, reutilización de contraseñas) y las buenas prácticas: priorizar la longitud, usar un gestor de contraseñas y proteger la contraseña maestra. Después se resuelven tres mini-retos: **The Break-In**, **The Stalker's Notebook** y **The Spare Key**.

---

## Solucionario

### Día 02: Key Under the Mat

**Explicación:** El **credential stuffing** reutiliza contraseñas filtradas de un servicio para intentar entrar en otros servicios donde la víctima usó la misma clave. Los patrones de teclado (*keyboard walk pattern*) son secuencias como `qwerty` o `tyuiop`, fáciles de adivinar. La práctica más importante es la **longitud** de la contraseña; con un gestor solo hay que recordar la **master password**, y añadir **MFA** frena el impacto de una contraseña robada.

En los mini-retos se aplican estas ideas: una checklist de seguridad supera a los atacantes (**The Break-In**), las publicaciones personales filtran pistas (**The Stalker's Notebook**) y la autenticación multifactor detiene las brechas (**The Spare Key**).

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | Which attacker technique reuses the same leaked password across multiple services? | `Credential Stuffing` |
| 2 | What is the name of the error users make when they create passwords such as: qwerty, tyuiop? | `Keyboard walk pattern` |
| 3 | What is the most important best practice you should use in a password? | `Length` |
| 4 | What is the name of the password you can’t forget when you are using a password manager? | `master password` |
| 5 | What is the flag for The Break-In challenge? | `THM{Ch3ckl1st_B34ts_H4ck3rs}` |
| 6 | What is the flag for The Stalker’s Notebook challenge? | `THM{Y0ur_P0st5_4r3_Clu35}` |
| 7 | What is the flag for The Spare Key challenge? | `THM{MFA_St0ps_Br34ch3s}` |

---

**Metodología:**

1. Estudiar los conceptos de credential stuffing, patrones de teclado y longitud como factor principal de entropía
2. Comprender el papel del gestor de contraseñas y de la contraseña maestra
3. Resolver **The Break-In**: aplicar una checklist de seguridad
4. Resolver **The Stalker's Notebook**: correlacionar la información publicada en redes con pistas de contraseña
5. Resolver **The Spare Key**: comprobar cómo MFA bloquea el acceso aun con la contraseña comprometida

**Learning chain:** Contraseñas -> credential stuffing -> patrones débiles -> longitud -> password manager -> MFA -> mini-retos -> flags

**Lección:** *Una contraseña larga y única por servicio, guardada en un gestor con una buena contraseña maestra y protegida con MFA, rompe la cadena del credential stuffing; además, lo que se publica en redes sociales puede filtrar pistas sobre nuestras claves.*

**MITRE ATT&CK:**

- T1110.004 - Brute Force: Credential Stuffing
- T1110 - Brute Force (password guessing)
- T1078 - Valid Accounts
- T1589.001 - Gather Victim Identity Information: Credentials

**Fuente:** [TryHackMe - Key Under the Mat](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
