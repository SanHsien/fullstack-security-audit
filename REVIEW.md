# REVIEW.md

## 2026-12-30 獨立建倉與初次深度覆核

- **來源**：自 `SanHsien/ai-inbox` 獨立建立（`MIT` 授權，保留原 repo 副本以相容歷史筆記連結）。
- **已發現並修復項目**：
  - **[Medium] 讀檔失敗時靜默略過（`tools/audit_fullstack_security.py`）**：`check_client_components()` 與 `check_sql_rls()` 原以 `except Exception: continue` 吞掉讀取錯誤，可能導致權限或 I/O 異常時漏報。改為僅捕捉 `OSError` 並明確回報「未完成稽核」（fail-closed）。
    - 狀態：**Fixed in `d82d347` (`2026-12-30`)**
  - **[Low] `ruff` 靜態檢查 14 項告警（`tools/audit_fullstack_security.py`、`tests/test_audit_fullstack_security.py`）**：修正 `I001` import 排序、`PLW1510`（`subprocess.run(..., check=False)`）、`FURB188`（`removeprefix`）、`RUF012`（`frozenset`）、`TRY004`（型別檢查改拋 `TypeError`）與上述 `S112`/`BLE001`。
    - 狀態：**Fixed in `d82d347` (`2026-12-30`)**
  - **[Low] 跨倉庫失效相對連結（`docs/blackbox-defense-verification-spec.md`、`docs/production-smoke-security-checklist.md`）**：獨立後原本指向 `ai-inbox` 的相對連結失效（`check_links.py` 攔截 4 處）；全數改為完整 GitHub URL。
    - 狀態：**Fixed in `d82d347` (`2026-12-30`)**

### 已知邊界

- **CodeQL Alert #1/#2（`py/clear-text-logging-sensitive-data`）已核實為誤報（`dismissed: false positive`）**：`main()` 第 456、469 行輸出 `report` JSON 與 `issue` 訊息；逐一核查全部 5 支 `check_*()` 的 `issues.append()`，僅寫入檔名、行號、規則描述與常數環境變數／設定鍵名，絕不包含真實金鑰值或帳密。
- 本工具為靜態規則檢查，未命中不代表完整安全保證；動態授權驗證須另行於自有隔離環境執行。
- `check_wrangler_config()` 依賴系統安裝的 `git`（執行 `git check-ignore`）；缺少 `git` 或非 git 工作樹時會誠實回報「無法確認」。

### 驗證紀錄（`2026-12-30`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：`43` 項單元與契約測試全過、`check_links.py` `17` 份文件 `0` 缺檔、`--help` smoke test 通過。
- `python -m ruff check tools tests`：`All checks passed!`
- `cp1252` 模擬（`PYTHONIOENCODING=cp1252`、`PYTHONUTF8=0`）：`audit_fullstack_security.py --target .` exit `0`（`[PASS] 所選靜態規則未命中；不代表完整安全保證。`）。
