# Public Key Infrastructure

| Dificultad | Tipo | Slug | Link | Sección | Fuente | Componentes | Impacto |
|-----------|------|------|------|--------|--------|-------------|---------|
| Medium | Walkthrough | publickeyinfrastructure | https://tryhackme.com/room/publickeyinfrastructure | 02 Level Medium | sornphut (Medium), sehgalrudra07 (Medium), RosanaFSS (Medium), tryhackme.com/room/publickeyinfrastructure | PKI, Certificados digitales, CA, OCSP/CRL, Cadena de confianza | Confianza e integridad de las comunicaciones cifradas |

---

**Contexto:** La sala **Public Key Infrastructure** es una sala teórica (Premium) sobre la infraestructura de clave pública: qué es un certificado digital, los componentes de una PKI (autoridad certificadora, certificados, cadenas de confianza), el ciclo de vida de los certificados y las mejores prácticas (revocación, OCSP/CRL, gestión de claves).

> **ES:** Sala teórica (Premium) sobre Public Key Infrastructure: qué es un certificado digital, los componentes de un PKI (autoridad certificadora, certificados, cadenas de confianza), el ciclo de vida de los certificados y las mejores prácticas (revocación, OCSP/CRL, gestión de claves).
> **EN:** A theoretical Premium room about Public Key Infrastructure: what a digital certificate is, the components of a PKI (Certificate Authority, certificates, trust chains), the certificate lifecycle, and best practices (revocation, OCSP/CRL, key management).

## Solucionario

### Task 1: Introducción a la PKI / Introduction to Public Key Infrastructure
**Explicación:**

Introducción al framework de PKI para la gestión segura y eficiente de certificados digitales, componentes críticos al desplegar servicios y proteger comunicaciones.

> **ES:** Introducción al framework de PKI para la gestión segura y eficiente de certificados digitales, componentes críticos al desplegar servicios y proteger comunicaciones.
> **EN:** Introduction to the PKI framework for the secure and efficient management of digital certificates, critical components when deploying services and securing communications.

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| Continue to the next task | No answer needed |

### Task 2: Certificados / Certificates
**Explicación:**

Un certificado digital liga una identidad a una clave pública; contiene la clave pública del titular, la información del emisor (CA), la validez y la firma digital, y la confianza se establece mediante la cadena root → intermediate → end-entity.

> **ES:** Un certificado digital actúa como una tarjeta de identidad digital que prueba la identidad de una persona, dispositivo o servicio. Contiene la clave pública del titular, la información del emisor (CA), la validez y la firma digital. La confianza se establece a través de una cadena de certificados: root → intermediate → end-entity.
> **EN:** A digital certificate acts as a digital ID card proving the identity of a person, device, or service. It contains the subject's public key, the issuer (CA) information, validity, and a digital signature. Trust is established through a certificate chain: root → intermediate → end-entity.

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| In asymmetric cryptography, which key is openly shared with others? | `public key` |
| What certificate component shows information about the certificate entity that issued a certificate? | `CN` |

### Task 3: Autoridades certificadoras y confianza / Certificate Authorities and trust
**Explicación:**

La CA es la entidad de confianza que emite y firma certificados: existe una raíz autofirmada y, normalmente, CA intermedias que emiten certificados de usuario/máquina. El certificado instalado en los eslabones intermedios de la cadena es el certificado intermedio.

> **ES:** La Autoridad Certificadora (CA) es la entidad de confianza que emite y firma certificados. Existe una CA raíz (root) autofirmada y, normalmente, CAs intermedias que emiten los certificados de usuario/máquina. Los clientes validan la cadena de confianza hasta la CA raíz que tienen en su almacén de confianza. El certificado que se instala en los dispositivos intermedios de la cadena se conoce como certificado intermedio.
> **EN:** A Certificate Authority (CA) is the trusted entity that issues and signs certificates. There is a self-signed root CA and, usually, intermediate CAs that issue end-user/machine certificates. Clients validate the trust chain up to the root CA stored in their trust store. The certificate installed on intermediate chain links is known as the intermediate certificate.

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| What do we call a trusted entity for third-party verification of certificates? | `certificate authority` |

### Task 4: Ciclo de vida y jerarquía de confianza / Lifecycle and Trust Hierarchy
**Explicación:**

El ciclo de vida abarca generación de claves y CSR, solicitud a la CA, emisión y publicación, uso, renovación y, finalmente, revocación o expiración; la revocación retira un certificado antes de su expiración.

> **ES:** El ciclo de vida de un certificado abarca: generación de claves y CSR (Certificate Signing Request), solicitud a la CA, emisión y publicación, uso, renovación y, finalmente, revocación o expiración. La revocación retira un certificado antes de su expiración (por ejemplo, por compromiso de la clave privada).
> **EN:** The certificate lifecycle covers: key generation and CSR (Certificate Signing Request), request to the CA, issuance and publication, use, renewal, and finally revocation or expiration. Revocation retires a certificate before it expires (e.g., due to private key compromise).

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| What certificate servers act as an intermediary connecting root certificates with intermediate certificates? | `Intermediate server` |
| What certificate format is often used in Windows servers? | `PFX` |
| What certificate format is commonly used in Linux? | `PEM` |
| What is another name for a "chain certificate"? | `intermediate certificate` |

### Task 5: Mejores prácticas y retos de PKI / PKI best practices and challenges
**Explicación:**

Las mejores prácticas pasan por proteger la clave privada (HSM), separar la CA raíz offline de las CA intermedias, revisar los certificados emitidos y comprobar el estado de revocación mediante OCSP o CRL antes de confiar en un certificado.

> **ES:** Las mejores prácticas incluyen proteger la clave privada (HSM), separar CA raíz offline de CAs intermedias, revisar los certificados emitidos y comprobar el estado de revocación antes de confiar en un certificado. El estado de revocación se consulta de forma estándar mediante **OCSP** (Online Certificate Status Protocol) o listas de revocación (CRL).
> **EN:** Best practices include protecting the private key (HSM), keeping the root CA offline separate from intermediate CAs, reviewing issued certificates, and checking the revocation status before trusting a certificate. Revocation status is queried in a standard way using **OCSP** (Online Certificate Status Protocol) or CRLs.

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| What is the best way to check a certificate's revocation status? | `OCSP` |

### Task 6: Parte práctica — TryHatMe / Practical
**Explicación:**

La parte práctica gira en torno al sitio TryHatMe: se inspecciona su certificado autofirmado (la *locality* del certificado es `Meowing`), se vuelcan credenciales que esconden una flag, y se revisan pedidos de sombreros (el primero ordenado por `cap_collector` es un `witch hat` y hay peticiones ocultas en los pedidos).

> **ES:** Práctica TryHatMe: inspección del certificado autofirmado (locality `Meowing`), credenciales filtradas con flag oculta, y pedidos de sombreros con peticiones encubiertas.
> **EN:** TryHatMe practical: inspecting the self-signed certificate (locality `Meowing`), leaked credentials with a hidden flag, and hat orders with covert requests.

| Pregunta / Question | Respuesta / Answer |
|----------|--------|
| What's the locality of the self-signed certificate used by the TryHatMe website? | `Meowing` |
| What's the hidden flag in the credentials dumped? | `THM{Pa55w0rdHats!}` |
| What's the first hat ordered by cap_collector? | `witch hat` |
| What other hat requests are lurking in the TryHatMe orders? | `THM{HaTTriCxZ}` |

> **Nota:** El dump local agrupa en la Task 6 solo las 3 últimas respuestas; la `locality` `Meowing` pertenece a la práctica según la clave completa del room (frontera exacta de task puede variar según la versión de la sala). English: the local dump groups only the last 3 answers under Task 6; the `Meowing` locality belongs to the practical per the full room answer key.

### Tabla de preguntas y respuestas

| # | Pregunta | Respuesta |
|---|----------|-----------|
| 1 | Complete to the next task (Task 1) | `No answer needed` |
| 2 | In asymmetric cryptography, which key is openly shared with others? | `public key` |
| 3 | What certificate component shows information about the certificate entity that issued a certificate? | `CN` |
| 4 | What do we call a trusted entity for third-party verification of certificates? | `certificate authority` |
| 5 | What certificate servers act as an intermediary connecting root certificates with intermediate certificates? | `Intermediate server` |
| 6 | What certificate format is often used in Windows servers? | `PFX` |
| 7 | What certificate format is commonly used in Linux? | `PEM` |
| 8 | What is another name for a "chain certificate"? | `intermediate certificate` |
| 9 | What is the best way to check a certificate's revocation status? | `OCSP` |
| 10 | What's the locality of the self-signed certificate used by the TryHatMe website? | `Meowing` |
| 11 | What's the hidden flag in the credentials dumped? | `THM{Pa55w0rdHats!}` |
| 12 | What's the first hat ordered by cap_collector? | `witch hat` |
| 13 | What other hat requests are lurking in the TryHatMe orders? | `THM{HaTTriCxZ}` |

> **Nota de validación (12 preguntas con respuesta + 1 intro):** clave íntegra contrastada con el dump local de respuestas (Try-Hack-Me-Rooms-Answers → "Public Key Infrastructure") y la clave pública de thmrevenant (GitHub, rooms/public key infrastructure.txt); flujo práctico cross-check con writeups de RosanaFSS, sornphut y sehgalrudra07 (Medium). English: full set of 12 answers cross-validated against the local answers dump, the public thmrevenant answer key, and three Medium walkthroughs.

---

**Metodología:**

1. **Paso / Step - Comprender los certificados:** Un certificado liga una identidad a una clave pública y es firmado por una CA.
2. **Paso / Step - Modelar la confianza:** Se construye una cadena jerárquica root → intermediate → end-entity; los clientes confían en la root de su almacén.
3. **Paso / Step - Ciclo de vida:** Tras generar el par de claves y el CSR, la CA emite, publica y firma el certificado.
4. **Paso / Step - Validación:** El cliente verifica firma, validez temporal y estado de revocación (CRL/OCSP).
5. **Paso / Step - Renovación y revocación:** Se renueva antes de expirar o se revoca cuando la clave privada se compromete.

### Cadena de ataque / Attack Chain

```
Cliente genera claves + CSR
        │
        ▼
CA Raíz (offline, autofirmada)
        │ emite
        ▼
CA Intermedia  ──►  "intermediate certificate"
        │ emite
        ▼
Certificado end-entity (clave pública + identidad)
        │
        ▼
Cliente valida: firma + validez + OCSP/CRL
```

**Learning chain:** Certificados → cadena de confianza → ciclo de vida → validación → mejores prácticas.

**Lección:** *La confianza en PKI depende de proteger agresivamente la clave privada de las CA raíz y de comprobar siempre el estado de revocación (OCSP) antes de confiar en cualquier certificado; un certificado comprometido no confirma identidad.*

**MITRE ATT&CK:** T1587.001 Develop Capabilities (Code Signing Certificates) · T1573 Encrypted Channel · T1557 Adversary-in-the-Middle (contexto de validación).

**Fuente:** [TryHackMe - Public Key Infrastructure](https://tryhackme.com/room/publickeyinfrastructure)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.
**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.
**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).
**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.