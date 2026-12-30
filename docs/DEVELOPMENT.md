# DEVELOPMENT

## 本機環境

- Windows 11 原生環境，Python 3.11+（零第三方執行期依賴）。
- 開發檢查可另裝 `ruff` 進行靜態檢查。

## 驗證指令

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python -m ruff check tools tests
```

## CI 對照

- `ci.yml`：於 `windows-latest`（Python 3.11 / 3.12，未設 `PYTHONUTF8` 以抓出 `cp1252` 編碼問題）執行單元測試、連結檢查與 CLI smoke test。
- `codeql.yml`：每週與每次 push 分析 `python` 與 `actions`。
