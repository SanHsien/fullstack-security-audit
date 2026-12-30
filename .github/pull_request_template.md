## 變更

簡述問題、修正與可觀察結果。

## 驗證

- [ ] `pwsh -NoProfile -File tools/dev_check.ps1`
- [ ] `python -m ruff check tools tests`
- [ ] 安全規則異動已附正向放行與負向攔截（繞過變體）測試
- [ ] 無真實金鑰、Token 或憑證
