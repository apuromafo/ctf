---
title: "TryHackMe Advent of Cyber 2026 - Día 23: IAM Home Alone"
description: "Writeup completo del Día 23: enumeración IAM, sts:AssumeRole, cambio de rol, S3 y Lambda para escalar privilegios en AWS y desbloquear la Power Plant."
permalink: /dia-23-iam-home-alone/
tags:
  - TryHackMe
  - Advent of Cyber 2026
  - IAM Home Alone
  - AWS
  - Cloud Security
  - AWS IAM
  - IAM Enumeration
  - STS
  - AssumeRole
  - S3
  - AWS Lambda
  - Privilege Escalation
  - Least Privilege
  - SOC
  - Blue Team
---

#TryHackMe #AdventOfCyber2026 #CiberSeguridad #AWS #SeguridadCloud #IAM #AWSIAM #EscaladaDePrivilegios #S3 #Lambda #SOC #BlueTeam #HackingEtico #Aprendizaje

# 🎄 TryHackMe Advent of Cyber 2026 — Día 23: IAM Home Alone

<p align="center">
  <img src="https://img.shields.io/badge/TryHackMe-Advent%20of%20Cyber%202026-red?style=for-the-badge&logo=tryhackme" alt="TryHackMe Advent of Cyber 2026" />
  <img src="https://img.shields.io/badge/Día-23-blue?style=for-the-badge" alt="Día 23" />
  <img src="https://img.shields.io/badge/Estado-Completada-brightgreen?style=for-the-badge" alt="Completada" />
</p>

<p align="center">
  <img src="./023 dia 23 - IAM Home Alone.png" alt="TryHackMe Advent of Cyber 2026 Día 23 IAM Home Alone" width="100%" />
</p>

**Plataforma:** TryHackMe  
**Evento:** Advent of Cyber 2026  
**Día:** 23 — 23 de diciembre de 2026  
**Sala:** IAM Home Alone  
**Categoría:** Cloud Security · AWS IAM · Role Assumption · S3 · Lambda  
**Entorno:** AWS Console — US East (N. Virginia), `us-east-1`  
**Enfoque principal:** Enumeración de IAM, asunción de roles, descubrimiento de objetos S3 y ejecución de una función Lambda para desbloquear la Power Plant.  
**Estado de la sala:** ✅ Completada — 100%

<p align="center">
  <a href="https://tryhackme.com/room/awssecurity-aoc2026-qajqc5u42z">Abrir sala en TryHackMe</a>
</p>

---

| **Dificultad** | Easy | **Tipo** | CTF (Free Room) | **Slug** | `awssecurity-aoc2026-qajqc5u42z` | **Sección** | Advent of Cyber Tryhackme | **Fuente** | Texto oficial THM + anotaciones propias | **Componentes** | AWS IAM / STS AssumeRole / Switch Role / S3 / Lambda | **Impacto** | Día 23 del AoC 2026: enumerar IAM, abusar de `sts:AssumeRole` para pivotar entre roles, leer un bucket S3 y ejecutar una función Lambda para desbloquear la Power Plant |
| **Room ID** | `6a61e406164610a76b5385b3` | **Estado** | Resuelta (tasks proporcionados por el usuario) |

---

## 📌 1. Introducción

El Día 23, **IAM Home Alone**, lleva la investigación del Advent of Cyber a Amazon Web Services (AWS).

McSkidy y Echo descubren que Techo ha tomado el control de la Power Plant. Los controles de la planta están alojados en una cuenta de la nube y las cuentas de usuario normales han sido bloqueadas. No obstante, una cuenta IAM temporal pasada por alto ofrece una posible vía de avance.

El objetivo es investigar los permisos disponibles de AWS, identificar un rol IAM autorizado, acceder a un vault de S3, descubrir otro rol y, finalmente, ejecutar una función Lambda para desbloquear la Power Plant.

Este reto se centra en cómo las identidades de AWS, las políticas, los roles, las relaciones de confianza y los límites de permisos trabajan en conjunto.

**Lección principal:** El acceso en la nube no se determina solo por los permisos de un usuario IAM. Las relaciones de confianza de los roles y los límites de permisos también determinan lo que una identidad puede hacer.

## 🎯 2. Objetivos de aprendizaje

Al completar esta sala, practiqué cómo:

- Enumerar usuarios IAM en una cuenta de AWS.
- Inspeccionar políticas adjuntas.
- Identificar permisos `sts:AssumeRole`.
- Entender la diferencia entre usuarios IAM y roles IAM.
- Investigar permisos y relaciones de confianza de roles IAM.
- Usar la funcionalidad Switch Role de la consola de AWS.
- Acceder a buckets S3 y recuperar objetos.
- Descubrir roles adicionales mediante la enumeración de recursos en la nube.
- Usar la función Test de AWS Lambda para ejecutar una función.
- Entender la importancia del principio de mínimo privilegio (least privilege) en entornos cloud.

## ☁️ 3. Task 1 — Introducción y configuración del entorno

### 3.1 Generar el entorno AWS

La sala proporciona un entorno de nube AWS a través de TryHackMe.

Pasos:

1. Abrir la sala **IAM Home Alone**.
2. Hacer clic en **Cloud Details**.
3. Seleccionar **Generate Environment**.
4. Esperar hasta que el estado del entorno sea `Ready`.
5. Abrir la pestaña **Credentials**.
6. Recuperar la URL de inicio de sesión de la AWS Console y las credenciales proporcionadas.

### 3.2 Iniciar sesión en la AWS Console

1. Abrir la URL de inicio de sesión de la AWS Console.
2. Ingresar el nombre de usuario y la contraseña proporcionados.
3. Iniciar sesión en la AWS Management Console.
4. Seleccionar la región correcta.

<badge>Región requerida</badge>

```text
US East (N. Virginia)
us-east-1
```

La sala requiere esta región porque sus recursos están desplegados allí.

**Task 1:** ✅ Entorno generado y AWS Console accedida correctamente.

## 🔎 4. Task 2 — Enumeración

El primer objetivo es investigar la cuenta de AWS y entender qué identidades y permisos están disponibles.

### 4.1 Abrir IAM

1. Buscar `IAM` en la barra de búsqueda de la AWS Console.
2. Abrir **Identity and Access Management (IAM)**.
3. Seleccionar **IAM users** en el menú lateral izquierdo.

La página de usuarios de IAM muestra las identidades disponibles en la cuenta.

### 4.2 Enumerar usuarios IAM

La consola de AWS mostró un total de **6 usuarios IAM**.

Los usuarios observados fueron:

| Usuario | Descripción |
|---|---|
| `000000000000` | Identidad adicional de laboratorio |
| `111111111111` | Identidad adicional de laboratorio |
| Temporary account user | Identidad de inicio |
| `echo` | Echo |
| `mcskidy` | McSkidy |
| `techo` | Techo |

El usuario de inicio tenía una política administrada por el cliente directamente adjunta.

### 4.3 Task 2 — Respuesta

**Pregunta:** ¿Cuántos usuarios IAM hay en total en esta cuenta?

```text
6
```

### 4.4 Inspeccionar el usuario temporal

1. Hacer clic en el usuario temporal de IAM.
2. Abrir la pestaña **Permissions**.
3. Localizar la política de cliente adjunta.
4. Abrir la política llamada:

```text
TempUserPolicy
```

El usuario también tenía un límite de permisos:

```text
Room9923-LearnerBoundary
```

Un límite de permisos define los permisos máximos que una identidad puede recibir.

### 4.5 Inspeccionar TempUserPolicy

Abrir:

```text
IAM → Policies → TempUserPolicy → JSON
```

La política contenía varios permisos importantes.

| Categoría de permiso | Acciones |
|---|---|
| Enumeración de IAM | `iam:ListUsers`, `iam:GetUser` |
| Información de usuario | `iam:ListGroupsForUser`, `iam:ListMFADevices`, `iam:GetLoginProfile` |
| Inspección de claves de acceso | `iam:ListAccessKeys`, `iam:GetAccessKeyLastUsed` |
| Inspección de políticas | `iam:GetPolicy`, `iam:GetPolicyVersion`, `iam:ListPolicies` |
| Enumeración de roles | `iam:ListRoles` |
| Inspección de roles | `iam:GetRole`, `iam:ListRolePolicies`, `iam:GetRolePolicy` |
| Asunción de roles | `sts:AssumeRole` |
| Identidad del llamador | `sts:GetCallerIdentity` |
| CloudShell | `cloudshell:*` |

El permiso más importante fue:

```json
{
  "Action": "sts:AssumeRole",
  "Effect": "Allow",
  "Resource": "arn:aws:iam::<ACCOUNT_ID>:role/PowerPlantAuditRole"
}
```

La política también contenía un segundo permiso de asunción de roles para `PowerPlantOpsRole`.

Esto reveló que la identidad temporal podía moverse a roles específicos autorizados.

### 4.6 Enumeración opcional con AWS CloudShell

Estos comandos permiten enumerar la cuenta desde CloudShell usando la identidad temporal:

```bash
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
aws iam list-users
aws iam get-policy-version --policy-arn arn:aws:iam::$ACCOUNT_ID:policy/TempUserPolicy --version-id v1
aws iam list-roles --query "Roles[?starts_with(RoleName,'PowerPlant')].RoleName" --output table
aws iam get-role --role-name PowerPlantAuditRole
```

También se puede contar los usuarios directamente:

```bash
aws iam list-users \
  --query "length(Users)" \
  --output text
```

Para inspeccionar políticas adjuntas:

```bash
aws iam list-attached-user-policies \
  --user-name <TEMP_USER>
```

Para verificar la identidad actual:

```bash
aws sts get-caller-identity
```

Estos comandos requieren los permisos correspondientes y deben ejecutarse usando la identidad de laboratorio apropiada.

**Task 2:** ✅ Completada.

## 🧩 5. Task 3 — Encontrando una forma

El siguiente objetivo es entender los roles IAM y descubrir el primer rol que el usuario temporal puede asumir.

### 5.1 ¿Qué es un rol IAM?

Un rol de IAM es una identidad de AWS que tiene un conjunto de permisos, pero no tiene su propia contraseña a largo plazo ni claves de acceso de la misma manera que un usuario IAM normal.

Una identidad de confianza puede asumir el rol y recibir credenciales temporales.

Los permisos del rol determinan entonces qué acciones puede realizar la nueva sesión.

### 5.2 Identificar el primer rol

Desde `TempUserPolicy`, inspeccionar la primera declaración que contiene:

```json
"Action": "sts:AssumeRole"
```

El ARN del recurso era:

```text
arn:aws:iam::<ACCOUNT_ID>:role/PowerPlantAuditRole
```

El primer nombre de rol fue:

```text
PowerPlantAuditRole
```

### 5.3 Inspeccionar el rol

Navegar a:

```text
IAM → Roles
```

Buscar:

```text
PowerPlantAuditRole
```

Abrir el rol y revisar:

**Pestaña Permissions**

Inspeccionar las políticas adjuntas al rol para entender qué recursos y servicios puede acceder.

**Pestaña Trust relationships**

Inspeccionar las entidades de confianza.

La política de confianza de un rol determina qué usuarios, roles o servicios de AWS pueden asumirlo.

Dos comprobaciones importantes deben tener éxito:

1. El llamador debe tener permiso para realizar `sts:AssumeRole` en el rol de destino.
2. La relación de confianza del rol de destino debe permitir al llamador.

La transición de roles no está autorizada simplemente porque el llamador tenga una declaración de `AssumeRole`.

### 5.4 Task 3 — Respuesta

**Pregunta:** ¿Cuál es el nombre del primer rol que encontraste?

```text
PowerPlantAuditRole
```

**Task 3:** ✅ Completada.

## 🔐 6. Task 4 — Escalada

Ahora que se ha identificado el primer rol, el siguiente paso es asumirlo e investigar los recursos de S3 disponibles.

### 6.1 Cambiar de rol en la AWS Console

La consola de AWS proporciona una función llamada **Switch Role**.

Realiza el equivalente en consola de la operación de STS `AssumeRole`.

Pasos:

1. Hacer clic en el menú de cuenta/rol en la esquina superior derecha.
2. Seleccionar **Switch Role**.
3. Ingresar el ID de cuenta de AWS desde Cloud Details.
4. Ingresar el nombre de rol:

```text
PowerPlantAuditRole
```

5. Opcionalmente configurar un nombre para mostrar y un color.
6. Hacer clic en **Switch Role**.

Después de cambiar correctamente, el encabezado de AWS mostró:

```text
PowerPlantAuditRole @ <ACCOUNT_ID>
```

### 6.2 Verificar el rol activo

CloudShell puede verificar la identidad activa:

```bash
aws sts get-caller-identity
```

El ARN devuelto debería contener:

```text
assumed-role/PowerPlantAuditRole/
```

Esto es importante porque los permisos cambian cuando cambia el rol activo.

### 6.3 Enumerar buckets S3

Ahora investigar Amazon S3.

1. Buscar `S3` en la consola de AWS.
2. Abrir el servicio Amazon S3.
3. Seleccionar **General purpose buckets**.
4. Identificar el bucket disponible.

El bucket encontrado en el laboratorio fue:

```text
wareville-powerplant-vault-<ACCOUNT_ID>
```

### 6.4 Inspeccionar objetos de S3

Abrir el bucket.

Dos objetos importantes fueron descubiertos:

| Archivo | Propósito |
|---|---|
| `password.txt` | Contiene el código de acceso de la Power Plant |
| `ops-access.txt` | Contiene la información del rol de operaciones |

### 6.5 Recuperar los archivos

Abrir `password.txt` y seleccionar **Download**.

Luego repetir el mismo proceso para `ops-access.txt`.

Alternativa mediante CLI (asumiendo el rol y exportando credenciales temporales):

```bash
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
CREDS=$(aws sts assume-role --role-arn arn:aws:iam::$ACCOUNT_ID:role/PowerPlantAuditRole --role-session-name escalation --query 'Credentials.[AccessKeyId,SecretAccessKey,SessionToken]' --output text)
export AWS_ACCESS_KEY_ID=$(echo $CREDS | awk '{print $1}')
export AWS_SECRET_ACCESS_KEY=$(echo $CREDS | awk '{print $2}')
export AWS_SESSION_TOKEN=$(echo $CREDS | awk '{print $3}')
aws s3 ls s3://wareville-powerplant-vault-$ACCOUNT_ID/
aws s3 cp s3://wareville-powerplant-vault-$ACCOUNT_ID/password.txt -
aws s3 cp s3://wareville-powerplant-vault-$ACCOUNT_ID/ops-access.txt -
```

Los siguientes comandos de AWS CLI proporcionan una forma alternativa de leer los objetos, cuando el rol tiene los permisos necesarios:

```bash
aws s3 ls s3://wareville-powerplant-vault-<ACCOUNT_ID>/ \
  --region us-east-1
```

Leer el archivo de contraseña:

```bash
aws s3 cp \
  s3://wareville-powerplant-vault-<ACCOUNT_ID>/password.txt \
  - \
  --region us-east-1
```

Leer el archivo del rol de operaciones:

```bash
aws s3 cp \
  s3://wareville-powerplant-vault-<ACCOUNT_ID>/ops-access.txt \
  - \
  --region us-east-1
```

### 6.6 Leer password.txt

El código de acceso recuperado fue:

```text
TechoWasHere99
```

### 6.7 Leer ops-access.txt

El contenido identificó el segundo rol:

```text
Ops role for PowerPlant systems: PowerPlantOpsRole
Assume it if you actually need to touch the controls.
```

Esto reveló el siguiente rol requerido para operar la Power Plant.

### 6.8 Task 4 — Respuestas

**Pregunta 1:** ¿Cuál es el código de acceso encontrado dentro del vault?

```text
TechoWasHere99
```

**Pregunta 2:** ¿Cuál es el nombre del segundo rol, el que se encontró en el archivo del vault?

```text
PowerPlantOpsRole
```

**Task 4:** ✅ Completada.

## ⚙️ 7. Task 5 — Desbloqueo

El rol de auditoría proporcionó acceso al vault de S3. Sin embargo, se requería el rol de operaciones para interactuar con los controles de la Power Plant.

### 7.1 Asumir PowerPlantOpsRole

Abrir el menú de cuenta de AWS nuevamente.

Seleccionar **Switch Role**.

Ingresar:

| Campo | Valor |
|---|---|
| Account ID | ID de cuenta desde Cloud Details |
| Role name | `PowerPlantOpsRole` |
| Display name | `PowerPlantOps` |

Hacer clic en **Switch Role**.

El encabezado de la consola de AWS confirmó:

```text
PowerPlantOpsRole @ <ACCOUNT_ID>
```

### 7.2 Verificar la identidad de Ops

Ejecutar este comando en CloudShell:

```bash
aws sts get-caller-identity
```

El ARN debería contener:

```text
assumed-role/PowerPlantOpsRole/
```

Esto verifica que el rol de operaciones está activo.

### 7.3 Abrir AWS Lambda

Con el rol correcto activo:

1. Buscar `Lambda` en la consola de AWS.
2. Abrir AWS Lambda.
3. Confirmar que la región es `us-east-1`.
4. Seleccionar **Event Functions**.
5. Buscar la función:

```text
PowerPlantUnlock
```

6. Abrir la función.

Los detalles de la función observados en el laboratorio fueron:

| Propiedad | Valor |
|---|---|
| Nombre de la función | `PowerPlantUnlock` |
| Tipo de paquete | Zip |
| Runtime | Python 3.14 |
| Handler | `index.handler` |
| Arquitectura | x86_64 |
| Región | `us-east-1` |

### 7.4 Crear un evento de prueba de Lambda

1. Abrir la pestaña **Test** de la función.
2. Seleccionar **Create new event**.
3. Ingresar el nombre del evento:

```text
unlock-test
```

4. Limpiar el JSON de ejemplo.
5. Ingresar un objeto JSON vacío.

```json
{}
```

6. Hacer clic en **Save**.
7. Hacer clic en **Test** para invocar la función.

### 7.5 Primera ejecución de Lambda — Acceso denegado

La primera invocación de Lambda retornó:

```json
{
  "status": "ACCESS DENIED",
  "message": "Invalid or missing access code. PowerPlant systems remain locked.",
  "components": [
    "[ ] Reactor Core - LOCKED",
    "[ ] Cooling System - LOCKED",
    "[ ] Turbine Control - LOCKED",
    "[ ] Main Gate - LOCKED",
    "[ ] Security Doors - LOCKED"
  ]
}
```

El estado de ejecución de Lambda fue:

```text
Status: Succeeded
```

Sin embargo, la función retornó una respuesta `ACCESS DENIED` a nivel de aplicación.

Esta distinción es importante.

La función Lambda se ejecutó correctamente, pero el evento suministrado no contenía el código de acceso requerido.

### 7.6 Proporcionar el código de acceso recuperado

El siguiente paso fue modificar el evento de prueba guardado.

Reemplazar el objeto JSON vacío con:

```json
{
  "password": "TechoWasHere99"
}
```

Importante:

- El nombre del campo debe ser `password`.
- El código de acceso distingue mayúsculas de minúsculas.
- El valor debe coincidir exactamente.

Guardar el evento y hacer clic en **Test** nuevamente.

Invocación equivalente mediante AWS CLI:

```bash
aws lambda invoke --function-name PowerPlantUnlock --payload '{}' --cli-binary-format raw-in-base64-out response.json && python3 -m json.tool response.json
aws lambda invoke --function-name PowerPlantUnlock --payload '{"password":"TechoWasHere99"}' --cli-binary-format raw-in-base64-out response.json && python3 -m json.tool response.json
```

### 7.7 Segunda ejecución de Lambda — Acceso concedido

La segunda invocación tuvo éxito.

La respuesta de Lambda fue:

```json
{
  "status": "ACCESS GRANTED",
  "components": [
    "[X] Reactor Core - UNLOCKED",
    "[X] Cooling System - UNLOCKED",
    "[X] Turbine Control - UNLOCKED",
    "[X] Main Gate - UNLOCKED",
    "[X] Security Doors - UNLOCKED"
  ],
  "flag": "THM{th3_f1n4l_sh0wd0wn}"
}
```

Todos los cinco componentes de la Power Plant fueron desbloqueados correctamente.

### 7.8 Flag final

```text
THM{th3_f1n4l_sh0wd0wn}
```

**Task 5:** ✅ Completada.

## 🧯 8. Solución de problemas y observaciones

Varios mensajes de Acceso denegado aparecieron durante el ejercicio.

Estos fueron recordatorios útiles de que los permisos cambian cuando cambia la identidad activa.

| Observación | Explicación |
|---|---|
| `iam:GetPolicy` denegado bajo `PowerPlantAuditRole` | El rol de auditoría no tenía permiso para inspeccionar la política del usuario temporal original. |
| `lambda:GetAccountSettings` denegado bajo el rol de auditoría | El rol de auditoría no estaba destinado para la operación de Lambda. |
| La consola de AWS mostró el usuario de IAM original | La consola había vuelto al usuario de inicio en lugar del rol de Ops. |
| `lambda:GetRuntimeManagementConfig` denegado bajo el rol de Ops | Esta lectura de configuración opcional no era necesaria para invocar la función del reto. |
| Lambda mostró `ACCESS DENIED` | El evento de prueba inicial contenía `{}` y por lo tanto carecía del campo `password` requerido. |

### Lección importante de solución de problemas

Cuando una acción de AWS falla:

1. Identificar el usuario o rol de IAM actualmente activo.
2. Verificar la acción denegada exacta.
3. Verificar el recurso involucrado.
4. Revisar los permisos basados en la identidad.
5. Considerar los límites de permisos aplicables.
6. Verificar si la tarea requiere un rol autorizado diferente.

No asumir que cada mensaje de Acceso denegado significa que el entorno está roto.

A veces la solución correcta es usar el rol apropiado en lugar de intentar expandir los permisos de la identidad actual.

## 🛡️ 9. Análisis de seguridad y lecciones defensivas

La historia de la sala destaca un problema común de seguridad en la nube: permisos excesivos e identidades mal controladas.

### 9.1 Mínimo privilegio (Least privilege)

Cada identidad de IAM debería recibir solo los permisos necesarios para sus responsabilidades previstas.

Prácticas recomendadas:

- Evitar permisos con comodín innecesarios.
- Separar identidades de auditoría y operativas.
- Revisar políticas de IAM administradas por el cliente.
- Eliminar permisos no utilizados e identidades obsoletas.
- Usar límites de permisos cuando sea apropiado.
- Revisar regularmente las claves de acceso y las credenciales de larga duración.

### 9.2 Seguridad de roles de IAM

La asunción de roles proporciona una forma controlada de delegar permisos.

Consideraciones defensivas:

- Restringir las entidades de confianza.
- Alcanzar `sts:AssumeRole` a roles específicos.
- Revisar las políticas de confianza regularmente.
- Monitorear asunciones de roles inesperadas.
- Evitar confianza entre cuentas innecesaria.
- Usar sesiones de rol de corta duración en lugar de distribuir credenciales de larga duración.

### 9.3 Seguridad de buckets S3

Los buckets S3 pueden contener datos sensibles de aplicaciones e información operativa.

Controles recomendados:

- Mantener los buckets privados por defecto.
- Restringir el acceso a identidades aprobadas.
- Usar cifrado para objetos sensibles.
- Evitar almacenar contraseñas reutilizables en texto plano en objetos.
- Habilitar el registro adecuado de acceso a datos.
- Monitorear descargas y lecturas inesperadas de objetos.
- Revisar políticas de buckets y configuraciones de acceso público.

### 9.4 Seguridad de funciones Lambda

Las funciones Lambda pueden ejecutar operaciones sensibles basadas en los datos del evento suministrado.

Controles recomendados:

- Restringir permisos `lambda:InvokeFunction`.
- Validar entradas de evento.
- Evitar almacenar secretos directamente en el código fuente.
- Usar AWS Secrets Manager o un servicio adecuado de gestión de secretos.
- Registrar la actividad de invocación.
- Separar el permiso para invocar una función del permiso para modificar su código o configuración.

### 9.5 Auditoría y monitoreo en la nube

Los defensores deberían monitorear:

- Creación de usuarios y roles de IAM.
- Adjuntar y modificar políticas.
- Cambios en límites de permisos.
- Actividad de `sts:AssumeRole`.
- Acceso a objetos S3.
- Invocaciones de Lambda.
- Cambios en configuración y código de Lambda.
- Eventos de Acceso denegado inusuales.
- Claves de acceso no utilizadas o inesperadas.

AWS CloudTrail puede proporcionar evidencia útil para investigar estas actividades.

## 🔍 10. Relevancia para SOC y equipo azul

Este reto tiene relevancia práctica para la seguridad de la nube y las investigaciones de SOC.

| Área de seguridad | Qué los defensores deberían monitorear |
|---|---|
| Enumeración de IAM | Listado o inspección inesperada de usuarios, roles y políticas |
| Escalada de privilegios | Actividad inusual de `sts:AssumeRole` |
| Relaciones de confianza | Cambios inesperados en entidades de confianza |
| Límites de permisos | Eliminación o modificación de límites |
| Seguridad de S3 | Lecturas y descargas inesperadas de objetos |
| Seguridad de Lambda | Invocaciones inusuales de funciones y cambios de configuración |
| Seguridad de credenciales | Claves de larga duración y credenciales expuestas |
| Respuesta a incidentes | Correlación de actividad de usuario, sesión de rol, recurso y API |

### Flujo de trabajo de investigación de SOC de ejemplo

1. Identificar el principal responsable de la actividad.
2. Examinar su identidad y permisos de IAM.
3. Determinar si se asumió otro rol.
4. Inspeccionar la relación de confianza del rol.
5. Correlocar la actividad posterior de S3 y Lambda con esa sesión de rol.
6. Identificar los recursos afectados.
7. Preservar la evidencia de CloudTrail y de la aplicación.
8. Recomendar cambios de mínimo privilegio y remediación de credenciales.

**Conclusión para el SOC:** La actividad en la nube debe atribuirse a la sesión de rol efectiva, no solo al usuario IAM original. Una transición de rol puede cambiar los permisos disponibles para cada solicitud de AWS posterior.

## 🧰 11. Herramientas y tecnologías practicadas

| Herramienta / Servicio | Propósito |
|---|---|
| TryHackMe | Entorno de laboratorio de seguridad cloud |
| AWS Management Console | Navegación de servicios AWS y cambio de rol |
| AWS IAM | Enumeración de usuarios, políticas y roles |
| AWS STS | Verificación de identidad y asunción de roles |
| Amazon S3 | Enumeración de buckets y recuperación de objetos |
| AWS Lambda | Pruebas y ejecución de funciones |
| AWS CloudShell | Acceso a AWS CLI desde la consola |
| AWS CLI | Enumeración de IAM y S3 |
| Conceptos de CloudTrail | Auditoría de actividad en la nube |

## 📚 12. Conclusiones clave

- Los usuarios IAM y los roles IAM representan diferentes tipos de identidades.
- Las políticas de IAM determinan qué acciones puede realizar una identidad.
- Las políticas de confianza de los roles determinan quién puede asumir un rol.
- Los límites de permisos limitan los permisos máximos disponibles para una identidad.
- `sts:AssumeRole` proporciona acceso temporal a los permisos de otra identidad.
- El rol actualmente activo determina qué acciones de AWS están disponibles.
- Los objetos de S3 pueden exponer información requerida para etapas posteriores de una ruta de ataque.
- La función Test de AWS Lambda permite invocar funciones con eventos JSON personalizados.
- Una invocación exitosa de Lambda no significa necesariamente que la lógica de negocio de la función concedió acceso.
- El mínimo privilegio, las relaciones de confianza restrictivas y el monitoreo de actividad ayudan a reducir el riesgo de compromiso en la nube.

## 🏁 13. Resumen de completado

| Ítem | Resultado |
|---|---|
| Sala de TryHackMe | IAM Home Alone |
| Día de Advent of Cyber | 23 |
| Completado de la sala | ✅ 100% |
| Usuarios de IAM enumerados | 6 |
| Primer rol | `PowerPlantAuditRole` |
| Vault de S3 | `wareville-powerplant-vault-<ACCOUNT_ID>` |
| Código de acceso recuperado | `TechoWasHere99` |
| Segundo rol | `PowerPlantOpsRole` |
| Función Lambda | `PowerPlantUnlock` |
| Componentes de la Power Plant | 5 / 5 desbloqueados |
| Flag final | `THM{th3_f1n4l_sh0wd0wn}` |

**Resultado final:** ✅ Día 23 — IAM Home Alone completada con éxito.

**Se completaron las seis tareas de la sala. La Power Plant fue desbloqueada con éxito.**

---

## ⚠️ 14. Descargo de responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.

**Veracidad de los datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.

**Referencia oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).

**Uso ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos. Nunca se debe intentar la asunción de roles, acceso a buckets o invocación de Lambda contra una cuenta de AWS sin autorización explícita.

---

<p align="center">
  <b>Sigue aprendiendo. Sigue investigando. Sigue asegurando. 🔐</b>
</p>
