# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-30` 自 `SanHsien/ai-inbox` 獨立建立 `SanHsien/fullstack-security-audit`（MIT），完成 43 項單元與契約測試、Windows CI、CodeQL、Dependabot 與 `REVIEW.md` 覆核。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 補齊 SARIF 輸出選項 | 需將結果直接上傳 GitHub Code Scanning | 新增 `--sarif` 與雙向測試並通過 `dev_check.ps1` | 維護者 | `tools/audit_fullstack_security.py` |
| 檢查 `NEXT_PUBLIC_*` 誤放後端金鑰 | 實際導入 Next.js 專案稽核時 | 補正向放行與負向攔截測試 | 維護者 | `tests/test_audit_fullstack_security.py` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 加入第三方套件依賴 | 核心 CLI 需維持零依賴、可離線於 Windows 11 執行 | 確認標準庫無法處理之解析格式時 |

## 維護方式

自有 repo，直推 `main`。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1` 與 `python -m ruff check tools tests`。
