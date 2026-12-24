# Silent Night

| **Dificultad** | Hard | **Tipo** | Sidequest (Forensics) | **Slug** | `sq5-silent-night-h2rt6drm` | | **Link** | [TryHackMe](https://tryhackme.com/room/sq5-silent-night-h2rt6drm) | | **Sección** | Advent of Cyber Tryhackme / Sidequest | | **Fuente** | texto oficial THM + guía PT-BR de RenatoCDM + write-up de yashbhure009 / exploitnotes (dev.to) + anotaciones propias | | **Componentes** | Volatility / Memoria de Windows / Dump de proceso / pcapng / TLS 1.2 / RSA 1024 bits / Fermat / DLL `VERSION.dll` / RC4 | | **Impacto** | Sidequest 5 del AoC 2026: extraer el depósito de sesión y el DepotToken de un dump de `DepotView.exe`, factorizar la clave RSA del servidor TLS, descifrar el Client Key Exchange, reconstruir la clave de sesión RC4 y formar la prueba final |

![Icono de la sala](<005 sidequest 5 - Silent Night.png>)

---

**Contexto:** La investigación combina una imagen de memoria de Windows con una captura de red. El programa `DepotView.exe` revela el dominio consultado por la víctima, pero la clave necesaria para abrir la respuesta del servidor queda en la DLL `VERSION.dll` cargada por el programa. El tráfico TLS usa una clave RSA de 1024 bits cuyos factores primos están próximos, por lo que son recuperables con el ataque de Fermat.

> **Nota sobre la flag completa:** las fuentes públicas presentan la flag como `THM{Th3_N1ght_H@s_G0n3_S1l3nt_Th1s_TiMe_Ar0unD}` (confirmada en write-ups de referencia). La sala pide una única respuesta: "What is the flag?".

---

## Solucionario

### Sidequest 5: Silent Night

**Explicación:** Se obtienen dos artefactos de la Lab Machine: un dump de memoria (`memory.mem`) y una captura de red (`capture.pcapng`). Con Volatility se identifica el PID de `DepotView.exe`, se lista sus DLL (aparece una `VERSION.dll` local en el directorio del programa, no la de `C:\Windows\System32`) y se extrae el espacio de direcciones del proceso. En el dump se encuentran los indicios `DEPOT_SESSION` (variable de entorno) y `DepotToken` (campo de versión consultado por `VERSION.dll`). La DLL reconstruida aplica XOR a 23 bytes de `.rdata` usando los bytes de `DEPOT_SESSION` como clave cuando el campo `DepotToken` no existe; el resultado es la primera parte de la prueba.

En la captura se filtra el SNI `silent-night.thm`, se extrae el certificado del servidor y se factoriza su módulo RSA de 1024 bits con Fermat (`n = p * q`, `p` y `q` próximos). Con `e = 65537` se deriva `d`, se reconstruye la clave privada y se descifra el pre-master secret del `Client Key Exchange`. Como el handshake anuncia la extensión TLS 23 (Extended Master Secret), el secreto maestro se deriva con PRF sobre el hash SHA-256 de los mensajes de handshake. Se genera una línea `CLIENT_RANDOM` para `SSLKEYLOGFILE` y se hace que Tshark descifre el flujo HTTP. La petición descifrada es `GET /manifest/latest`, cuya respuesta JSON contiene `cipher`, `key`, `encoding` y `sealed` (RC4, clave "depot token", datos en hex). El `DepotToken` obtenido del dump es la clave RC4: se decodifica `sealed` de hex, se aplica RC4 y se concatena el resultado con la primera parte para formar la prueba final.

El script [scripts/sq5_recover.py](scripts/sq5_recover.py) automatiza la reconstrucción de la DLL, el descifrado TLS y la recuperación de la prueba a partir de los artefactos de la sala.

#### 1. Obtener los artefactos de la VM

Inicia la Lab Machine y copia el IP mostrado en la página. Conéctate por RDP con las credenciales de la sala, compartiendo una carpeta de trabajo:

```bash
mkdir -p ~/sq5-silent-night && cd ~/sq5-silent-night
export TARGET='IP_DE_LA_LAB_MACHINE'
xfreerdp /v:"$TARGET" /u:Administrator /cert:tofu \
  /drive:sq5,"$PWD"
```

Dentro de la VM, los archivos de evidencia están en `C:\Users\Administrator\Desktop\artifacts`. Copia la captura a la carpeta compartida:

```powershell
$evidence = 'C:\Users\Administrator\Desktop\artifacts'
Get-ChildItem -LiteralPath $evidence | Select-Object Name,Length
Copy-Item -LiteralPath "$evidence\capture.pcapng" `
    -Destination '\\tsclient\sq5\capture.pcapng'
```

El dump `memory.mem` tiene varios gigabytes. No es necesario transferirlo entero: usa Volatility (instalado en `C:\Users\Administrator\Desktop\tools\volatility3-2.28.2`) para extraer solo la memoria del proceso pertinente.

#### 2. Identificar el programa y la DLL cargada

En la VM, ejecuta:

```powershell
$vol = 'C:\Users\Administrator\Desktop\tools\volatility3-2.28.2\vol.py'
python $vol -f "$evidence\memory.mem" windows.pslist |
    Select-String 'DepotView.exe'
```

Anota el PID de `DepotView.exe` (en la imagen analizada fue `8844`; confirma el valor en tu resultado). Lista las DLL para confirmar la `VERSION.dll` local:

```powershell
$pidDepot = 8844  # sustituye por el PID encontrado
python $vol -f "$evidence\memory.mem" windows.dlllist --pid $pidDepot |
    Select-String 'VERSION.dll|DepotView.exe'
```

Extrae el espacio de direcciones de ese proceso. Volatility graba `pid.<PID>.dmp` en el directorio actual:

```powershell
Set-Location 'C:\Users\Administrator\Desktop\tools'
python $vol -f "$evidence\memory.mem" windows.memmap `
    --pid $pidDepot --dump
Copy-Item -LiteralPath "pid.$pidDepot.dmp" `
    -Destination "\\tsclient\sq5\pid.$pidDepot.dmp"
```

En Kali, confirma los indicios en el dump:

```bash
strings -a -el "pid.$pidDepot.dmp" | grep 'DEPOT_SESSION='
strings -a -el "pid.$pidDepot.dmp" | grep 'DepotToken'
```

El script `sq5_recover.py` localiza la imagen PE de `VERSION.dll` dentro del dump. Si quieres seguirlo manualmente, busca la firma `MZ` anterior a la cadena UTF-16LE `\StringFileInfo\040904b0\DepotToken`, confirma la firma `PE\0\0` en el desplazamiento del encabezado y abre la DLL reconstruida en un desmontador. La función `VerQueryValueW` de esa DLL busca `DepotToken`. Cuando el campo no existe, lee `DEPOT_SESSION` y aplica XOR a 23 bytes de `.rdata`, repetiendo los bytes de la sesión como clave. El resultado es la primera parte de la prueba.

#### 3. Localizar y descifrar la conexión TLS

En Kali, filtra los nombres SNI de la captura:

```bash
tshark -r capture.pcapng -Y tls.handshake.extensions_server_name \
  -T fields -e ip.dst -e tls.handshake.extensions_server_name |
  grep 'silent-night.thm'
```

El dominio también aparece en una cadena del ejecutable. La conexión usa TLS 1.2 con `TLS_RSA_WITH_AES_128_GCM_SHA256`. Extrae el certificado del servidor para examinar su clave pública:

```bash
tshark -r capture.pcapng \
  -Y 'tls.handshake.type==11 && ip.addr==192.168.1.141' \
  -T fields -e tls.handshake.certificate | \
  xxd -r -p | openssl x509 -inform DER -noout -text
```

El certificado presenta un módulo RSA de 1024 bits cuyos factores primos están próximos. Para un módulo `n = p * q`, calcula `a = ceil(sqrt(n))` y `b = sqrt(a^2 - n)`. Cuando `b` es entero, `p = a - b` y `q = a + b`. En este caso, el primer intento ya produce factores válidos. Con `e = 65537`, deriva `d = e^-1 mod ((p-1)(q-1))` y reconstruye la clave privada. Esto permite descifrar el pre-secreto del mensaje `Client Key Exchange`.

El ClientHello y el ServerHello anuncian la extensión TLS `23` (Extended Master Secret). Por tanto, el secreto maestro es `PRF(pre_master, "extended master secret", SHA256(handshake_messages), 48)`, donde `handshake_messages` concatena los mensajes de handshake hasta `Client Key Exchange`, sin cabeceras de registros TLS. Genera una línea `CLIENT_RANDOM` para `SSLKEYLOGFILE` y pide a Tshark que descifre el flujo HTTP. El script ejecuta exactamente estas operaciones:

```bash
python3 -m pip install cryptography
python3 sq5_recover.py "pid.$pidDepot.dmp" capture.pcapng
```

Copia el script para el directorio de trabajo antes de ejecutarlo. Busca el certificado por el nombre `silent-night.thm`, factoriza el módulo, reconstruye el secreto TLS y lee la respuesta HTTP. Los archivos de clave son temporales y no necesitan copiarse al repositorio.

#### 4. Abrir el manifiesto y formar la prueba

Después del descifrado TLS, la petición es `GET /manifest/latest`. La respuesta es JSON con los campos `cipher`, `key`, `encoding` y `sealed`. Indican RC4, la clave llamada `depot token`, y datos codificados en hexadecimal. El `DepotToken` obtenido en el paso 2 es la clave RC4: decodifica `sealed` de hex a bytes, aplica RC4 y concatena el texto resultante a la primera parte. El script imprime la prueba reconstruida para insertar en la única pregunta de la sala.

> **Respuesta (What is the flag?):** `THM{Th3_N1ght_H@s_G0n3_S1l3nt_Th1s_TiMe_Ar0unD}` (confirmada en write-ups de referencia; verifica contra tu instancia activa)

---

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | What is the flag? | `THM{Th3_N1ght_H@s_G0n3_S1l3nt_Th1s_TiMe_Ar0unD}` |

---

**Metodología:**

1. Obtener `memory.mem` y `capture.pcapng` de la Lab Machine (RDP, carpeta compartida)
2. Con Volatility (`windows.pslist`), identificar el PID de `DepotView.exe`
3. Listar DLL del proceso (`windows.dlllist`) y confirmar `VERSION.dll` local
4. Extraer el espacio de direcciones del proceso (`windows.memmap --dump`) → `pid.<PID>.dmp`
5. Buscar indicios `DEPOT_SESSION=` y `DepotToken` en el dump con `strings -a -el`
6. Reconstruir `VERSION.dll` del dump y confirmar `VerQueryValueW` + XOR sobre `.rdata`
7. Filtrar SNI `silent-night.thm` en el pcapng con Tshark
8. Extraer el certificado del servidor y factorizar el módulo RSA 1024 bits con Fermat
9. Derivar `d`, reconstruir la clave privada y descifrar el pre-master secret
10. Derivar el Extended Master Secret y generar `CLIENT_RANDOM` para `SSLKEYLOGFILE`
11. Descifrar el flujo HTTP con Tshark → `GET /manifest/latest` → JSON con `sealed`
12. Usar `DepotToken` como clave RC4, decodificar `sealed` de hex y concatenar con la primera parte

Scripts de apoyo: [scripts/sq5_recover.py](scripts/sq5_recover.py) reconstruye la DLL del dump, descifra el flujo TLS de la captura y recupera la prueba a partir de los artefactos de la sala.

**Learning chain:** memoria Windows → Volatility → `DepotView.exe` PID → `VERSION.dll` local → `DEPOT_SESSION` + `DepotToken` → XOR sobre `.rdata` (parte 1) → pcapng → SNI `silent-night.thm` → certificado RSA 1024 → Fermat → clave privada → descifrar Client Key Exchange → Extended Master Secret → `SSLKEYLOGFILE` → HTTP `GET /manifest/latest` → JSON `sealed` → RC4 con `DepotToken` → flag completa

**Lección:** *Una DLL maliciosa colocada en el directorio de la aplicación (side-loading de `VERSION.dll`) puede robar material criptográfico del proceso. Un módulo RSA de 1024 bits con primos próximos es factorizable con Fermat en poco tiempo. La falta de Perfect Forward Secrecy (cifrado suites `TLS_RSA`) permite descifrar el tráfico pasado si se compromete la clave privada. Los secretos en memoria (`DEPOT_SESSION`, `DepotToken`) y las claves RC4 derivadas de ellos deben tratarse como material sensible. Validar certificados, usar suites con PFS (ECDHE), rotar claves y evitar side-loading de DLL mitigan esta cadena.*

**MITRE ATT&CK:**

- T1003 - OS Credential Dumping
- T1059.004 - Command and Scripting Interpreter: Unix Shell
- T1552.001 - Unsecured Credentials: Credentials In Files
- T1041 - Exfiltration Over C2 Channel
- T1021 - Remote Services
- T1555 - Credentials from Password Stores

**Fuente:** [TryHackMe - Silent Night](https://tryhackme.com/room/sq5-silent-night-h2rt6drm) · [Guía PT-BR de RenatoCDM](https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/main/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-05-silent-night.md)

---

## ?? Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.
