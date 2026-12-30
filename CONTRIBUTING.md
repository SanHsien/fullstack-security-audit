# Contributing

本專案為單一維護者倉庫（`SanHsien/fullstack-security-audit`）。

- 變更前請先執行 `pwsh -NoProfile -File tools/dev_check.ps1` 與 `python -m ruff check tools tests`。
- 安全檢測規則變更必須同時附帶正向放行與負向攔截（繞過變體）測試。
- 安全漏洞請透過 Security Advisories 私下回報，勿開公開 Issue。
