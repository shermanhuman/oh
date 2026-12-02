# oh

Six Claude Code and Codex plugins under `plugins/`: `oh` (working agreements, always-on hook) and the stack and API plugins `oh-phoenix`, `oh-tekmetric`, `oh-telnyx`, `oh-postmark`, `oh-groq`. They are listed in this repository's own marketplace (`.claude-plugin/marketplace.json`, named `mapleset`). oh is the owner's personal ruleset: machine-level rules and tools only. How the factory plans, reviews, opens PRs and releases is the Sugarhouse board's, whose rules reach every session through the `sugarhouse` plugin; don't add factory process here.

- Before `sugar release`, one PR into `rc` bumps `version` in each changed plugin's `.claude-plugin/plugin.json`; feature PRs carry no bump, and a hotfix carries its own, as a PR into `hotfix`. Without a bump, installed copies never update.
- After editing `plugins/oh/hooks/always-on.md`, run `python3 scripts/build-hooks.py` and commit the regenerated `session-start.json` (CI checks they match).
- Before a PR: `claude plugin validate plugins/<name>` for each changed plugin and `python3 scripts/build-hooks.py --check`. To try a plugin locally without installing it: `claude --plugin-dir plugins/<name>`.
