# AI 编程工具 API 接入配置与排障速查（`Claude Code` · `Codex CLI` · `Cursor` · `Cline` · `Roo Code` · `Antigravity`）

[English](./README.md) · [完整实时模型矩阵 `MODELS_MATRIX.md`](./MODELS_MATRIX.md) · [在线交互式配置工具](https://llmapi.pro/tools/api-setup) · [套餐与定价](https://llmapi.pro/plans)

本仓库提供主流 AI 编程客户端接入统一多模型网关（如 [**llmapi.pro**](https://llmapi.pro)）的开箱即用配置模板、每日自动验证的在线模型清单，以及高频 `401 / 403 / 404 / 429` 报错排查表。

---

<!-- AUTO-SYNC:START -->
## 实时模型目录快照（每日自动同步 · `2026-12-29`）

- **在线模型实测数**：**`54`**（来源：[`GET /v1/models`](https://llmapi.pro/v1/models)，`HTTP 200`，`1076ms`）
- **完整 54+ 模型参数与协议矩阵**：查看 [**`MODELS_MATRIX.md`**](./MODELS_MATRIX.md) · [**English `README.md`**](./README.md)
- **3 秒端点诊断 CLI**：[`97wow/claude-code-relay-doctor`](https://github.com/97wow/claude-code-relay-doctor)

| 模型家族 | 在线数量 | 兼容协议 | 代表模型 ID |
| :--- | :---: | :--- | :--- |
| **Anthropic Claude** | 14 | Anthropic `/v1/messages` + OpenAI `/v1/chat/completions` | `claude-fable-5`, `claude-fable-5-1`, `claude-fable-5-2` |
| **OpenAI GPT** | 15 | OpenAI `/v1/responses` + `/v1/chat/completions` | `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.5` |
| **Google Gemini** | 11 | OpenAI `/v1/chat/completions` + Gemini native | `gemini-3.1-flash-lite`, `gemini-3.1-pro-preview`, `gemini-3.5-flash` |
| **DeepSeek** | 2 | OpenAI `/v1/chat/completions` | `deepseek-v4.1-flash`, `deepseek-v4.1-flash-1214` |
| **Qwen** | 1 | OpenAI `/v1/chat/completions` | `qwen3.8-max` |
| **Other** | 11 | OpenAI `/v1/chat/completions` | `grok-3`, `grok-4`, `grok-4-fast` |
<!-- AUTO-SYNC:END -->

---

## 1. 一张表避开 80% 的首次配置报错（Base URL 协议对照）

| 客户端 / 工具 | 使用协议 | Base URL 写法 | 客户端实际请求路径 | 避坑提示 |
| :--- | :--- | :--- | :--- | :--- |
| **Claude Code** | Anthropic Messages | `https://llmapi.pro`（**不要加 `/v1`**） | `/v1/messages` | 多拼 `/v1` 会导致 `/v1/v1/messages` 404 |
| **Codex CLI** | OpenAI Responses | `https://llmapi.pro/v1` | `/v1/responses` | 需在 `~/.codex/config.toml` 配置 `wire_api = "responses"` |
| **Cursor / Cline / Roo Code** | OpenAI 兼容 / Anthropic | `https://llmapi.pro/v1` 或 `https://llmapi.pro` | `/v1/chat/completions` 或 `/v1/messages` | 按所选协议模式匹配是否带 `/v1` |
| **Cherry Studio / OpenCode** | 多协议兼容 | `https://llmapi.pro` / `https://llmapi.pro/v1` | 自动匹配 | 支持 Prompt Caching 与流式 SSE |

## 2. 最小环境变量配置

```bash
# Claude Code（Anthropic 协议 —— 不要加 /v1）
export ANTHROPIC_BASE_URL="https://llmapi.pro"
export ANTHROPIC_AUTH_TOKEN="sk-your-key-here"
claude

# Codex CLI / OpenAI 兼容客户端（需要加 /v1）
export OPENAI_BASE_URL="https://llmapi.pro/v1"
export OPENAI_API_KEY="sk-your-key-here"
```

## 3. 常见报错与精准修复

| 报错码 | 常见根因 | 解决方案 |
| :--- | :--- | :--- |
| **`401 Unauthorized`** | 混用订阅 Key 与按量 Key，或误填 `ANTHROPIC_API_KEY` | Claude Code 使用 `ANTHROPIC_AUTH_TOKEN`，确认 Key 与计费模式一致 |
| **`404 Not Found`** | `ANTHROPIC_BASE_URL` 末尾多写了 `/v1` | 去掉 `/v1`，并先用 `curl https://llmapi.pro/v1/models` 核对精确模型 ID |
| **`429 Too Many Requests`** | 触发 5 小时/周滑动窗口，或高频调用 3× 旗舰模型 | 日常改代码切 1× 标准模型（如 `claude-sonnet-5-6` / `gpt-6.2-sol`），复杂架构再用 3× 旗舰模型 |
| **`503` / `socket closed`** | 本地代理断开长思考 SSE 流 | 绕过冲突代理，或用 [`claude-code-relay-doctor`](https://github.com/97wow/claude-code-relay-doctor) 3 秒定位 |

## 4. 相关开源与文档资源

- 完整官方文档：[`llmapi.pro/docs/claude-code`](https://llmapi.pro/docs/claude-code) · [`llmapi.pro/docs/antigravity`](https://llmapi.pro/docs/antigravity)
- 开源 3 秒诊断 CLI：[`97wow/claude-code-relay-doctor`](https://github.com/97wow/claude-code-relay-doctor)
- 中文 Claude Code 资源导航：[`llmapi-pro/awesome-claude-code-china`](https://github.com/llmapi-pro/awesome-claude-code-china)
- 公开机器可读参数摘要：[`llmapi.pro/llms.txt`](https://llmapi.pro/llms.txt)
