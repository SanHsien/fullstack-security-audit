# Fullstack Security Audit

繁體中文 | [English](README.en.md)

純 Python 標準函式庫的全端商業網站上線前資安與架構自檢 CLI，零外部依賴、可離線執行，支援 Windows 11 原生環境。

## 檢查範圍

1. **`.gitignore` 敏感檔防護**：依 Git 規則順序（含否定規則 `!`、前導 `/`、`**/` 與 UTF-8 BOM）驗證 `.env` 與 `.env.local` 是否真正被忽略。
2. **`.env.example` 金鑰洩漏掃描**：偵測 Stripe、Supabase、GitHub、AWS、Anthropic、OpenAI、Slack、Google OAuth Token 與 PEM 私鑰區塊。
3. **Client Components 越界引用**：掃描 `"use client"` 檔案（`.js/.jsx/.ts/.tsx/.mjs/.cjs/.mts/.cts`）是否誤引後端專用密鑰。
4. **SQL Migration RLS 稽核**：檢查新建資料表是否皆啟用 `ENABLE ROW LEVEL SECURITY`。
5. **Cloudflare Wrangler 與 `.dev.vars` 防護**：解析 JSON/JSONC/TOML（含子目錄），偵測明文機密、內嵌帳密 URL，並以 `git check-ignore` 驗證 `.dev.vars*` 不會被提交。

## 快速使用

```powershell
# 掃描目標專案
python tools/audit_fullstack_security.py --target C:\path\to\project

# 輸出 JSON 報告
python tools/audit_fullstack_security.py --target C:\path\to\project --json
```

## 開發與驗證

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python -m ruff check tools tests
```

## 附帶規範文件

- [`docs/production-smoke-security-checklist.md`](docs/production-smoke-security-checklist.md)：上線前 QA 與資安稽核檢核表
- [`docs/blackbox-defense-verification-spec.md`](docs/blackbox-defense-verification-spec.md)：自有環境黑箱防禦驗證規格
- [`templates/fullstack-website-builder-skill.md`](templates/fullstack-website-builder-skill.md)：全端建站 Agent Skill 範本
- [`REVIEW.md`](REVIEW.md)：最新覆核紀錄與已知邊界

## 授權與致謝

本專案自 `SanHsien/ai-inbox` 獨立建立，採 [MIT License](LICENSE)。檢核項目脈絡與致謝見 [`NOTICE.md`](NOTICE.md)。
