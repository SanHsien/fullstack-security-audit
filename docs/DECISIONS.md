# DECISIONS

## 2026-12-30 自 `ai-inbox` 獨立建立倉庫

- **決定**：將 `tools/audit_fullstack_security.py`、`tests/test_audit_fullstack_security.py` 及三份對應規範／範本獨立至 `SanHsien/fullstack-security-audit`（MIT）。
- **理由**：此工具為純 Python 標準函式庫、零外部依賴、已有 41 項雙向安全測試，獨立後便於單獨引用與接入 CI。
- **相容性**：原 `SanHsien/ai-inbox` 保留副本以維持歷史筆記連結有效，後續功能於本倉庫演進。

## 2026-12-30：減少不必要的 Actions 執行

維護者有 fork 因為推送時執行太多流程而被 GitHub 停用 Actions。本 repo 比照改為：只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL。PR、排程與手動執行不變，所以必過檢查不受影響。維護紀錄的連結由推送前的本機檢查把關。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
