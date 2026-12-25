# Operating System Lab：作業系統互動模擬器

本專題以互動式網頁呈現 CPU 排程、程序同步與頁面置換，搭配逐步狀態、圖解及題庫，協助理解作業系統原理。專案使用 HTML、CSS 與 JavaScript，開啟後不需要後端。

- Repository：[OS-Simulator-Project](https://github.com/roderick-hsieh-rkhh/OS-Simulator-Project)
- GitHub Pages：[OS Lab 線上首頁](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/)（預期網址；是否為最新版本及可正常使用，須在發布後實際確認）

## 操作方式與功能

1. 開啟首頁 `index.html`，選擇「核心實驗」後進入各模擬器；或直接開啟以下頁面。整個資料夾需保留原本的子資料夾與檔案。
2. **CPU Scheduling**（`task1/index.html`）：每行輸入 Arrival Time、Burst Time，選 FCFS、非搶先 SJF、RR 或 SRTF；RR 可調整 Quantum。顯示 Gantt Chart、Ready Queue、等待時間與演算法比較。
3. **Process Synchronization**（`task2/index.html`）：選無鎖或 Mutex，控制兩個 Thread 的 LOAD、ADD、STORE；觀察共享 counter、各 Thread 的 local 值、鎖及等待佇列。
4. **Page Replacement**（`task3/index.html`）：輸入頁面序列、Frame 數量，選 FIFO、LRU、Clock 或 OPT；查看每一步的 Frame、Hit／Fault 與置換原因。
5. 單檔版 `OS-Lab-Offline.html` 可獨立離線開啟；其餘資料夾提供十章學習、題庫及延伸實驗。

## 創意設計

- CPU 排程與頁面置換的逐步播放、狀態追蹤與結果比較，將抽象演算法變成可觀察的過程。
- 程序同步可一鍵重現 Lost Update，也可與 Mutex 結果對照，顯示臨界區和等待情形。
- 三個主要模擬器附程式碼動畫及狀態快照；十章學習中心提供搜尋、圖解與自我測驗。
- 同時提供多頁網站與單檔離線版。程式碼高亮是教學用步驟呈現，並非通用逐行除錯器。

## 測試紀錄

下表的「實際」是以專案 JavaScript 核心函式執行的結果；平均等待時間四捨五入至小數點後兩位。詳細輸出見 `tests/v11-lecture-fixes-results.txt`。

| 任務 | 輸入及條件 | 預期 | 核心測試實際 |
|---|---|---|---|
| CPU A | (Arrival, Burst) = (0,5)、(1,3)、(2,1)；RR q=2 | FCFS／SJF／RR 平均等待 3.33／2.67／3.33 | 3.33／2.67／3.33 |
| CPU B | (2,4)、(2,2)、(9,1)；RR q=2 | FCFS／SJF／RR 平均等待 1.33／0.67／1.33 | 1.33／0.67／1.33 |
| 同步 A | 無鎖，T1、T2 交替各執行 LOAD、ADD、STORE | counter = 1，出現 Lost Update | 1 |
| 同步 B | Mutex，T1 取得鎖，T2 等待，兩者完成 | counter = 2 | 2 |
| 頁面 A | 1 2 3 1 4 1 2 5，3 Frames | FIFO／LRU Fault = 7／6 | 7／6 |
| 頁面 B | 7 0 1 2 0 3 0 4 2 3 0 3 2，3 Frames | FIFO／LRU Fault = 10／9 | 10／9 |

重跑：在專案根目錄執行 `python tests/run-lecture-regressions.py`（需要 Python 3 與 Node.js）。15 組自動化測試包含核心計算、資源、模擬 DOM 與路由；其中排程及置換各有 2,400 組資料與參考模型比較。模擬測試不等於真實瀏覽器驗收。

**本人操作紀錄：**先前的「講義修正版」單檔由使用者回報可開啟十章、搜尋 SMT／ASID、操作題庫 07-2／08-2，且 CPU A、Lost Update／Mutex、頁面 A 的結果符合上述預期。後來使用者發現多頁首頁封面排版異常，已補上遺漏的 `boot-cover.css`。本繳交版本重新通過自動化測試，但修正後的實際瀏覽器畫面及 GitHub Pages 線上版本尚未驗收；發布後仍須由本人確認並補記。

## AI 使用與參考來源

- 使用 ChatGPT／Codex 協助規劃、編寫與修改網頁、教材及測試；AI 執行程式與資料檢查。使用者提供題目、講義、要求及上述實機回報；不將 AI 測試冒稱本人操作。
- 課程教師提供《OS 彈性學習 GitHub 創意模擬器》作業規格，以及作業系統 Ch01–Ch10 講義；專案中的說明依主題整理並加入補充例題，未附原始講義 PDF。
- 作業提供的參考作品：[NITK OS Simulator](https://rvbilimagga.github.io/OS-simulator-v2/)。既有專案紀錄表示未直接複製其完整程式；引用與實際使用情況應由作者在發布前再確認。

## 限制與發布

同步、排程及記憶體功能為簡化教學模型，並非真實作業系統核心。修改後可用 `python tools/build_offline.py` 重建單檔。GitHub Pages、提交紀錄與 TronClass 實際繳交狀態請參照 `DEPLOY.md` 檢查；此資料夾不代表已經上傳或發布。


## GitHub Pages 線上測試更新（2026-12-25）

本段更新前文「線上版本尚未驗收」的狀態：Codex 已在瀏覽器操作已發布的 GitHub Pages，以下為 AI 實際操作紀錄，並非冒稱由本人操作。

- 封面及進入功能控制台正常；Ch01–Ch10 頁面可開啟，SMT、ASID 搜尋分別連到 Ch05、Ch09。
- CPU 排程：FCFS 測資 A 平均 Waiting 3.33、測資 B 1.33；另以 (0,4)、(1,2)、(2,1) 測試 FCFS、RR（q=1），並測試無效輸入與小步控制。
- 程序同步：Lost Update counter=1；Mutex counter=2。手動執行 Thread 指令、歷史回看及自動逐步實驗可操作。
- 頁面置換：測資 A、3 frames 時 FIFO fault=7、LRU fault=6；自訂 1 2 1 3 1、2 frames、LRU 得 fault=3、hit=2；0 frames 顯示輸入錯誤。
- 題庫：逐題作答 30 題顯示 30/30，並測試章節篩選、重新作答與錯誤回饋。這些是所列案例，不代表所有輸入及控制均已窮舉。

教授要求作者自行測試；作者應依作業要求自行操作並核對結果。
