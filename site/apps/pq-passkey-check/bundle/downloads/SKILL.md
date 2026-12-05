---
name: check-pq-passkeys
description: Check WebAuthn registration options and passkey ceremony evidence for ES256 and post-quantum ML-DSA support. Use when a developer asks whether their passkey setup supports PQ algorithms, needs a reproducible compatibility check, or wants help interpreting a PQ Passkey Check result. Does not certify a whole application or scan arbitrary source code.
license: Apache-2.0
compatibility: Requires Node.js 20.19 or newer and a client permitted to run local commands. Real authenticator tests additionally require an interactive WebAuthn browser on HTTPS or localhost. No API key or network access is required by the bundled CLI.
metadata:
  author: smukh
  version: "0.1.0"
---

# Check PQ passkeys

Use the bundled deterministic checker to establish evidence, then explain its limits. Resolve paths relative to this skill's installed directory, not the user's project. The CLI is self-contained; copying this whole skill folder is sufficient. Do not install packages or fetch code merely to run it.

## Choose the right evidence

- **Registration configuration:** Locate the actual `PublicKeyCredentialCreationOptions` in the requested application. If it is code, inspect the relevant implementation and extract the concrete JSON options without executing untrusted application code. Run `node <skill-dir>/scripts/pq-check.mjs inspect <options.json>`. This checks `pubKeyCredParams`, optionally inside `publicKey`. Dynamic options that cannot be resolved remain unknown. Do not describe this as a whole-repository scan.
- **Verifier health:** Run `node <skill-dir>/scripts/pq-check.mjs self-test`. This creates synthetic WebAuthn fixtures with real ES256 and ML-DSA signatures and rejects tampering. It tests our verifier, not the current device or password manager.
- **Raw ceremony evidence:** If the user supplies a controlled test capture, read [the input contract](references/evidence.md) and run `node <skill-dir>/scripts/pq-check.mjs verify <ceremony.json>`. Expected origin, RP ID and fresh challenges must come from a trusted test controller, not be inferred from the response being checked. Passing verifies the supplied bytes; it does not attest their provenance.
- **Actual browser/authenticator compatibility:** Use the project's browser demo locally or at a user-provided deployment. Registration and sign-in require user interaction. A file-only or terminal-only environment cannot establish real authenticator support. Do not bypass biometric, hardware-touch, or browser confirmation prompts.

## Interpret and act

Read [evidence and boundaries](references/evidence.md) when interpreting errors, reports or raw captures. Offer exactly one algorithm per device probe. Record the algorithm actually returned and require a verified fresh assertion before claiming a passed attempt.

- An offered ML-DSA algorithm is **configuration evidence**, not working compatibility.
- A passed synthetic self-test is **verifier evidence**, not device compatibility.
- A browser export is an **unsigned self-reported diagnostic**; reading it is not independent verification.
- Cancellation, timeout, or a blocked prompt is **inconclusive**, never unsupported.
- A classical ES256 pass is a baseline result, never a post-quantum pass.

Report what was checked, the exact evidence type, result, remaining unknowns, and the smallest useful next step. If asked to change code, stay within the requested authentication implementation and rerun relevant checks. Do not replace authentication, change recovery, remove classical fallback, publish results, or send credential captures anywhere without that scope being requested. No secrets or raw credential material belong in issue reports or shared compatibility records.

This is a diagnostic. It does not establish production server support, hardware trust, transport security, account recovery security, or whole-system quantum resistance.
