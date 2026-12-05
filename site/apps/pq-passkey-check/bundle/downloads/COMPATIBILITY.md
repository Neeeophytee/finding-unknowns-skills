# Agent compatibility

The portable Agent Skills folder is the compatibility contract. `SKILL.md` uses standard name, description, license, compatibility, and string metadata fields. Product-specific optional UI metadata is isolated in `agents/openai.yaml`. No hooks, MCP service, API key, auto-install, or client-specific instruction variables are required.

The folder includes the executable bundle, supporting evidence reference, and all required licenses. Copying only `SKILL.md` is insufficient. Local command execution and Node >=20.19 are required. Text-only agents can read the instructions but cannot execute the checker.

## Coverage

| Client / route | Packaging | Measured evidence |
|---|---|---|
| Codex directory skill | `.agents/skills/check-pq-passkeys/` | Codex CLI 0.143.0: exact name, description and installed project path visible in model prompt |
| Codex plugin | `.codex-plugin/plugin.json` + `.agents/plugins/marketplace.json` | Manifest and path validation; live plugin installation not exercised |
| Claude Code skill / plugin | Standard skill folder + `.claude-plugin/` manifests | Claude Code 2.1.337 official strict plugin/marketplace validation passed without warnings; invocation not exercised |
| Hermes | `skills.external_dirs` or copied skill folder | Hermes 0.15.1: skill listed as enabled from an isolated HERMES_HOME |
| Cursor | Standard folder / generic skills installer | Patched skills installer copied the complete skill using this agent target; client runtime unavailable |
| Kimi Code CLI | Standard folder / generic skills installer | Patched skills installer copied the complete skill using this agent target; client runtime unavailable |
| Generic skills CLI | `skills/check-pq-passkeys/SKILL.md` | skills 1.10.1 + tar 8.1.3: one skill discovered; local copy installation passed for Codex, Claude Code, Cursor and Kimi |

Discovery checks used isolated project folders.

Installation routes are documented for each client. It does not claim identical behavior across all agents, model versions, permissions, or operating systems. Additional clients supported by the generic installer can use the same format; actual invocation is unverified until measured.

## Reproduce safely

Use Node 24 for current installer/development tools. The isolated discovery receipt uses skills 1.10.1 with tar overridden to patched 8.1.3 and telemetry disabled. The upstream unpatched installer currently has a tar advisory; use whole-folder copying as documented in README instead. Discovery previews do not establish runtime behavior.

For actual client checks, use fresh temporary directories and isolated client configuration. Never overwrite personal configuration or publish full prompt contents. For Codex directory and plugin routes, use separate workspaces so a directory-installed skill cannot disguise a broken plugin. Check both the skill name and its exact description in model-visible prompt input.

For Hermes, point an isolated `HERMES_HOME/config.yaml` at this repo's absolute `skills` path and run `hermes skills list`; verify `check-pq-passkeys` is enabled. This is discovery, not an agent execution evaluation.

## Sources checked for this release

- https://agentskills.io/specification
- https://learn.chatgpt.com/docs/build-skills
- https://code.claude.com/docs/en/plugins/manifest-reference
- https://hermes-agent.nousresearch.com/docs/user-guide/features/skills
- https://moonshotai.github.io/kimi-cli/en/customization/skills.html
- https://cursor.com/docs/context/skills

Checked December 5, 2026. Runtime receipts are scoped to the exact installed versions, not a guarantee for all future client releases.
