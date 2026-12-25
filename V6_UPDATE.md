# V6 更新與驗證

- 十個主頁面頂部提供「啟動封面」，封面覆蓋目前頁面，按「進入系統」可回到原頁面與未送出的輸入；選擇模組可直接前往該模組。
- 統一頂部導覽的封面入口、目前頁面標記、按鈕與互動細節。
- 各實驗頁加入一次性進場動畫；單檔切換加入淡入效果。支援瀏覽器減少動態設定；支援的瀏覽器可使用跨頁轉場。
- 不新增持續運作的粒子動畫；效果使用有限時間的 CSS 動畫。
- 已執行核心測試：test.js 20、extra-test.js 9、advanced-test.js 17、v5-test.js 16、live-test.js 8，合計 70 項通過。檢查十個頁面封面入口及所有本機資源連結，均通過。
- 本次瀏覽器點擊測試尚未執行成功：環境提供的 /usr/bin/chromium 缺少實際執行檔。不能視為 Windows、手機或 GitHub Pages 的驗收結果。可於有 Python Playwright 與 Chromium 的環境設定 CHROMIUM_PATH 後執行 tests/browser-v6.py。
- 核心計算及既有教學內容沿用 V5.5；本次沒有全面重寫十章教材或重新設計每個實驗介面。
- 執行 python3 tools/build_offline.py 可重新產生 OS-Lab-Offline.html。
