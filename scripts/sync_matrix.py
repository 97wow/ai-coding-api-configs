#!/usr/bin/env python3
"""
Daily auto-sync script for 97wow/ai-coding-api-configs.
Fetches live model catalog & endpoint health from https://llmapi.pro/v1/models
and https://llmapi.pro/llms.txt (zero external dependencies), then updates:
  - MODELS_MATRIX.md (full 54+ model spec & protocol matrix)
  - README.md (between <!-- AUTO-SYNC:START --> and <!-- AUTO-SYNC:END -->)
  - README_CN.md (between <!-- AUTO-SYNC:START --> and <!-- AUTO-SYNC:END -->)

Safety guardrails:
  - Aborts without modifying files if /v1/models returns < 20 models or fails.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_URL = "https://llmapi.pro/v1/models"
LLMS_TXT_URL = "https://llmapi.pro/llms.txt"
UA = "ai-coding-api-configs-sync/1.0 (+https://github.com/97wow/ai-coding-api-configs)"


def fetch(url: str, timeout: int = 20) -> tuple[int, int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/plain,*/*"})
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read()
        elapsed_ms = int((time.monotonic() - t0) * 1000)
        return resp.status, elapsed_ms, body


def classify_family(model_id: str) -> str:
    mid = model_id.lower()
    if mid.startswith("claude"):
        return "Anthropic Claude"
    if mid.startswith("gpt") or mid.startswith("o1") or mid.startswith("o3") or mid.startswith("o4") or "codex" in mid:
        return "OpenAI GPT"
    if mid.startswith("gemini"):
        return "Google Gemini"
    if mid.startswith("deepseek"):
        return "DeepSeek"
    if mid.startswith("qwen"):
        return "Qwen"
    return "Other"


def protocol_for(family: str) -> str:
    if family == "Anthropic Claude":
        return "Anthropic `/v1/messages` + OpenAI `/v1/chat/completions`"
    if family == "OpenAI GPT":
        return "OpenAI `/v1/responses` + `/v1/chat/completions`"
    if family == "Google Gemini":
        return "OpenAI `/v1/chat/completions` + Gemini native"
    return "OpenAI `/v1/chat/completions`"


def fmt_tokens(n: int | None) -> str:
    if not n:
        return "—"
    if n >= 1_000_000:
        val = n / 1_000_000
        return f"{val:.1f}M" if val % 1 else f"{int(val)}M"
    if n >= 1_000:
        return f"{n // 1000}K"
    return str(n)


def replace_block(path: str, block: str) -> None:
    start_marker = "<!-- AUTO-SYNC:START -->"
    end_marker = "<!-- AUTO-SYNC:END -->"
    with open(path, encoding="utf-8") as f:
        text = f.read()
    pattern = re.compile(re.escape(start_marker) + r".*?" + re.escape(end_marker), re.S)
    replacement = f"{start_marker}\n{block.strip()}\n{end_marker}"
    if pattern.search(text):
        new_text = pattern.sub(lambda _: replacement, text, count=1)
    else:
        new_text = text.rstrip() + "\n\n" + replacement + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(new_text)


def main() -> int:
    try:
        m_status, m_ms, m_body = fetch(MODELS_URL)
        payload = json.loads(m_body.decode("utf-8"))
        models = payload.get("data", [])
    except Exception as e:
        print(f"[ERROR] Failed to fetch {MODELS_URL}: {e}", file=sys.stderr)
        return 1

    if m_status != 200 or not isinstance(models, list) or len(models) < 20:
        print(f"[GUARD] Aborting update: status={m_status}, model_count={len(models) if isinstance(models, list) else 'invalid'}", file=sys.stderr)
        return 1

    llms_ok = False
    llms_ms = 0
    try:
        l_status, llms_ms, l_body = fetch(LLMS_TXT_URL)
        llms_ok = l_status == 200 and len(l_body) > 500
    except Exception:
        llms_ok = False

    today_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    family_order = ["Anthropic Claude", "OpenAI GPT", "Google Gemini", "DeepSeek", "Qwen", "Other"]
    grouped: dict[str, list[dict]] = {fam: [] for fam in family_order}
    for m in sorted(models, key=lambda x: str(x.get("id", ""))):
        fam = classify_family(str(m.get("id", "")))
        grouped[fam].append(m)

    # 1. Generate MODELS_MATRIX.md
    lines = [
        f"# Live Multi-Model Catalog & Protocol Matrix ({len(models)} Models)",
        "",
        f"> **Auto-verified on {today_utc} (UTC)** against live [`https://llmapi.pro/v1/models`](https://llmapi.pro/v1/models) (`HTTP {m_status}`, `{m_ms}ms`) and [`llms.txt`](https://llmapi.pro/llms.txt) (`{'200 OK' if llms_ok else 'checked'}`).",
        ">",
        "> For CLI setup snippets (`Claude Code`, `Codex CLI`, `Cursor`, `Cline`, `Roo Code`), see [README.md](./README.md) or [中文说明 README_CN.md](./README_CN.md).",
        "",
        "## Family Summary (模型家族汇总)",
        "",
        "| Model Family | Live Count | Recommended Protocol / Base URL | Sample IDs |",
        "| :--- | :---: | :--- | :--- |",
    ]
    for fam in family_order:
        items = grouped[fam]
        if not items:
            continue
        samples = ", ".join(f"`{x['id']}`" for x in items[:4])
        lines.append(f"| **{fam}** | {len(items)} | {protocol_for(fam)} | {samples} |")

    lines.extend(["", "## Full Live Model Specification Table", ""])
    for fam in family_order:
        items = grouped[fam]
        if not items:
            continue
        lines.extend([
            f"### {fam} ({len(items)})",
            "",
            "| Model ID | Display Name | Context Window | Max Output | Vision | Thinking |",
            "| :--- | :--- | :---: | :---: | :---: | :---: |",
        ])
        for x in items:
            caps = x.get("capabilities") or {}
            vision = "Yes" if (caps.get("image_input") or {}).get("supported") else "—"
            thinking = "Yes" if (caps.get("thinking") or {}).get("supported") else "—"
            lines.append(
                f"| `{x.get('id', '')}` | {x.get('display_name') or x.get('id', '')} | "
                f"{fmt_tokens(x.get('max_input_tokens'))} | {fmt_tokens(x.get('max_tokens'))} | {vision} | {thinking} |"
            )
        lines.append("")

    with open(os.path.join(ROOT, "MODELS_MATRIX.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip() + "\n")

    # 2. Build compact EN auto-sync block for README.md
    en_rows = []
    for fam in family_order:
        items = grouped[fam]
        if not items:
            continue
        samples = ", ".join(f"`{x['id']}`" for x in items[:3])
        en_rows.append(f"| **{fam}** | {len(items)} | {protocol_for(fam)} | {samples} |")

    en_block = "\n".join([
        f"## Live Model Catalog Snapshot (Auto-Synced Daily · `{today_utc}`)",
        "",
        f"- **Live Models Verified**: **`{len(models)}`** via [`GET /v1/models`](https://llmapi.pro/v1/models) (`HTTP {m_status}`, `{m_ms}ms`) · [`/llms.txt`](https://llmapi.pro/llms.txt) (`{'200 OK' if llms_ok else 'checked'}`)",
        "- **Full Spec Matrix**: See [**`MODELS_MATRIX.md`**](./MODELS_MATRIX.md) · [**中文配置指南 `README_CN.md`**](./README_CN.md)",
        "- **3-Second Endpoint Doctor CLI**: [`97wow/claude-code-relay-doctor`](https://github.com/97wow/claude-code-relay-doctor)",
        "",
        "| Model Family | Live Count | Protocol Compatibility | Representative Model IDs |",
        "| :--- | :---: | :--- | :--- |",
        *en_rows,
    ])
    replace_block(os.path.join(ROOT, "README.md"), en_block)

    # 3. Build compact ZH auto-sync block for README_CN.md
    zh_rows = []
    for fam in family_order:
        items = grouped[fam]
        if not items:
            continue
        samples = ", ".join(f"`{x['id']}`" for x in items[:3])
        zh_rows.append(f"| **{fam}** | {len(items)} | {protocol_for(fam)} | {samples} |")

    zh_block = "\n".join([
        f"## 实时模型目录快照（每日自动同步 · `{today_utc}`）",
        "",
        f"- **在线模型实测数**：**`{len(models)}`**（来源：[`GET /v1/models`](https://llmapi.pro/v1/models)，`HTTP {m_status}`，`{m_ms}ms`）",
        "- **完整 54+ 模型参数与协议矩阵**：查看 [**`MODELS_MATRIX.md`**](./MODELS_MATRIX.md) · [**English `README.md`**](./README.md)",
        "- **3 秒端点诊断 CLI**：[`97wow/claude-code-relay-doctor`](https://github.com/97wow/claude-code-relay-doctor)",
        "",
        "| 模型家族 | 在线数量 | 兼容协议 | 代表模型 ID |",
        "| :--- | :---: | :--- | :--- |",
        *zh_rows,
    ])
    replace_block(os.path.join(ROOT, "README_CN.md"), zh_block)

    print(f"[OK] Synced {len(models)} models ({m_ms}ms) on {today_utc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
