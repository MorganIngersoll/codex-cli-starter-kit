# Codex CLI Troubleshooting Checklist (常见报错排查)

| Symptom / Error | Root Cause | Fix |
| --- | --- | --- |
| `codex: command not found` | npm global bin path missing from system `PATH` | Run `npm config get prefix`, add path to `PATH`, and restart terminal |
| `401 Unauthorized` | `env_key` mismatch (case-sensitive) or leading/trailing spaces | Verify `echo $ZORIX_API_KEY` (or `$env:ZORIX_API_KEY`) matches `config.toml` |
| Config parse error on Windows | File saved with UTF-8 BOM (e.g. Notepad) | Re-save `config.toml` as **UTF-8 (no BOM)** in VS Code |
| Slow responses / drifting rules | Build artifacts (`dist/`, `node_modules/`) or huge logs in context | Add build dirs to `.gitignore` and run `/compact` or `/new` |
| Unintended wide refactors | Missing repo guardrails | Add a concise `AGENTS.md` (< 40 lines) pinning scope and test commands |

Full Chinese engineering walkthrough: https://gpt.haotuglobal.cn/blog/codex-beginner-guide
