# AGENTS.md — fullstack-security-audit

本 repo 為 `SanHsien/fullstack-security-audit`（純 Python 標準函式庫，MIT 授權），提供全端商業網站上線前資安與架構自檢 CLI。

## 開發原則

- 專案指令檔僅維護本檔，不新增 `CLAUDE.md` 或 `GEMINI.md`。
- 核心稽核器 `tools/audit_fullstack_security.py` 維持零第三方依賴（Python 3.11+ stdlib）。
- 涉及安全判定的修改須保留「應該放行」與「應該擋下／繞過變體」雙向測試；禁止吞例外或放寬門檻。
- 所有推送與 PR 僅指向 `SanHsien/fullstack-security-audit`。

## 驗證指令

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python -m ruff check tools tests
```
