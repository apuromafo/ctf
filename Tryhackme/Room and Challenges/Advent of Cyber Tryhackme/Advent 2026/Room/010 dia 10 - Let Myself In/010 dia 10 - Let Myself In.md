# Let Myself In

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `sqli-aoc2026-doaxahxvpp` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | SQL Injection / Authentication Bypass / SQL Comments / Parameterised Queries | | **Impacto** | Día 10 del AoC 2026: bypass del login mediante inyección SQL, obtención de la flag en el panel de administración y estudio de las consultas parametrizadas como defensa |


![Icono de la sala](<010 dia 10 - Let Myself In.png>)

---

**Contexto:** Día 10 del calendario Advent of Cyber 2026 ("Let Myself In"). Un formulario de inicio de sesión construye la consulta SQL concatenando directamente lo que escribe el usuario. Aprovechando un **SQL Injection** se altera la lógica de autenticación para entrar como administrador sin conocer la contraseña; el reto también repasa el comentario SQL (`--`) y la defensa con **consultas parametrizadas**.

---

## Solucionario

### Día 10: Let Myself In

**Explicación:** La inyección SQL permite manipular la consulta que ejecuta la base de datos a través de la entrada del usuario. En un login vulnerable, una entrada como `admin' -- -` puede cerrar la cadena del usuario y convertir el resto en un **comentario** (`--`), de modo que la comprobación de contraseña queda anulada. Al iniciar sesión como administrador, el dashboard muestra la flag.

La defensa correcta son las **parameterised queries** (consultas parametrizadas): el input se trata como dato y no como código SQL ejecutable.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What type of vulnerability allows an attacker to manipulate SQL queries through user input? | `SQL Injection` |
| 2 | What is the flag displayed on the admin dashboard after successfully bypassing the login? | `THM{SN34K3D_P45T_TH3_FR0NT_D00R}` |
| 3 | What type of SQL query defence treats user input as data rather than executable code? | `Parameterised Queries` |
| 4 | In SQL, what is the name for the — sequence that tells the database to ignore the rest of a line? | `comment` |

---

**Metodología:**

1. Probar el campo de usuario con una comilla simple para detectar errores de SQL
2. Construir un payload de bypass de autenticación (por ejemplo `admin' -- -`) y enviarlo con cualquier contraseña
3. Acceder al panel de administración y leer la flag
4. Comprender la mitigación: consultas parametrizadas y validación de entrada

Ejemplo ilustrativo del principio:

```text
usuario: admin' -- -
contraseña: cualquiercosa
```

**Learning chain:** Formulario de login -> entrada reflejada en SQL -> inyección -> comentario `--` -> bypass de autenticación -> flag -> defensa con parameterised queries

**Lección:** *Nunca se debe concatenar entrada del usuario dentro de una consulta SQL: usar consultas parametrizadas (o un ORM seguro) hace que el input se trate como dato. Un solo login vulnerable puede exponer todo el panel de administración.*

**MITRE ATT&CK:**

- T1190 - Exploit Public-Facing Application
- T1078 - Valid Accounts
- CWE-89 - SQL Injection

**Fuente:** [TryHackMe - Let Myself In](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
