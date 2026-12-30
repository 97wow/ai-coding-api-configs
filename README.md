# AI Coding API Configs (`Claude Code` · `Codex CLI` · `Cursor` · `Cline` · `Roo Code` · `Cherry Studio`)

Copy-pasteable configuration templates and concrete error fixes for connecting mainstream AI coding tools to an **Anthropic / OpenAI-compatible API gateway** such as [**llmapi.pro**](https://llmapi.pro).

> **Quick Links**: [Live Docs](https://llmapi.pro/docs) · [Claude Code Guide](https://llmapi.pro/docs/claude-code) · [Interactive Setup Tool](https://llmapi.pro/tools/api-setup) · [All 54 Live Models](https://llmapi.pro/all-models) · [Models & Pricing](https://llmapi.pro/plans) · [Antigravity Guide](https://llmapi.pro/docs/antigravity) · [`llms.txt`](https://llmapi.pro/llms.txt)

> **Model Selection & Quota Weighting (2026-12-23)**: Flagship models (`claude-opus-5-6`, `claude-opus-5-5`, `claude-fable-5-2`, `gpt-6.3-astra`, `gemini-4-neon`) use `3x` subscription quota weight for deep multi-file refactoring; standard models (`claude-sonnet-5-6`, `claude-sonnet-5-5`, `claude-haiku-5-5`, `gpt-6.2-sol`, `gemini-3.8-flash`, `deepseek-v4.1-flash`) stay at `1x` for high-frequency daily coding. Existing API keys require no changes.

---

<!-- AUTO-SYNC:START -->
## Live Model Catalog Snapshot (Auto-Synced Daily · `2026-12-30`)

- **Live Models Verified**: **`54`** via [`GET /v1/models`](https://llmapi.pro/v1/models) (`HTTP 200`, `1314ms`) · [`/llms.txt`](https://llmapi.pro/llms.txt) (`200 OK`)
- **Full Spec Matrix**: See [**`MODELS_MATRIX.md`**](./MODELS_MATRIX.md) · [**中文配置指南 `README_CN.md`**](./README_CN.md)
- **3-Second Endpoint Doctor CLI**: [`97wow/claude-code-relay-doctor`](https://github.com/97wow/claude-code-relay-doctor)

| Model Family | Live Count | Protocol Compatibility | Representative Model IDs |
| :--- | :---: | :--- | :--- |
| **Anthropic Claude** | 14 | Anthropic `/v1/messages` + OpenAI `/v1/chat/completions` | `claude-fable-5`, `claude-fable-5-1`, `claude-fable-5-2` |
| **OpenAI GPT** | 15 | OpenAI `/v1/responses` + `/v1/chat/completions` | `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.5` |
| **Google Gemini** | 11 | OpenAI `/v1/chat/completions` + Gemini native | `gemini-3.1-flash-lite`, `gemini-3.1-pro-preview`, `gemini-3.5-flash` |
| **DeepSeek** | 2 | OpenAI `/v1/chat/completions` | `deepseek-v4.1-flash`, `deepseek-v4.1-flash-1214` |
| **Qwen** | 1 | OpenAI `/v1/chat/completions` | `qwen3.8-max` |
| **Other** | 11 | OpenAI `/v1/chat/completions` | `grok-3`, `grok-4`, `grok-4-fast` |
<!-- AUTO-SYNC:END -->

---

## 1. Claude Code CLI (macOS / Linux / Windows)

### Environment Variables (macOS / Linux)

```bash
export ANTHROPIC_BASE_URL="https://llmapi.pro"
export ANTHROPIC_AUTH_TOKEN="sk-your-key-here"
claude
```

### Persistent Config (`~/.claude/settings.json`)

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://llmapi.pro",
    "ANTHROPIC_AUTH_TOKEN": "sk-your-key-here"
  }
}
```

> **Windows PowerShell**:
> ```powershell
> $env:ANTHROPIC_BASE_URL="https://llmapi.pro"
> $env:ANTHROPIC_AUTH_TOKEN="sk-your-key-here"
> claude
> ```
> Or use the one-line installer: [`llmapi-pro/claude-code-setup`](https://github.com/llmapi-pro/claude-code-setup).

---

## 2. Codex CLI (`~/.codex/config.toml`)

```toml
model_provider = "llmapi"
model = "gpt-6.3-astra"

[model_providers.llmapi]
name = "LLMAPI"
base_url = "https://llmapi.pro/v1"
env_key = "LLMAPI_API_KEY"
wire_api = "responses"
```

```bash
export LLMAPI_API_KEY="sk-your-key-here"
codex
```

---

## 3. Cline / Roo Code / Cursor / Cherry Studio

| Client | API Provider Mode | Base URL | Notes |
|---|---|---|---|
| **Cline / Roo Code** | Anthropic (Custom Base URL) | `https://llmapi.pro` | Do **not** append `/v1/messages` — the SDK adds it automatically |
| **Cline / Roo Code** | OpenAI Compatible | `https://llmapi.pro/v1` | For GPT / DeepSeek / Qwen / Gemini models |
| **Cursor** | Override OpenAI Base URL | `https://llmapi.pro/v1` | Enable custom key in Cursor Settings → Models |
| **Cherry Studio** | Anthropic / OpenAI | `https://llmapi.pro` / `https://llmapi.pro/v1` | Supports multi-model switching & prompt caching |
| **OpenCode** | Anthropic / OpenAI | `https://llmapi.pro` | Full tool-use & streaming support |
| **Hermes Agent** | Custom Provider | `https://llmapi.pro` | One-shot script: [`llmapi-pro/hermes-setup`](https://github.com/llmapi-pro/hermes-setup) |

---

## 4. Common Errors & Exact Fixes (常见报错速查)

| HTTP Code / Error | Root Cause (原因) | Exact Fix (解决方案) |
|---|---|---|
| **`401 Unauthorized`** | Key prefix/whitespace error or using `ANTHROPIC_API_KEY` instead of `ANTHROPIC_AUTH_TOKEN` | Trim spaces; in Claude Code use `ANTHROPIC_AUTH_TOKEN`; confirm key is active at [llmapi.pro](https://llmapi.pro) |
| **`403 Forbidden`** | Trial quota exhausted, expired subscription, or mismatched key type (subscription vs metered key) | Check key billing mode & remaining quota on the dashboard |
| **`404 Not Found`** | Double `/v1/v1` in Base URL (e.g. setting `https://llmapi.pro/v1` for Anthropic SDK) | Anthropic SDK expects `https://llmapi.pro` (no `/v1`); OpenAI SDK expects `https://llmapi.pro/v1` |
| **`429 Too Many Requests`** | Hit 5-hour / weekly rolling window or concurrent agent retry storm | Back off using `Retry-After` header; reduce parallel subagent concurrency |
| **`503` / `socket closed`** | Long tool-call timeout or local proxy dropping idle SSE streams | Disable conflicting local HTTP proxy for `llmapi.pro` or increase client stream timeout |

More deep-dive troubleshooting guides: [llmapi.pro/blog](https://llmapi.pro/blog)

---

## 5. Related Open-Source Resources

- [`llmapi-pro/awesome-claude-code-china`](https://github.com/llmapi-pro/awesome-claude-code-china) — Curated Claude Code resources for Chinese developers
- [`llmapi-pro/claude-code-setup`](https://github.com/llmapi-pro/claude-code-setup) — One-line Claude Code installer
- [`llmapi-pro/claude-md-templates`](https://github.com/llmapi-pro/claude-md-templates) — Production `CLAUDE.md` templates
- [`llmapi-pro/journal`](https://github.com/llmapi-pro/journal) — Production engineering notes & protocol postmortems
- [`3api-pro/relay-panel`](https://github.com/3api-pro/relay-panel) — Open-source multi-site relay orchestration panel

## License

MIT
