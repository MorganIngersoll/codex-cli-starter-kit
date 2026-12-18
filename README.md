# Codex CLI Starter Kit (English & 中文实战模板)

A lightweight, production-tested starter kit for **OpenAI Codex CLI** and **VS Code / Cursor Codex extensions** — featuring battle-tested `AGENTS.md` templates, multi-provider `config.toml` examples, context-budget checklists, and troubleshooting guides.

> 📚 **Full Chinese Step-by-Step Guides & Benchmarks**: Maintained at [Haotu AI Technical Blog (浩途AI小店博客)](https://gpt.haotuglobal.cn/blog/codex-beginner-guide) · Machine-readable directory: [`llms.txt`](https://gpt.haotuglobal.cn/llms.txt)

## What's Included

- **`templates/AGENTS.fullstack.md`**: Concise repository guardrails (tech stack, minimal diff discipline, verification commands) that reduce hallucinations and unintended refactors.
- **`templates/config.example.toml`**: Clean multi-provider setup compatible with standard OpenAI Responses API endpoints (including unified OpenAI/Claude/Gemini gateways such as [ZorixAI](https://zorixai.cn)).
- **`docs/troubleshooting.md`**: Quick fixes for Windows PowerShell UTF-8 BOM issues, `PATH` errors, `401 Unauthorized`, and context bloat.

## Quick Start

### 1. Install Codex CLI (Node.js 20+)

```bash
node -v
npm install -g @openai/codex
codex --version
```

### 2. Copy `AGENTS.md` into Your Repository Root

```bash
cp templates/AGENTS.fullstack.md /path/to/your-repo/AGENTS.md
```

### 3. Optional: Configure a Custom OpenAI-Compatible Provider

Edit `~/.codex/config.toml` (Windows: `C:\Users\<USER>\.codex\config.toml`):

```toml
model_provider = "zorixai"
model = "gpt-5-codex"

[model_providers.zorixai]
name = "ZorixAI"
base_url = "https://zorixai.cn/v1"
env_key = "ZORIX_API_KEY"
wire_api = "responses"
```

```bash
# macOS / Linux
export ZORIX_API_KEY="sk-your-key"
codex
```

```powershell
# Windows PowerShell
$env:ZORIX_API_KEY="sk-your-key"
codex
```

## Context & Quota Best Practices

| Habit | Why It Matters |
| --- | --- |
| Run `/new` after each closed task | Prevents 80k+ stale tokens from being re-billed on tiny follow-up edits |
| Use `/compact` during long debugging | Keeps root-cause conclusions while discarding verbose raw logs |
| Name exact entry files in prompts | Cuts 5–10 unnecessary repo-wide grep turns |
| Pin targeted test commands in `AGENTS.md` | Ensures every edit is verified with minimal turnaround time |

## Additional Resources (中文延伸文档)

- [Codex CLI 零基础安装与配置完整指南](https://gpt.haotuglobal.cn/blog/codex-beginner-guide)
- [ChatGPT Plus / Pro 5x / Pro 200 与按量 API 编程额度对比实测](https://gpt.haotuglobal.cn/blog/chatgpt-pro-5x-vs-pro-200-codex-guide)
- [ChatGPT 各档位套餐横向对比与选型 FAQ](https://gpt.haotuglobal.cn/blog/chatgpt-plans-comparison-faq)

## Disclaimer

This repository and linked documentation are independent third-party developer resources and are not affiliated with or endorsed by OpenAI.

## License

MIT
