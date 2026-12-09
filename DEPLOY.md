# GitHub Pages 部署與驗收

1. 在 VS Code 開啟解壓後的 OS-Simulator-Project-v4，直接用瀏覽器開啟 index.html。逐一載入兩組預設案例，操作上一步、下一步、播放、重設、模式切換及返回首頁。測試自訂輸入與錯誤輸入；在 README 補記本人實際結果與修改。
2. 安裝 Git（若尚未安裝），在 GitHub 建立空白 Public Repository：OS-Simulator-Project-v4。不要自動建立 README，避免初始歷史衝突。以下命令在專案資料夾的 PowerShell 執行，若已有 Git repository，先檢查狀態。

```powershell
git init
git branch -M main
git add index.html style.css core.js theme.js
git commit -m "Create OS lab and simulation core"
git add task1 task2 task3 learn extra advanced
git commit -m "Implement three interactive OS simulators"
git add README.md DEPLOY.md CHANGE_HISTORY.md CHAPTER_GUIDE.md tests tools OS-Lab-Offline.html
git commit -m "Add tests and project documentation"
git remote add origin https://github.com/YOUR_USERNAME/OS-Simulator-Project-v4.git
git push -u origin main
```

上述為首次匯入的分階段提交，後續請依自己實際測試與修改繼續提交。若 Git 要求設定身分，使用自己的 GitHub noreply email，避免公開個資。

3. Repository Settings → Pages → Build and deployment → Deploy from a branch → main / (root) → Save。確認實際 Pages URL 並更新 README，commit/push。
4. 使用線上網址檢查三個入口、操作及返回首頁。檢查 README 包含本人實際驗證與 AI 說明，GitHub 至少三次 commit。
5. TronClass 繳交兩個檔案：一個 txt（只放實際 Repository URL），一個完整 ZIP（GitHub Code → Download ZIP）。不用另外繳 Word、PDF 或影片。截止：2027-01-06 24:00（教師 PDF 的「晚上12:00」）。

## 本機開啟失敗的備用方法

- ZIP 先「解壓縮全部」，在檔案總管開啟最外層 index.html。不要直接從壓縮檔內開啟。
- 若路徑仍有問題，單獨下載 OS-Lab-Offline.html 後用 Edge 或 Chrome 開啟。此檔內含全部頁面、CSS、JS。
- 或 VS Code 開啟資料夾，PowerShell 輸入 `python -m http.server 8000`，瀏覽器開 http://localhost:8000/ 。
- 修改多頁版後，可執行 `python tools/build_offline.py` 同步更新單檔版。

## 操作驗收流程

1. CPU：測資 A，比較 FCFS/SJF/RR/SRTF；RR 設 q=2，逐步觀察 Ready Queue；測資 B 檢查 Idle。
2. 同步：無鎖模式依序 T1,T2,T1,T2,T1,T2，結果 1；Mutex 重設後讓 T1 先 LOAD，再讓 T2 嘗試 LOAD，觀察等待，完成結果 2。
3. 頁面：測資 A、3 Frames，比較 FIFO=7、LRU=6；Belady 案例比較 3/4 Frames 的 FIFO=9/10。
4. 延伸：空 buffer 消費、滿 buffer 生產；Banker 安全/不安全案例；Paging 位址 2500、3072、4096。
5. 學習中心：逐章開啟例題與問答，確認每章對應實驗連結。
6. 確認首頁、返回首頁、深淺模式、自訂資料與手機版；把本人結果記錄於 README。
