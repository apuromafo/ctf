# Last Cookie Standing

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `raceconditions-aoc2026-k7m4qz9x2p` | | **Link** | [TryHackMe](https://tryhackme.com/room/adventofcyber2026) | | **Sección** | Advent of Cyber Tryhackme | | **Fuente** | texto oficial THM + anotaciones propias | | **Componentes** | Race Condition / Concurrency / Web Exploitation / HTTP POST / Business Logic | | **Impacto** | Día 12 del AoC 2026: explotar una race condition al emitir tokens de investigación simultáneamente para el mismo informe y obtener más de un token |


![Icono de la sala](<012 dia 12 - Last Cookie Standing.png>)

---

**Contexto:** Día 12 del calendario Advent of Cyber 2026 ("Last Cookie Standing"). La aplicación genera un token de investigación por informe mediante una petición `POST`. Si varias peticiones idénticas llegan a la vez antes de que el backend actualice su estado, la comprobación y la emisión del token no son atómicas y se pueden generar **múltiples tokens para el mismo informe**. La flag aparece al conseguir ese exceso de tokens.

---

## Solucionario

### Día 12: Last Cookie Standing

**Explicación:** Una **race condition** ocurre cuando varias peticiones interactúan con el mismo recurso casi al mismo tiempo y el resultado depende del **timing**. Aquí el flujo debería emitir **un** token por informe; el método HTTP usado para emitirlo es **POST**. Al enviar varias peticiones concurrentes se rompe esa invariante y el sistema entrega más de un token, revelando la flag.

El clasificador de IA que participa en el flujo **no es la causa raíz** de la vulnerabilidad: el fallo está en la lógica de negocio del backend, que no sincroniza ni hace atómica la operación de emisión.

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | What type of vulnerability can happen when multiple requests interact with the same resource at nearly the same time? | `Race condition` |
| 2 | What makes a race condition possible when several requests reach the same resource before the backend updates its state? | `Timing` |
| 3 | How many investigation tokens should one report generate? | `One` |
| 4 | What HTTP method is used to issue the token? | `POST` |
| 5 | Is the AI classifier the root cause of this vulnerability (yea/nay)? | `Nay` |
| 6 | What flag is revealed after you generate multiple investigation tokens for the same report? | `THM{one_token_too_many}` |

---

**Metodología:**

1. Interceptar la petición `POST` que genera el token de investigación de un informe
2. Reenviar la misma petición varias veces de forma simultánea (Burp Suite Repeater en paralelo, Turbo Intruder o un script con hilos)
3. Comprobar que se emiten varios tokens para el mismo informe
4. Leer la flag revelada por la condición de carrera

Ejemplo ilustrativo con peticiones concurrentes:

```bash
for i in $(seq 1 20); do
  curl -s -X POST "http://<objetivo>/api/reports/<id>/token" \
    -H "Cookie: session=<sesión>" &
done
wait
```

**Learning chain:** Flujo de emisión de token -> petición POST -> concurrencia -> estado no atómico -> race condition -> múltiples tokens -> flag

**Lección:** *Cuando una operación de negocio depende de "comprobar y luego actualizar", el timing puede romperla si no es atómica. La solución son transacciones, bloqueos o restricciones únicas en la base de datos (un token por informe) y claves de idempotencia, no culpar al componente de IA.*

**MITRE ATT&CK:**

- CWE-362 - Concurrent Execution using Shared Resource with Improper Synchronization (Race Condition)
- T1190 - Exploit Public-Facing Application
- Sin técnica ATT&CK Enterprise específica: es una vulnerabilidad de lógica de negocio

**Fuente:** [TryHackMe - Last Cookie Standing](https://tryhackme.com/room/adventofcyber2026)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
