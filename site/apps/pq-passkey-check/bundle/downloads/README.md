# PQ Passkey Check

[Try the browser checker](https://oss.flowstacks.xyz/pq-passkey-check) · [FlowStacks OSS](https://oss.flowstacks.xyz/)

**Can your setup use post-quantum passkeys? Test the actual algorithm and verify a fresh sign-in signature.**

An open-source browser diagnostic, offline CLI, and portable AI skill. No account, telemetry, paid API, or report uploads. Apache-2.0, with third-party licenses preserved.

![Desktop preview](docs/preview.png)

## What it does

- Requests exactly one WebAuthn signature algorithm: ML-DSA-44, ML-DSA-65, ML-DSA-87, or a classical ES256 baseline.
- Checks registration, then verifies a fresh authentication assertion locally in the browser.
- Reports passed, failed, unsupported, or inconclusive without treating cancelled prompts as proof of missing support.
- Exports a sanitized JSON report, with no credential IDs, public keys, signatures, challenges, or raw authentication payloads.
- Gives coding agents an offline, self-contained skill to inspect concrete registration options and verify supplied test evidence.

This is an experimental compatibility diagnostic, **not an identity provider, cryptographic certification, or production authentication library**. A classical pass is never a PQ pass. See [the security model](docs/SECURITY-MODEL.md) and [verification receipts](docs/VERIFICATION.md).

## Run locally

Development: Node.js 24. Portable skill CLI: Node.js >=20.19.

```sh
npm ci
npm run build
npm run preview
```

Open `http://localhost:4173`. Check the consent box, select an algorithm and create a disposable passkey. If registration succeeds, approve **Verify sign-in**. Remove the disposable “PQ Passkey Check” credential in your authenticator afterwards. Refreshing clears the app's in-memory credential state; it does not delete the credential from your authenticator.

HTTPS or loopback HTTP is required. The browser and chosen authenticator determine availability. Registration uses `attestation: none` and requires user verification.

## Offline CLI

The bundled executable needs Node only, even when the skill is copied away from this repository:

```sh
node skills/check-pq-passkeys/scripts/pq-check.mjs algorithms
node skills/check-pq-passkeys/scripts/pq-check.mjs self-test
node skills/check-pq-passkeys/scripts/pq-check.mjs inspect examples/registration-options.json
```

`inspect` accepts concrete JSON WebAuthn registration options. It is not a source-code scanner. Offered algorithms are configuration evidence; runtime compatibility remains unproven.

`self-test` verifies real ES256 and ML-DSA signatures using synthetic WebAuthn fixtures. It does not access or test your device's authenticator.

`verify <ceremony.json>` verifies supplied raw registration and assertion bytes against caller-supplied trusted expectations. See the [input contract](skills/check-pq-passkeys/references/evidence.md). It cannot establish where a capture came from. Exit codes: 0 completed, 1 verification failure, 2 invalid input/usage.

## AI skill installation

The same self-contained `skills/check-pq-passkeys/` folder supports Claude Code, Codex, Hermes, Cursor, Kimi and other clients that implement the Agent Skills format and permit local commands. Node is required for execution. Discovery and runtime evidence are separate; see [COMPATIBILITY.md](COMPATIBILITY.md).

### Install with npx

Run this from the project where you want to use the skill:

```sh
npx skills add smukh/pq-passkey-check --skill check-pq-passkeys --copy
```

This uses the [skills CLI](https://github.com/vercel-labs/skills) to fetch the complete skill folder directly from GitHub. Select your agent if prompted. `--copy` preserves the bundled CLI, references, and licenses without agent-directory symlinks. This repository does not need an npm package release.

The current skills installer (1.10.1) requires **Node >=22.20.0**; Node 24 is recommended. The installed checker itself supports Node >=20.19.

For Claude Code specifically:

```sh
npx skills add smukh/pq-passkey-check --skill check-pq-passkeys --agent claude-code --copy
```

Add `--global` to install at user scope instead of project scope. To preview discovery without installing:

```sh
npx skills add smukh/pq-passkey-check --list
```

Public-repository discovery was verified with the patched installer described in [COMPATIBILITY.md](COMPATIBILITY.md). A plain `npx skills` invocation uses upstream installer dependencies and does not inherit that test environment's `tar` override. Whole-folder copying avoids the external installer.

After installation, start a fresh agent session and ask: “Use check-pq-passkeys to inspect our WebAuthn registration options. Separate configuration evidence from what still needs a real browser and authenticator test.”

### Install by copying

**Recommended: copy the whole skill folder.** No third-party installer or package download is needed to use it.

```sh
mkdir -p /path/to/your-project/.agents/skills
cp -R skills/check-pq-passkeys /path/to/your-project/.agents/skills/
```

Run these commands from this repository, replacing the destination with your project. For another client, use its directory from the table below.

Copying the folder avoids an external installer. See [compatibility and installer checks](COMPATIBILITY.md) for tested routes and versions.

Preserve scripts, references, and licenses when copying to your client's skill location:

| Client | Project / user route | Invocation |
|---|---|---|
| Codex | `.agents/skills/` or `~/.agents/skills/` | `$check-pq-passkeys` |
| Claude Code | `.claude/skills/` or `~/.claude/skills/` | `/check-pq-passkeys` |
| Cursor | `.agents/skills/` (current installer route), or `~/.cursor/skills/` | Client skills UI or matching request |
| Kimi Code CLI | `.agents/skills/` (shared route), or `.kimi/skills/` | Client skills discovery / invocation |
| Hermes | `skills.external_dirs` pointing to this repository's absolute `skills` directory | `/check-pq-passkeys` |

Hermes configuration (merge with existing settings; do not replace unrelated configuration):

```yaml
skills:
  external_dirs:
    - /absolute/path/to/pq-passkey-check/skills
```

Both plugin routes are packaged, using the same skill folder:

```text
# Claude Code
/plugin marketplace add smukh/pq-passkey-check
/plugin install pq-passkey-check@pq-passkey-check

# Codex
codex plugin marketplace add smukh/pq-passkey-check
codex plugin add pq-passkey-check@pq-passkey-check
```

Example request: “Use check-pq-passkeys to inspect our registration options, explain whether ML-DSA is offered, and identify what still needs a browser test.”

The skill instructs agents to distinguish configuration checks, synthetic tests, unsigned reports, and verified browser attempts.

## Test and build

```sh
npm run build
npm run check
npm test
npx playwright install chromium firefox webkit
npm run test:browser
```

Node 24 tests include independent native OpenSSL ↔ JavaScript ML-DSA interoperability. Browser tests distinguish Chromium's actual WebAuthn virtual-authenticator ES256 flow from synthetic PQ UI tests. No real PQ hardware compatibility is implied.

The build regenerates the committed standalone skill CLI and third-party notices. CI checks reproducibility. The static build uses relative asset URLs and can be hosted under a GitHub Pages subpath. Deployment is manual and separate from testing.

## Scope and privacy

Report exports include a timestamp, browser user-agent and an optional **user-selected, unverified** provider label. Inspect before sharing. There is no automatic public matrix, analytics, upload endpoint, AI API call, or production auth backend in v0.1.0. The app itself performs no network requests after loading its local assets; hosting providers still receive normal page/asset requests. Exported results are unsigned self-reported diagnostics.

The checker does not establish TLS quantum resistance, account recovery security, production server acceptance, full attestation trust, hardware security, or whole-application security. Standard classical passkeys remain useful; this tool does not claim today's passkeys are broken.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Report reproducible interoperability issues with versions and sanitized output. Do not post credentials or private captures. Security reporting is described in [SECURITY.md](SECURITY.md).

## Standards and credits

- [Agent Skills specification](https://agentskills.io/specification)
- [WebAuthn](https://www.w3.org/TR/webauthn-3/)
- [RFC 9964](https://www.rfc-editor.org/rfc/rfc9964.html), ML-DSA COSE algorithms and AKP keys
- [noble-post-quantum](https://github.com/paulmillr/noble-post-quantum) and [cborg](https://github.com/rvagg/cborg), with licenses in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)

## License

[Apache-2.0](LICENSE). Copyright 2026 smukh. Third-party components retain their respective licenses.
