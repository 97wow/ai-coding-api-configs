# Live Multi-Model Catalog & Protocol Matrix (54 Models)

> **Auto-verified on 2027-01-02 (UTC)** against live [`https://llmapi.pro/v1/models`](https://llmapi.pro/v1/models) (`HTTP 200`, `2274ms`) and [`llms.txt`](https://llmapi.pro/llms.txt) (`200 OK`).
>
> For CLI setup snippets (`Claude Code`, `Codex CLI`, `Cursor`, `Cline`, `Roo Code`), see [README.md](./README.md) or [中文说明 README_CN.md](./README_CN.md).

## Family Summary (模型家族汇总)

| Model Family | Live Count | Recommended Protocol / Base URL | Sample IDs |
| :--- | :---: | :--- | :--- |
| **Anthropic Claude** | 14 | Anthropic `/v1/messages` + OpenAI `/v1/chat/completions` | `claude-fable-5`, `claude-fable-5-1`, `claude-fable-5-2`, `claude-haiku-4-5-20251001` |
| **OpenAI GPT** | 15 | OpenAI `/v1/responses` + `/v1/chat/completions` | `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.5`, `gpt-5.6-codex` |
| **Google Gemini** | 11 | OpenAI `/v1/chat/completions` + Gemini native | `gemini-3.1-flash-lite`, `gemini-3.1-pro-preview`, `gemini-3.5-flash`, `gemini-3.5-flash-lite` |
| **DeepSeek** | 2 | OpenAI `/v1/chat/completions` | `deepseek-v4.1-flash`, `deepseek-v4.1-flash-1214` |
| **Qwen** | 1 | OpenAI `/v1/chat/completions` | `qwen3.8-max` |
| **Other** | 11 | OpenAI `/v1/chat/completions` | `grok-3`, `grok-4`, `grok-4-fast`, `grok-4.1` |

## Full Live Model Specification Table

### Anthropic Claude (14)

| Model ID | Display Name | Context Window | Max Output | Vision | Thinking |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `claude-fable-5` | Claude Fable 5 | 1M | 128K | Yes | Yes |
| `claude-fable-5-1` | Claude Fable 5.1 | 1M | 128K | Yes | Yes |
| `claude-fable-5-2` | Claude Fable 5.2 | 1M | 128K | Yes | Yes |
| `claude-haiku-4-5-20251001` | Claude Haiku 4.5 | 200K | 64K | Yes | Yes |
| `claude-haiku-5-5` | Claude Haiku 5.5 | 1M | 128K | Yes | Yes |
| `claude-opus-4-7` | Claude Opus 4.7 | 1M | 128K | Yes | Yes |
| `claude-opus-4-8` | Claude Opus 4.8 | 1M | 128K | Yes | Yes |
| `claude-opus-5` | Claude Opus 5 | 1M | 128K | Yes | Yes |
| `claude-opus-5-5` | Claude Opus 5.5 | 1M | 128K | Yes | Yes |
| `claude-opus-5-6` | Claude Opus 5.6 | 1M | 128K | Yes | Yes |
| `claude-sonnet-4-6` | Claude Sonnet 4.6 | 1M | 128K | Yes | Yes |
| `claude-sonnet-5` | Claude Sonnet 5 | 1M | 128K | Yes | Yes |
| `claude-sonnet-5-5` | Claude Sonnet 5.5 | 1M | 128K | Yes | Yes |
| `claude-sonnet-5-6` | Claude Sonnet 5.6 | 1M | 128K | Yes | Yes |

### OpenAI GPT (15)

| Model ID | Display Name | Context Window | Max Output | Vision | Thinking |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `gpt-5.4` | GPT-5.4 | 1M | 128K | Yes | Yes |
| `gpt-5.4-mini` | GPT-5.4 Mini | 1M | 128K | Yes | Yes |
| `gpt-5.5` | GPT-5.5 | 1M | 128K | Yes | Yes |
| `gpt-5.6-codex` | GPT-5.6 Codex | 1M | 128K | Yes | Yes |
| `gpt-5.6-luna` | GPT-5.6 Luna | 1M | 128K | Yes | Yes |
| `gpt-5.6-sol` | GPT-5.6 Sol | 1M | 128K | Yes | Yes |
| `gpt-5.6-terra` | GPT-5.6 Terra | 1M | 128K | Yes | Yes |
| `gpt-6-astra` | GPT-6 Astra | 1M | 128K | Yes | Yes |
| `gpt-6-luna` | GPT-6 Luna | 1.1M | 128K | Yes | Yes |
| `gpt-6-sol` | GPT-6 Sol | 1.1M | 128K | Yes | Yes |
| `gpt-6.1-sol` | GPT-6.1 Sol | 1M | 128K | Yes | Yes |
| `gpt-6.1-terra` | GPT-6.1 Terra | 1M | 128K | Yes | Yes |
| `gpt-6.2-astra` | GPT-6.2 Astra | 1M | 128K | Yes | Yes |
| `gpt-6.2-sol` | GPT-6.2 Sol | 1M | 128K | Yes | Yes |
| `gpt-6.3-astra` | GPT-6.3 Astra | 1M | 128K | Yes | Yes |

### Google Gemini (11)

| Model ID | Display Name | Context Window | Max Output | Vision | Thinking |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `gemini-3.1-flash-lite` | Gemini 3.1 Flash Lite | 1M | 128K | Yes | Yes |
| `gemini-3.1-pro-preview` | Gemini 3.1 Pro | 1M | 128K | Yes | Yes |
| `gemini-3.5-flash` | Gemini 3.5 Flash | 1M | 128K | Yes | Yes |
| `gemini-3.5-flash-lite` | Gemini 3.5 Flash Lite | 1M | 128K | Yes | Yes |
| `gemini-3.6-flash` | Gemini 3.6 Flash | 1M | 128K | Yes | Yes |
| `gemini-3.7-flash` | Gemini 3.7 Flash | 1M | 128K | Yes | Yes |
| `gemini-3.8-flash` | Gemini 3.8 Flash | 1M | 128K | Yes | Yes |
| `gemini-4-argon` | Gemini 4 Argon | 1M | 128K | Yes | Yes |
| `gemini-4-carbon` | Gemini 4 Carbon | 1M | 128K | Yes | Yes |
| `gemini-4-hydrogen` | Gemini 4 Hydrogen | 1M | 128K | Yes | Yes |
| `gemini-4-neon` | Gemini 4 Neon | 1M | 128K | Yes | Yes |

### DeepSeek (2)

| Model ID | Display Name | Context Window | Max Output | Vision | Thinking |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | DeepSeek V4.1 Flash | 1M | 128K | Yes | Yes |
| `deepseek-v4.1-flash-1214` | DeepSeek V4.1 Flash 1214 | 1M | 128K | Yes | Yes |

### Qwen (1)

| Model ID | Display Name | Context Window | Max Output | Vision | Thinking |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `qwen3.8-max` | Qwen3.8 Max | 1M | 128K | Yes | Yes |

### Other (11)

| Model ID | Display Name | Context Window | Max Output | Vision | Thinking |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `grok-3` | Grok 3 | 1M | 128K | Yes | Yes |
| `grok-4` | Grok 4 | 1M | 128K | Yes | Yes |
| `grok-4-fast` | Grok 4 Fast | 1M | 128K | Yes | Yes |
| `grok-4.1` | Grok 4.1 | 1M | 128K | Yes | Yes |
| `grok-4.2` | Grok 4.2 | 1M | 128K | Yes | Yes |
| `grok-4.20` | Grok 4.20 | 1M | 128K | Yes | Yes |
| `grok-4.3` | Grok 4.3 | 1M | 128K | Yes | Yes |
| `grok-4.5` | Grok 4.5 | 1M | 128K | Yes | Yes |
| `grok-4.6` | Grok 4.6 | 1M | 128K | Yes | Yes |
| `grok-4.7` | Grok 4.7 | 1M | 128K | Yes | Yes |
| `kimi-k3.1-pro` | Kimi K3.1 Pro | 1M | 128K | Yes | Yes |
