# Scripts de Side Quest 10 — Índice por fase y orden de uso

**Fuente y referencia:** este índice, los scripts y el tutorial asociado se basan en la guía de [RenatoCDM — Side Quest 10: The Scaling of Mt. Ransommit (pt-BR)](https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4). Cada script incluye esta referencia en su cabecera.

Cada archivo se nombra como `faseNN_OO_<nombre>.<ext>`:

- `NN` es la sección del tutorial a la que pertenece el script (`03` a `13`).
- `OO` es el orden de uso dentro de esa fase.
- `fase14` corresponde a **Limpieza del laboratorio**.
- Si un script se reutiliza en fases posteriores, conserva el prefijo de la fase donde se usa por primera vez.
- Al subir o ejecutar los scripts en los hosts del laboratorio se mantienen los nombres remotos originales que indican los comandos del tutorial; el prefijo `faseNN_OO_` es solo para ordenar el material del repositorio.

## Fase 03 — Usar la clave estática del ViewState

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase03_01_sq10_viewstate_exec.py` | Ejecuta comandos en `stream-web` mediante ViewState firmado. Se usa en las fases 3, 4 y 5; el lanzador del relay de la fase 5 lo importa. |

## Fase 05 — Cruzar la frontera hasta `creek-gw`

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase05_01_sq10_reverse_server.py` | Servidor local en Kali que empareja la conexión inversa con el puerto SSH local. Se inicia antes de lanzar el cliente. |
| 02 | `fase05_02_sq10_reverse_client.ps1` | Cliente PowerShell que se ejecuta en `stream-web` y reenvía el flujo SSH de `creek-gw` hacia Kali. Es el payload que envía el lanzador. |
| 03 | `fase05_03_sq10_reverse_launch.py` | Entrega el cliente por ViewState y lo inicia en `stream-web`. Importa `fase03_01_sq10_viewstate_exec.py` y lee `fase05_02_sq10_reverse_client.ps1`. |

## Fase 07 — Asumir el servidor de archivos vía RBCD

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase07_01_sq10_addcomputer_samr.py` | Wrapper SAMR que evita EPM/135 al crear la cuenta de computadora temporal mediante `addcomputer.py`. |

## Fase 10 — Cruzar la confianza entre hijo y padre

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase10_01_sq10_forge_ticket.py` | Forja el TGT de Administrator del dominio hijo con el SID adicional de `Enterprise Admins` del padre. |
| 02 | `fase10_02_sq10_dns_wrapper.py` | Wrapper que fija el mapa DNS para Impacket a través de SOCKS. Se reutiliza en la fase 11. |

## Fase 11 — Llegar al bosque SUMMIT

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase11_01_sq10_pipe_bridge_upload.py` | Sube por SMB el servidor PowerShell del puente a `DC-CYPHER`. |
| 02 | `fase11_02_sq10_pipe_bridge_parent.ps1` | Servidor del puente de canal con nombre que se ejecuta en `DC-CYPHER`. Se sube con el script 01 y se inicia antes del cliente. |
| 03 | `fase11_03_sq10_pipe_bridge_kali.py` | Cliente Kerberos del canal `IPC$` que expone SOCKS 1083 en Kali. |

## Fase 12 — Obtener la identidad del controlador SUMMIT por la CA

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase12_01_sq10_certighost_run_windows.py` | Wrapper parametrizado de Certighost; se copia al bundle como `runtime/run_windows.py`. |
| 02 | `fase12_02_sq10_parent_transfer.py` | Descarga por SMB el `.pfx`, el `.ccache` y los logs del PoC desde el controlador padre. |
| 03 | `fase12_03_sq10_summit_dcsync_admin.py` | DCSync puntual de `RANSOMMIT\Administrator` usando el ccache de `SUMMIT-DC$`; guarda el hash en archivo privado. |
| 04 | `fase12_04_sq10_summit_transfer.py` | Descarga y sube archivos por SMB con el NT hash de Administrator de SUMMIT. Se reutiliza en la fase 13. |

## Fase 13 — Consultar la KMS y alcanzar la cartera

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase13_01_sq10_pipe_bridge_summit.ps1` | Servidor del segundo puente en `SUMMIT-DC`. Se sube a `Windows/Temp/SQ10-Summit-Bridge.ps1` y se inicia antes del cliente. |
| 02 | `fase13_02_sq10_pipe_bridge_summit_kali.py` | Cliente del segundo puente por SOCKS 1083 que expone SOCKS 1084 para los servicios de SUMMIT. |
| 03 | `fase13_03_sq10_kms_mirror.py` | Consulta el endpoint de espejo de la KMS y guarda el primer fragmento Shamir en archivo privado. |
| 04 | `fase13_04_sq10_signer_pager.sh` | Paginador de `journalctl` que extrae el segundo fragmento de la memoria de `signd` y lo deja en archivo `0600`. Se copia al signer como `~/sq10_signer_pager.sh`. |
| 05 | `fase13_05_sq10_escrow_sql.py` | Helper SQL del tercer fragmento (`stage`, `refresh`, `status`, `data-dir`, `restore`, `decrypt`). En limpieza ejecuta `cleanup-db` y `verify-clean`. |
| 06 | `fase13_06_SQ10-Escrow-OneTime.ps1` | Script de inventario del perfil de `blizzard.bear` que ejecuta la GPO como SYSTEM. Se etapa en `C:\Windows\Temp\SQ10-Escrow-OneTime.ps1`. |
| 07 | `fase13_07_SQ10-Escrow-GPO-Deploy.ps1` | Crea la GPO desechable aplicada solo a `SUMMIT-SQL` y la tarea que ejecuta el script 06. Se ejecuta en `SUMMIT-DC`. |
| 08 | `fase13_08_sq10_shamir_gf256.py` | Módulo GF(256) que importa el reconstruyente; no se ejecuta directamente. |
| 09 | `fase13_09_sq10_reconstruct_wallet.py` | Reconstruye la clave de 16 bytes con los tres fragmentos Shamir (índices 1, 2 y 3). Importa el módulo 08. |
| 10 | `fase13_10_sq10_wallet_post_from_signer.py` | Envía la clave a `POST /unlock` de la cartera desde `summit-sign` y guarda la respuesta privada. |

## Fase 14 — Limpieza del laboratorio

| Orden | Script | Uso |
|-------|--------|-----|
| 01 | `fase14_01_SQ10-Escrow-GPO-Cleanup.ps1` | Sustituye la tarea por una de limpieza para que SYSTEM borre la copia del backup, el script y el estado. Se ejecuta en `SUMMIT-DC` después de `cleanup-db` y antes de `verify-clean`. |
| 02 | `fase14_02_SQ10-Escrow-GPO-Rollback.ps1` | Restaura el `gPLink` original y elimina la GPO desechable. Se ejecuta en `SUMMIT-DC` solo después de `SQ10_SQL_CLEAN_VERIFIED`. |

Los scripts de limpieza 01 y 02 se suben a `SUMMIT-DC` durante la fase 13 junto con el script 07 de esa fase, pero se ejecutan en la fase 14. Los nombres remotos `SQ10-Escrow-GPO-Deploy.ps1`, `SQ10-Escrow-GPO-Cleanup.ps1` y `SQ10-Escrow-GPO-Rollback.ps1` se conservan en `C:\Windows\Temp` durante la ejecución.
