# Cursor, Cline & Roo Code Setup (OpenAI-Compatible)

| Client | Base URL | Recommended Group | Example Model ID |
| --- | --- | --- | --- |
| **Cursor** | `https://api.zorixai.cn/v1` | `ds官key分组` / `claude` / `gemini` | `deepseek-v4.1-flash`, `claude-sonnet-5-5` |
| **Cline (VS Code)** | `https://api.zorixai.cn/v1` | `ds官key分组` / `ccmax特惠分组` | `deepseek-v4-pro`, `kimi-k3-0711-preview` |
| **Roo Code** | `https://api.zorixai.cn/v1` | `ds官key分组` / `gpt不降智` | `deepseek-v4.1-flash`, `gpt-6.1-sol` |

## Quick Tips
- Mainland China direct connection: prefer the Hong Kong edge endpoint `https://api.zorixai.cn/v1`.
- Overseas / VPN: use `https://zorixai.cn/v1` (or `https://zorixai.cn` for Anthropic Messages clients).
- If you see HTTP `404` on `/v1/v1/...`, remove the trailing `/v1` from the Base URL setting.
- Full model pricing & routing groups: https://zorixai.cn/pricing
