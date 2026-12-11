# Wi-Fi Fundamentals and Reconnaissance

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Easy | Walkthrough | `wififundamentalsandrecon` | [TryHackMe](https://tryhackme.com/room/wififundamentalsandrecon) | 01 Level Easy | tryhackme.com/room/wififundamentalsandrecon + simontaplin.net | Wi-Fi, 802.11, airodump-ng, airmon-ng, mdk4, wpa_supplicant, monitor mode | Recon de redes inalámbricas: BSSIDs, ESSIDs, canales, cifrado, clientes y SSIDs ocultos |

---

**Contexto:** Apertura del módulo **Wi-Fi Hacking**. Sala de reconocimiento wireless puro (sin ataque activo): poner la interfaz en monitor mode, escanear 2.4 GHz y 5 GHz con `airodump-ng`, leer columnas (BSSID, PWR, ENC, CIPHER, AUTH, ESSID), identificar clientes asociados y nombres que los clientes siguen pidiendo (probes), y desvelar una red oculta con `mdk4` + `wpa_supplicant`.

> **ES:** Sala de fundamentos Wi-Fi y reconocimiento: frame types de 802.11 (beacon, probe requests), monitor mode con `airmon-ng`, escaneo con `airodump-ng --band bg` / `--band a -c 44`, columnas ENG/CIPHER/AUTH, clientes `(not associated)` y probes, red oculta `Staff-Net` revelada con `mdk4 ... p -t <BSSID> -f <wordlist>` y unida con `scan_ssid=1`.
> **EN:** Wi-Fi fundamentals and recon room: 802.11 frame types (beacons, probe requests), monitor mode with `airmon-ng`, scanning with `airodump-ng --band bg` / `--band a -c 44`, ENC/CIPHER/AUTH columns, `(not associated)` clients with probes, hidden network `Staff-Net` uncovered with `mdk4` and joined with `scan_ssid=1`.

## Solucionario

### Task 1: Fundamentos 802.11

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 1.1 What is the term for the MAC address that uniquely identifies a single access point? | `BSSID` |
| 1.2 What term describes the human-readable name of a wireless network? | `SSID` |

### Task 2: Frame types de 802.11

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 2.1 Which type of 802.11 frame does an access point broadcast periodically to advertise its presence? | `Beacon Frame` |
| 2.2 Which management frame does a client send to actively search for a network by name? | `Probe Request` |

### Task 3: Monitor mode

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 3.1 After running `sudo airmon-ng start wlan0`, what is the name of the monitor-mode interface that is created? | `wlan0mon` |

*Workflow: `airmon-ng check kill` (para NetworkManager/wpa_supplicant) → `airmon-ng start wlan0` → verificación con `iw dev` (`type monitor`).*

### Task 4: Escaneo con airodump-ng (5 GHz / enterprise)

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 4.1 What value appears in the AUTH column for an enterprise (802.1X) network? | `MGT` |
| 4.2 What channel are the enterprise networks operating on? | `44` |
| 4.3 How many access points are broadcasting the ESSID `CorpNet`? | `2` |

### Task 5: Redes ocultas

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 5.1 What is the SSID of the hidden network you uncovered? | `Staff-Net` |
| 5.2 Which channel does the hidden network operate on? | `11` |
| 5.3 In `airodump-ng`, a hidden network's ESSID field shows a blank name and a length in the form `<length: N>`. What is `N` here? | `9` |
| 5.4 Which `wpa_supplicant` option makes the client probe for a network by name rather than wait for its beacons? | `scan_ssid=1` |
| 5.5 Join the network you uncovered and read the panel on its gateway. What flag does it return? | `THM{0e6521916c3adf08e5b6830f6675351e4eebec92}` |

*Revelado con: `mdk4 wlan0mon p -t F0:9F:C2:6A:88:26 -f /home/user/wordlists/ssid-names.txt` y luego `wpa_supplicant` en `wlan1` con `scan_ssid=1`.*

### Task 6: Guardar capturas / Conclusion

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| 6.1 Which `airodump-ng` flag writes the captured data to files? | `-w` |

*Con `-w` se producen `*.cap` (crudo, el importante para crackear), `*.csv` (resumen grepeable), `*.kismet.csv`, `*.kismet.netxml` y `*.log.csv`; con `--bssid` + `-c` se bloquea el hopping y se queda en el objetivo.*

### Tabla de preguntas y respuestas

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | MAC única del access point | `BSSID` |
| 2 | Nombre legible de la red | `SSID` |
| 3 | Frame periódico que anuncia la AP | `Beacon Frame` |
| 4 | Frame que envía el cliente para buscar red por nombre | `Probe Request` |
| 5 | Interfaz monitor tras `airmon-ng start wlan0` | `wlan0mon` |
| 6 | AUTH de una red enterprise (802.1X) | `MGT` |
| 7 | Canal de las redes enterprise | `44` |
| 8 | ¿Cuántas APs transmiten `CorpNet`? | `2` |
| 9 | SSID de la red oculta | `Staff-Net` |
| 10 | Canal de la red oculta | `11` |
| 11 | `N` en `<length: N>` de la red oculta | `9` |
| 12 | Opción wpa_supplicant para probe por nombre | `scan_ssid=1` |
| 13 | Flag del gateway tras unirse | `THM{0e6521916c3adf08e5b6830f6675351e4eebec92}` |
| 14 | Flag de airodump-ng para escribir captures a fichero | `-w` |

> **Nota de validación:** valores contrastados con la página de respuestas de Simon Taplin (simontaplin.net, 23/09/2026, completes with evidence) y el propio texto oficial del room (workflows, labs outputs y columnas explicadas 1:1 con las respuestas). English: answers cross-checked against Simon Taplin's answers post and the official room content.

---

**Metodología:**

1. **Paso / Step - Preparar la interfaz:** `airmon-ng check kill` (trae procesos que molestan), `airmon-ng start wlan0`, confirmar `wlan0mon` con `iw dev`.
2. **Paso / Step - Barrido 2.4 GHz:** `airodump-ng --band bg wlan0mon`, 30-60 s de sweep; leer BSSID/PWR/Beacons/#Data/CH/MB/ENC/CIPHER/AUTH/ESSID.
3. **Paso / Step - Barrido 5 GHz:** `airodump-ng --band a -c 44 wlan0mon` (las redes enterprise están en el canal 44; fuera de alcance los vecinos `88:15:44:*`).
4. **Paso / Step - Estaciones y probes:** sección inferior; clientes `(not associated)` con `Probes` revelan nombres (precondición de rogue AP) que no transmite ninguna AP.
5. **Paso / Step - Red oculta:** BSSID `F0:9F:C2:6A:88:26` canal 11 `<length: 9>`; `mdk4 ... p -t <BSSID> -f <wordlist>` hasta que responde `Staff-Net`; unirse con `wpa_supplicant` + `scan_ssid=1`.
6. **Paso / Step - Persistir la evidencia:** `-w` + `--bssid`/`-c` para capturas enfocadas e inventario de targets (ESSID/BSSID, canal, seguridad, clientes).

### Cadena de ataque / Attack Chain

```
wlan0 (managed)
   │ airmon-ng check kill / start
   ▼
wlan0mon (monitor)
   │ airodump-ng --band bg / a -c 44
   ▼
Mapa de redes: BSSID/ESSID/CH/ENC/CIPHER/AUTH
   │ sección STATION: asociados + (not associated) + Probes
   ▼
Red oculta CH11 <length:9> ──mdk4 p──► Staff-Net ──scan_ssid=1──► acceso
   │ -w captures (.cap/.csv)
   ▼
Inventario de targets (dónde atacar en los rooms siguientes)
```

**Learning chain:** beacon frames anuncian las APs → probes en claro revelan redes buscadas → monitor mode + airodump-ng mapea todo → red oculta cae al forzar probe responses → `-w` guarda las capturas para los ataques siguientes.

**Lección:** *La observación en 802.11 no toca la red, pero decide qué red es vulnerable a qué: beacons y frames de gestión viajan sin cifrar, y eso basta para mapear, desvelar ocultos y localizar clientes — todo sin enviar tráfico significativo.*

**MITRE ATT&CK:** T1046 Network Service Scanning (contexto wireless) · T1557 Adversary-in-the-Middle (precursor rogue AP) · T1027 Obfuscated Files or Information (ocultación de SSID).

**Fuente:** [TryHackMe - Wi-Fi Fundamentals and Reconnaissance](https://tryhackme.com/room/wififundamentalsandrecon)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
