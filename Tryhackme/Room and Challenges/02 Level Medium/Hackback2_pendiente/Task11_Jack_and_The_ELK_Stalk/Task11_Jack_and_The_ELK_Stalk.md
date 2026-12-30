# Task 11: Jack and The ELK Stalk — HackBack2

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|---------|--------|-------------|---------|
| Medium | Networking | jack-and-the-elk-stalk | https://tryhackme.com/room/hackback2 | 02 Level Medium | TryHackMe | Elasticsearch, Kibana, CVE-2019-7609, LFI, OSINT | 2 flags |

---

**IP de la máquina:** `10.80.173.184`

## Resumen de resolución

El reto se basa en una instancia de **Elasticsearch 6.4.2** + **Kibana 6.4.2** desplegada sin autenticación. Se resuelven 2 preguntas:

| # | Pregunta | Respuesta | Formato | Estado |
|---|----------|-----------|---------|--------|
| 1 | [+100] Find the password in the database | `9Qs58Ol3AXkMWLxiEyUyyf` | ********************** (20 chars) | ✅ Correct Answer |
| 2 | [+200] Read the contents of the /root.txt file | `someELKfun` | ********** (10 chars) | ✅ Correct Answer |

---

## Paso a paso

### 1. Reconocimiento inicial (nmap)

```bash
nmap -sV -sC -T3 --max-parallelism 20 -oA recon 10.80.173.184
```

Puertos abiertos:
- `111/tcp` — rpcbind
- `8000/tcp` — http (SimpleHTTPServer 0.6, Python 3.7.4)
- `9200/tcp` — http (Elasticsearch REST API 6.4.2)
- `5601/tcp` — http (Elasticsearch Kibana)
- `9300/tcp` — elasticsearch (binary API)

Scripts guardados: `recon.nmap`, `probes.nmap`.

---

### 2. Flag 1 — Password en la base de datos (Elasticsearch 9200)

Elasticsearch estaba desplegado **sin autenticación**. Se enumeraron los índices:

```bash
curl http://10.80.173.184:9200/_cat/indices?v
```

Resultado:
```
health status index    uuid                   docs.count store.size
green  open   .kibana  LVBQAm6QT1m95lDwXSmUPA   1        4kb
yellow open   messages PrMUsu_GTgiPVv3wNWiXLw   200      43.3kb
```

Se consultaron los documentos del índice `messages` (Script `elk_enum.py`):

```bash
curl http://10.80.173.184:9200/messages/_search?size=1000&pretty=true
```

Entre los 200 mensajes, uno contenía credenciales de un usuario:

```json
{
  "sender": "mary",
  "receiver": "wendy",
  "message": "hey, can you access my dev account for me. My username is l33tperson and my password is 9Qs58Ol3AXkMWLxiEyUyyf"
}
```

**Flag 1:** `9Qs58Ol3AXkMWLxiEyUyyf` (20 caracteres ✅)

Guardado en: `elk_dump.txt`.

---

### 3. Flag 2 — Leer /root.txt (Kibana 5601)

El puerto 5601 ejecuta **Kibana 6.4.2**, vulnerable a **CVE-2019-7609** (prototype pollution RCE en el visualizador Timelion).

Se verificó la vulnerabilidad con el exploit de **LandGrey/CVE-2019-7609** (guardado como `cve_2019_7609.py`, parcheado para Python 3):

```bash
python cve_2019_7609.py -u http://10.80.173.184:5601
# [+] http://10.80.173.184:5601 maybe exists CVE-2019-7609 (kibana < 6.6.1 RCE) vulnerability
```

Se adaptó el exploit para leer `/root/root.txt` y enviar su contenido a un listener TCP local (puerto 8080). Scripts: `read_root.py`, `read_root2.py`, `read_root3.py`, `read_root4.py`.

El listener local:
```bash
python listener.py 8080   # guarda el contenido en root.txt.received
```

**Flag 2:** `someELKfun` (10 caracteres ✅) — confirmado por el usuario.

---

### 4. Otros vectores probados (sin éxito)

| Vector | Resultado |
|--------|-----------|
| SSH (22) con `l33tperson`/`9Qs58Ol3AXkMWLxiEyUyyf` | Solo acepta `publickey` |
| Elasticsearch Painless/Groovy scripting | Sandbox bloqueado |
| Kibana Timelion `/api/timelion/run` con JSON `sheets` | HTTP 500 (formato roto) |
| Kibana LFI `/api/console/api_server?apis=../../../root.txt` | Timeout / sin respuesta |
| SimpleHTTPServer (8000) path traversal | 404 File not found |

---

## Scripts guardados en esta carpeta

- `recon.nmap` / `recon.xml` — Escaneo inicial de puertos
- `probes.nmap` — Escaneo con scripts NSE (ssl-heartbleed, http-title, http-headers)
- `elk_enum.py` — Enumeración de Elasticsearch (índices, mapping, documentos)
- `elk_dump.txt` — Volcado completo de documentos (donde se encontró la password)
- `listener.py` — Listener TCP para recibir el contenido de /root/root.txt
- `kibana_rce.py`, `kibana_rce2.py`, `kibana_rce3.py`, `kibana_rce4.py` — Intentos de exploit CVE-2019-7609
- `kibana_test.py`, `kibana_test2.py`, `kibana_test3.py`, `kibana_api.py` — Pruebas de endpoints de Kibana
- `es_script.py` — Pruebas de scripting en Elasticsearch
- `cve_2019_7609.py` — Exploit original de LandGrey (parcheado para Python 3)
- `read_root.py`, `read_root2.py`, `read_root3.py`, `read_root4.py` — Versiones adaptadas para leer /root/root.txt

---

## 📎 Nota: Advent of Cyber 1 (2019) — Día 24

Esta misma máquina/escenario (**Jack and The ELK Stalk**) se reutilizó en el **Advent of Cyber 1 (2019), Día 24** de TryHackMe. El enfoque de resolución es idéntico: Elasticsearch sin autenticación para extraer credenciales y Kibana 6.4.2 vulnerable a **CVE-2019-7609** para lograr RCE y leer `/root/root.txt`.

---

## Flags / Banderas

1. `9Qs58Ol3AXkMWLxiEyUyyf` ✅ (20 chars)
2. `someELKfun` ✅ (10 chars)

---

**Estado:** Resuelto 2/2

**MITRE ATT&CK:** T1190 Exploit Public-Facing Application (CVE-2019-7609) · T1003 OS Credential Dumping (credenciales en Elasticsearch) · T1071 Application Layer Protocol (HTTP/Elasticsearch/Kibana)

**Fuente:** [TryHackMe - Task 11: Jack and The ELK Stalk — HackBack2](https://tryhackme.com/room/hackback2)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos. Este espacio no posee ninguna alianza con TryHackMe. No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
