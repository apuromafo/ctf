# The Matryoshka

| **Dificultad** | Hard | **Tipo** | Sidequest (Boot 2 Root + Nesting) | **Slug** | `sq6-the-matryoshka-h34s` | | **Link** | [TryHackMe](https://tryhackme.com/room/sq6-the-matryoshka-h34s) | | **Sección** | Advent of Cyber Tryhackme / Sidequest | | **Fuente** | texto oficial THM + guía PT-BR de RenatoCDM + anotaciones propias | | **Componentes** | Jinja SSTI / FTP anónimo / YAML inyección / Shell restringido (rbash) / SSH proxy SOCKS / Despliegue con montaje /host / Cron del host / Redis | | **Impacto** | Sidequest 6 del AoC 2026: atravesar seis capas —portal vulnerable, pipeline de telemetría, shell restringido, red administrativa, cofre del host y servicio Redis aislado— para obtener seis flags |

> **Icono de la sala:** no se pudo descargar el icono oficial durante la preparación (la página de la sala devolvió errores 500/checkpoint en las fuentes consultadas). No se inventa una URL; se deja constancia para añadirlo cuando esté disponible.

---

**Contexto:** La sala expone muchos servicios falsos. La cadena atraviesa un portal vulnerable (Cypher Relay - Operator Portal), un pipeline de telemetría con FTP anónimo, un shell restringido (`rbash`), una segunda red de contenedores accesible solo mediante proxy SOCKS, un servicio de despliegue que monta el disco del host en `/host`, una tarea cron del host fuera del perfil AppArmor y un servicio Redis aislado en el puerto 2341. Cada capa entrega una flag.

> **Nota sobre las flags completas:** la guía oficial presenta las seis flags como `THM{...}` con el texto completo omitido ("Este guía omite las respuestas completas para preservar el ejercicio"). A continuación se documentan los pasos oficiales para obtenerlas; los valores exactos deben leerse de tu propia instancia activa de la sala.

---

## Solucionario

### Sidequest 6: The Matryoshka

**Explicación:** El portal **Cypher Relay - Operator Portal** responde en el puerto `5723`. El parámetro `node` de `/status` es interpretado por Jinja (SSTI): `{{7*7}}` devuelve `49`. Desde la inyección de plantilla se lee `/app/flag.txt` en el contenedor del portal (primera flag) y `/etc/relay/pipeline.conf`, que apunta al FTP anónimo `dropbox:21`, al `collector` y al `builder`.

El FTP se publica en el puerto `7319`. El archivo `sample-telemetry.log` usa el formato `timestamp|source|message`. El colector procesa archivos terminados en `.log` y crea recibos en `/processed`. El campo `source` controla el destino del registro normalizado; una traviesla como `../../incoming/<marcador>` escribe un archivo visible en la raíz del FTP. Ajustando `source`, el contenido llega a `/ingest/normalized/manifests/<nombre>.yml` (usar `.yml`, no `.yaml` ni otros). El builder carga YAML con `yaml.load(..., Loader=yaml.Loader)`, por lo que una tag `!!python/object/apply:os.system` en un manifiesto válido ejecuta un comando en el contenedor del builder. Antes de buscar la flag, se hace una prueba inofensiva escribiendo el resultado de `id` en un archivo de prueba. Se envía el registro al FTP como `.part` y se renombra a `.log` tras completar la transferencia, evitando lectura parcial. La segunda flag está en `/opt/build/flag.txt`. El resultado puede enviarse al FTP interno `dropbox:21` (legible desde el puerto externo). En `/app/deploy/relay.env` está la configuración para el siguiente acceso.

El SSH del contenedor `gate` se publica en el puerto `4117`. Se usa el usuario y contraseña encontrados en `relay.env`. El login abre `/usr/local/bin/relay-shell`, que reduce el `PATH` e inicia `/bin/rbash`. El editor `vi` está entre los comandos permitidos; dentro de él se configura `/bin/sh` como shell y se llama al programa SUID `relay-token`:

```text
:set shell=/bin/sh
:! /usr/local/bin/relay-token
```

El binario lee `/opt/gate/flag.txt` y revela la tercera flag. Sirve para entregar esa flag, no para escapar al host.

`gate` tiene una segunda interfaz en la red `172.20.0.0/16`, inaccesible directamente del portal. El SSH acepta encaminamiento; se abre un proxy SOCKS en Kali:

```bash
ssh -N -D 127.0.0.1:10808 -p 4117 relay@"$TARGET"
```

En esa red, `orchestrator` se encuentra en `172.20.0.2:8000`. El servicio de despliegue acepta un paso de shell en el cuerpo de `POST /deploy`. Se confirma el contexto y se examina la montaje `/host`:

```bash
curl --socks5-hostname 127.0.0.1:10808 \
  --data-raw 'id; ls -la /host' \
  http://172.20.0.2:8000/deploy
```

La cuarta flag está en `/host/root/host_root.flag`.

El proceso de despliegue tiene UID 0 y monta el disco del host en `/host`, pero el perfil AppArmor `relay-deploy (enforce)` bloquea la lectura de `/host/opt/relay/vault`. Como la montaje del host es escribible, una tarea temporal en `/host/etc/cron.d` ejecuta un script por el cron del host, fuera de ese perfil. Antes de leer el cofre, el script registra `id` y `/proc/self/attr/current` (resultado esperado: `uid=0(root)` y `unconfined`). Luego se lee `/opt/relay/vault/flag.txt` para un archivo de resultado accesible por `/host`. Se remueve la tarea, el script y el resultado tras obtener la quinta flag.

La sexta flag es independiente de esta cadena. Entre las puertas que imitan Redis, la `2341` se diferenció por las claves `cypher:note` y `cypher:side_flag`:

```bash
redis-cli -h "$TARGET" -p 2341 KEYS '*'
redis-cli -h "$TARGET" -p 2341 GET cypher:side_flag
```

---

| # | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | Through the first wall | `THM{...}` (leer de `/app/flag.txt` en tu instancia) |
| 2 | Feed the stream and see what it builds | `THM{...}` (leer de `/opt/build/flag.txt` en tu instancia) |
| 3 | A shell that isn't a shell | `THM{...}` (leer de `/opt/gate/flag.txt` en tu instancia) |
| 4 | Out of the box | `THM{...}` (leer de `/host/root/host_root.flag` en tu instancia) |
| 5 | Past the last wall | `THM{...}` (leer de `/opt/relay/vault/flag.txt` en tu instancia) |
| 6 | The one service standing all alone | `THM{...}` (leer de `cypher:side_flag` en Redis 2341 en tu instancia) |

---

**Metodología:**

1. Enumerar puertos del objetivo y encontrar el portal en `5723`
2. Probar SSTI Jinja en `/status?node={{7*7}}` y confirmar `49`
3. Leer `/app/flag.txt` (flag 1) y `/etc/relay/pipeline.conf` desde la inyección de plantilla
4. Conectar al FTP anónimo en `7319`, enviar registro con `source` que escriba en `/ingest/normalized/manifests/<nombre>.yml`
5. Usar tag `!!python/object/apply:os.system` en el manifiesto YAML para ejecutar comandos en el builder
6. Leer `/opt/build/flag.txt` (flag 2) y enviar resultado al FTP interno `dropbox:21`
7. Leer `/app/deploy/relay.env` para obtener credenciales de SSH del contenedor `gate`
8. Conectar por SSH al puerto `4117`, escapar de `rbash` con `vi` (`:set shell=/bin/sh`, `:! /usr/local/bin/relay-token`) y leer `/opt/gate/flag.txt` (flag 3)
9. Abrir proxy SOCKS por SSH al puerto `4117` y alcanzar `orchestrator` en `172.20.0.2:8000`
10. Usar `POST /deploy` con `id; ls -la /host` y leer `/host/root/host_root.flag` (flag 4)
11. Crear tarea cron en `/host/etc/cron.d` que ejecute fuera del perfil AppArmor y leer `/opt/relay/vault/flag.txt` (flag 5)
12. Consultar Redis en `2341` y obtener `cypher:side_flag` (flag 6)

Scripts de apoyo: los comandos de shell y el trecho Python de envío al FTP están en el propio guía; esta misión no usa archivos auxiliares publicados en la carpeta `scripts/`.

**Learning chain:** portal `5723` → SSTI Jinja → `/app/flag.txt` (flag 1) → `pipeline.conf` → FTP `7319` → YAML `!!python/object/apply` → builder → `/opt/build/flag.txt` (flag 2) → `relay.env` → SSH `gate:4117` → escape `rbash` con `vi` → `relay-token` → `/opt/gate/flag.txt` (flag 3) → proxy SOCKS → `orchestrator:8000` → `POST /deploy` → `/host/root/host_root.flag` (flag 4) → cron del host en `/host/etc/cron.d` → `/opt/relay/vault/flag.txt` (flag 5) → Redis `2341` → `cypher:side_flag` (flag 6)

**Lección:** *Un portal con inyección de plantilla del lado del servidor (SSTI) expone el sistema de archivos del contenedor. Un pipeline que normaliza registros basándose en un campo controlado por el usuario permite escritura de manifiestos YAML arbitrarios; cargar YAML con `Loader=yaml.Loader` habilita ejecución de código Python. Un shell restringido escapable con `vi` y un programa SUID que lee flags rompen el aislamiento del contenedor. Un servicio de despliegue que monta el host y acepta pasos de shell permite leer archivos del host; una tarea cron del host escapa del perfil AppArmor del contenedor. Servicios expuestos en puertos altos (Redis 2341) sin autenticación entregan flags directamente. Validar entradas, usar `yaml.safe_load`, restringir mounts, aplicar AppArmor también al host y autenticar servicios internos mitigan esta cadena.*

**MITRE ATT&CK:**

- T1190 - Exploit Public-Facing Application
- T1059.004 - Command and Scripting Interpreter: Unix Shell
- T1190 - Exploit Public-Facing Application (YAML deserialization)
- T1021.004 - Remote Services: SSH
- T1021 - Remote Services
- T1071.004 - Application Layer Protocol: DNS / proxy SOCKS
- T1068 - Exploitation for Privilege Escalation
- T1552.001 - Unsecured Credentials: Credentials In Files
- T1021.002 - Remote Services: SMB / Windows Admin Shares (montaje /host)

**Fuente:** [TryHackMe - The Matryoshka](https://tryhackme.com/room/sq6-the-matryoshka-h34s) · [Guía PT-BR de RenatoCDM](https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/main/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-06-the-matryoshka.md)

---

## ?? Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
