# Security model and limits

This is an experimental browser-local diagnostic. It is not a production relying-party server, account system, or independently audited cryptographic implementation.

## What a passed browser attempt establishes

A credential returned under the requested single algorithm, then signed a fresh locally generated challenge. The shared verification engine checked the origin, challenge, RP ID hash, credential ID, user presence and verification, backup flags, counter progression where nonzero, public-key encoding and sizes, and assertion signature.

The browser requests only the selected algorithm. Classical fallback cannot satisfy a post-quantum probe. Registration and assertion each use a 32-byte cryptographically random challenge. There is no unattended automatic credential creation; informed consent and browser/authenticator interaction are required.

Registration requests `none` attestation. Other formats are rejected, rather than implicitly trusted. There is no manufacturer attestation-chain validation or authenticator certification. COSE key support is limited to ES256 EC2/P-256 and ML-DSA AKP from RFC 9964. ML-DSA uses an empty context. ECDSA DER signatures are strictly converted to WebCrypto's fixed-width form.

The page's trusted code, browser, OS, selected authenticator, dependency supply chain and host are trust assumptions. A malicious client or modified page can fabricate an export. A downloaded report is not independently signed or attested. A user-selected provider is not proof of provider identity. The CLI can verify raw captured bytes but caller-supplied expectations must be trusted independently of those bytes; this still cannot establish provenance or hardware identity.

## What it does not establish

- Support across all browsers, authenticators or installations of a provider.
- Production server verification or application integration.
- Full WebAuthn conformance, production registration policy, server challenge storage or anti-replay account state.
- Hardware-backed key storage, manufacturer trust, biometric security or password-manager sync security.
- Account recovery, session management, TLS certificates/key exchange or whole-system quantum resistance.
- A practical quantum attack against today's passkeys, or a guarantee against future cryptanalysis.

Do not embed the diagnostic as production authentication middleware. Prefer established authentication libraries and a reviewed migration process.

## Privacy and retention

Credentials remain in the user's authenticator until manually removed. The page stores public credential data only in tab memory and clears its reference on completion, reset or refresh. JavaScript garbage collection does not promise secure memory erasure. No credential material or result is uploaded by the app. There are no accounts, analytics, storage APIs or remote AI calls. The host still sees ordinary page and asset requests.

Sanitized exports whitelist fields and omit credential IDs, keys, challenges, signatures, attestation objects, RP IDs, origins and raw authentication data. They include user-agent, timestamp, requested algorithm, raw algorithm key-byte counts (not COSE encoding sizes), checks and an optional provider selected by the user. Review before sharing. Tests and raw evidence should use disposable credentials; never commit private captures.

## Error semantics

NotSupportedError during registration means the attempt was rejected as unsupported, without identifying the responsible component. NotAllowedError, AbortError, security restrictions and unknown platform errors remain inconclusive. Verification rejection produces failed, with a bounded code rather than arbitrary platform error details.

## Cryptography and dependency status

ML-DSA verification uses pinned `@noble/post-quantum`; ES256 uses platform WebCrypto. CBOR uses pinned `cborg` with duplicate-key rejection, definite-length containers, and input bounds. No cryptographic primitive is implemented here. DER conversion and WebAuthn parsing are local adapter code and need review before any broader use.

The noble library states limitations around JavaScript constant-time guarantees and independent audit status. This tool uses noble verification in the browser and synthetic signing in tests/CLI self-test. It does not use noble to store or manage real authenticator private keys. See upstream security notes and the checked-in lockfile.

## Verification strategy

Tests cover real cryptographic verification and rejection paths, native OpenSSL interoperation under Node 24, offline portable bundle execution, actual Chromium WebAuthn with a virtual ES256 authenticator, and synthetic PQ UI flows across browser engines. Virtual/synthetic tests do not prove physical hardware or a real PQ password-manager integration. Client discovery checks do not prove an AI agent's reasoning quality. Exact receipts belong in `docs/VERIFICATION.md` and `COMPATIBILITY.md`.
