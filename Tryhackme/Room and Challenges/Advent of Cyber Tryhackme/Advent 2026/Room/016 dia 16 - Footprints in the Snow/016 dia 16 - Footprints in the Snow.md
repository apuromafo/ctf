# Footprints in the Snow

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `loganalysis-aoc2026-84rlodr7fx` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Linux Forensics / Log Analysis / SSH / Brute Force / Hydra / Incident Response | | **Impacto** | Día 16 del AoC 2026: analizar logs de autenticación en un host comprometido para confirmar un ataque de fuerza bruta con Hydra, identificar usuarios objetivo y la cuenta comprometida |


![Icono de la sala](<016 dia 16 - Footprints in the Snow.png>)

---

**Contexto:** Día 16 del calendario Advent of Cyber 2026 ("Footprints in the Snow"). Hay un host Linux comprometido y se pide investigar sus huellas: el UID del usuario, los intentos de autenticación registrados y si hubo realmente un ataque de fuerza bruta. A partir de los logs hay que identificar la IP atacante, los usuarios probados, la cuenta que existe en el sistema y el momento exacto en que se descifró su contraseña.

---

## Solucionario

### Día 16: Footprints in the Snow

**Explicación:** Al ejecutar `id` en el host comprometido se ve el **UID 1002**. **Hydra** es una herramienta habitual para ataques de fuerza bruta, y el análisis de los logs confirma que el servidor **sí** sufrió un ataque de este tipo (`Yea`) desde la IP **`192.168.130.54`**. Los usuarios probados, en orden alfabético, fueron **`it-admin, it-backup, it-support`**; de ellos, el único que existe realmente en el sistema es **`it-support`**.

El primer acierto de contraseña para el usuario activo ocurrió el **`2026-07-28 10:27:29`**, que se identifica buscando el primer inicio de sesión aceptado tras la ráfaga de intentos fallidos.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What UID number do you see after running the id command on the compromised host? | `1002` |
| 2 | Which tool do attackers regularly use for brute-force attacks? | `Hydra` |
| 3 | Was the server actually under a brute-force attack? (Answer Format: Yea/Nay) | `Yea` |
| 4 | Which IP address was used for the brute-force attack? | `192.168.130.54` |
| 5 | Which users were targeted by the brute-force attack? List them in alphabetical order. | `it-admin, it-backup, it-support` |
| 6 | Which of the user accounts actually exists on the system? | `it-support` |
| 7 | When was the active user’s password first cracked during the brute-force attack? (Answer Format: YYYY-MM-DD HH:MM:SS) | `2026-07-28 10:27:29` |

---

**Metodología:**

1. Ejecutar `id` en el host para obtener el UID del usuario comprometido
2. Revisar los logs de autenticación (por ejemplo `/var/log/auth.log` o `journalctl -u ssh`) en busca de intentos fallidos repetidos
3. Confirmar el patrón de fuerza bruta, identificar la IP origen (`192.168.130.54`) y los nombres de usuario probados
4. Verificar qué cuenta existe en el sistema (`/etc/passwd`) y localizar el primer login aceptado con su timestamp
5. Correlacionar el momento del acierto con el ataque

Comandos de apoyo:

```bash
id
cat /etc/passwd
grep -Ei "Failed password|Accepted password|Invalid user" /var/log/auth.log
lastlog | grep it-support
```

**Learning chain:** Host Linux -> `id`/UID -> logs de autenticación -> patrón de fuerza bruta -> IP atacante -> usuarios objetivo -> cuenta válida -> primer login aceptado -> flag temporal

**Lección:** *Los logs de autenticación conservan las huellas completas de un ataque de fuerza bruta: origen, usuarios probados y el instante del acierto. Contraseñas robustas, MFA, deshabilitar el login por contraseña en SSH, Fail2ban y alertas sobre ráfagas de fallos reducen el riesgo y aceleran la detección.*

**MITRE ATT&CK:**

- T1110 - Brute Force (T1110.001 Password Guessing / T1110.003 Password Spraying)
- T1078 - Valid Accounts
- T1021.004 - Remote Services: SSH

**Fuente:** [TryHackMe - Footprints in the Snow](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
