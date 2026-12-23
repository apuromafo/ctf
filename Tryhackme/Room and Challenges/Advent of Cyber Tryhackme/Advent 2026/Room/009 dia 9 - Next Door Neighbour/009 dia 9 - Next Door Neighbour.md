# Next Door Neighbour

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `idor-aoc2026-n8fbmwsa5v` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | IDOR / Broken Object Level Authorization / Web Exploitation / Access Control | | **Impacto** | Día 09 del AoC 2026: manipular el parámetro `user_id` de la URL para acceder a las notas de otro usuario (IDOR) y obtener la flag del jefe de seguridad |


![Icono de la sala](<009 dia 9 - Next Door Neighbour.png>)

---

**Contexto:** Día 09 del calendario Advent of Cyber 2026 ("Next Door Neighbour"). La aplicación muestra las notas de la cuenta según el parámetro `user_id` de la barra de direcciones. Si el servidor confía en ese identificador sin comprobar que pertenece a la sesión autenticada, se produce un **IDOR** (Insecure Direct Object Reference): basta cambiar el número para leer las notas de otra persona.

---

## Solucionario

### Día 09: Next Door Neighbour

**Explicación:** El parámetro que decide qué cuenta se muestra es **`user_id`**. Al modificarlo en la URL se accede a las notas de otras cuentas; en la cuenta del **head of security** aparece la flag almacenada en sus notas. La causa es la falta de autorización a nivel de objeto: el backend valida que haya sesión, pero no que el objeto solicitado pertenezca al usuario.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What is the name of the parameter in the address bar that decides which account is displayed? | `user_id` |
| 2 | What flag is stored in the head of security’s account notes? | `THM{n3v3r_ch3ck3d_th3_t1ck3t}` |

---

**Metodología:**

1. Iniciar sesión en la aplicación y observar la URL de las notas
2. Identificar el parámetro `user_id` y probar valores de otras cuentas (enumeración secuencial)
3. Localizar la cuenta del jefe de seguridad y leer sus notas
4. Extraer la flag

Ejemplo ilustrativo:

```text
GET /notes?user_id=1
GET /notes?user_id=2
```

**Learning chain:** Aplicación web -> parámetro `user_id` -> manipulación de referencia directa -> IDOR -> notas de otro usuario -> flag

**Lección:** *La autorización debe comprobarse en el servidor para cada objeto: nunca basta con ocultar botones o confiar en un identificador enviado por el cliente. Usar referencias no predecibles y validar la propiedad del recurso evita los IDOR.*

**MITRE ATT&CK:**

- T1190 - Exploit Public-Facing Application
- T1078 - Valid Accounts
- CWE-639 - Authorization Bypass Through User-Controlled Key (IDOR)

**Fuente:** [TryHackMe - Next Door Neighbour](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
