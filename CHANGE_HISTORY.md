# V2.0 變更歷史

保留原始三模組與所有必備演算法；新增 SRTF、OPT、統計、敏感度分析和動態 UI，以提高教學價值。原有 16 項測試及新增 4 項測試均通過。三個內嵌 JavaScript 語法檢查通過。Chromium 的 file URL 與 localhost URL 皆出現 ERR_BLOCKED_BY_ADMINISTRATOR，故未能驗證瀏覽器操作或截圖。GitHub 發布、本人操作驗證及 Commit 紀錄尚待完成。

## V3
- 保留 V2 三項模擬器與核心 API；新增 10 章學習中心、40 個細部主題、10 個例題及問答、三項手算操作教學。
- 新增有限緩衝區、Banker safety、Paging translation，並新增對應 9 項測試。
- 新增自包含 HTML 及可重現產生器，避免相對路徑遺失；首頁新增學習中心與延伸實驗入口，改善入場動畫。
- 核心回歸 20/20、新增 9/9，單檔 HTML 的 Chromium 內容載入互動測試 9 組通過。直接 file:// 導航仍被測試環境政策阻擋。
- 未完成：本人實際驗收、GitHub 上傳、Commit、Pages 發布。

## V4.0
- 保留 V3 核心三項及三項延伸實驗，新增六項進階實驗，核心放在 advanced/core.js。
- 新增 43 個深入主題及搜尋，保留原有教學；原因：加強理論與手算過程。
- 更新首頁、離線建置、README、部署指令及測試。修正舊瀏覽器測試選擇器因多個 details 發生 strict mode violation 的問題。
- 驗證：原 20+9 核心測試及新增 17 項均通過；原 9 個與新增 7 個瀏覽器 PASS 記錄。證據見 tests/*results.txt。
- 限制：所有實驗為教學抽象模型；未驗證真實 OS、多頁 file:// 及 GitHub Pages、使用者電腦；章節補充不是 全部講義逐頁翻譯。
