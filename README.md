Operating System Lab V4 — 作業系統互動實驗室
GitHub Pages 網址：https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/

GitHub Repository 網址：https://github.com/roderick-hsieh-rkhh/OS-Simulator-Project

本專題使用原生 HTML、CSS、JavaScript，透過互動模擬理解 CPU 排程、程序同步、頁面置換。不需要後端或第三方函式庫。
V4 完整版
可直接開啟 index.html（多頁版），若本機檔案路徑不便，開啟 OS-Lab-Offline.html（單一自包含 HTML，不需要其他檔案）。單檔版有頂部導航，切換頁面會重新初始化實驗，且瀏覽器隔離可能使主題偏好不持久。

新增 Ch01–Ch10 學習中心（learn/index.html、CHAPTER_GUIDE.md），每章含核心概念、四個細部主題、例題與自我檢測。Task 1–3 各附手算操作教學。新增延伸實驗 extra/index.html：有限緩衝區、Banker 安全性、Paging 位址轉譯。這些都是教學模型，非真實 OS 內核。
Task 1 CPU Scheduling
輸入每行 Arrival Time, Burst Time，選擇 FCFS、非搶先 SJF、RR 或 SRTF，設定 Time Quantum，按執行。顯示 Gantt Chart、Completion、Turnaround、Waiting Time 與平均值。創意：逐區段播放、Ready Queue、四種演算法並列比較。相同抵達時間依輸入順序；SJF 同長度依抵達與輸入順序；RR 在時間片結束時先加入已抵達程序，再將未完成程序排至尾端。Waiting = Completion - Arrival - Burst。
Task 2 Process Synchronization
選擇無鎖或 Mutex，按 Thread 1 / 2 的下一指令，逐步執行 LOAD、ADD、STORE。顯示共享 counter、各自 local、鎖持有者、等待佇列、執行紀錄。創意：一鍵重現 Lost Update 與 Mutex 對照實驗。Mutex 保護整個臨界區，等待者依 FIFO 取得鎖。本作品為單執行緒 JavaScript 的教學模型，而非真正 OS 執行緒。
Task 3 Page Replacement
輸入頁面序列與 Frame 數量，選擇 FIFO、LRU、Clock 或 OPT，按執行。顯示每次 Frame、Hit/Fault、總數及置換原因。創意：Clock 的 reference bit 與 hand、逐步播放、四種演算法比較。
測試紀錄
下表為獨立預期值與 Node.js 核心函式測試結果；完整實際執行紀錄見 tests/results.txt。瀏覽器人工操作及線上部署仍需本人確認。
任務	輸入	預期	實際
CPU A	(0,5),(1,3),(2,1)，q=2	FCFS/SJF/RR 平均等待 3.33/2.67/3.33	3.33/2.67/3.33
CPU B	(2,4),(2,2),(9,1)，q=2	1.33/0.67/1.33，兩段 Idle	1.33/0.67/1.33，兩段 Idle
同步 A	無鎖 T1,T2,T1,T2,T1,T2	counter=1	1
同步 B	Mutex T1,T2,T1,T2,T1,T2,T2,T2	counter=2，鎖與佇列清空	2，鎖與佇列清空
頁面 A	1 2 3 1 4 1 2 5，3 Frames	FIFO/LRU/Clock Fault 7/6/7	7/6/7
頁面 B	7 0 1 2 0 3 0 4 2 3 0 3 2，3 Frames	Fault 10/9/9	10/9/9


頁面 A 的 FIFO Hit=1，LRU Hit=2，顯示策略差異。執行 node tests/test.js 可重跑測試。
AI 使用與來源
使用 ChatGPT 協助規劃介面、撰寫原始碼及核心測試；AI 執行 Node.js 測試。學生本人修改與驗證紀錄：尚待本人實際操作後填寫，不應將 AI 測試宣稱為本人測試。

參考：教師提供的《OS 彈性學習 GitHub 創意模擬器》PDF（任務與規格）。未直接複製 NITK 或其他外部程式碼，未使用第三方資源。
本機操作與發布
解壓縮後開啟 index.html，或在 VS Code 開啟專案資料夾。首頁可進入三個任務，各頁均有返回首頁連結。

請參考 DEPLOY.md 完成 GitHub 開發紀錄、Pages 發布及繳交。
V2.0 更新
- 首頁重新設計：動態核心晶片、軌道、模組卡片、響應式版面、深淺色切換及減少動態效果偏好支援。
- CPU：新增 SRTF（同剩餘時間依抵達及輸入順序）、隨機測資、Response Time、CPU 利用率、Throughput、Ready Queue 流程圖、播放速度。
- 同步：指令進度、鎖持有者高亮、逐步自動實驗、觀念問答。自動實驗從初始狀態開始；暫停後可手動繼續。
- 頁面：新增 OPT、Fault 比較長條圖、1–10 Frames 敏感度表、Belady 案例、當前頁面高亮、播放速度。
- 核心測試：20 項通過（含原有 16 項）。瀏覽器測試嘗試遭執行環境政策阻擋，詳見 tests/browser-results.txt；未宣稱瀏覽器驗收成功。
新增測試	預期	實際
SRTF (0,8),(1,2),(2,1)	Completion 11,3,4；Response 0,0,1	相符
OPT 測資 A，3 Frames	Fault 5	5
Belady 1 2 3 4 1 2 5 1 2 3 4 5	FIFO 3 Frames 9；4 Frames 10	9、10
無鎖兩執行緒所有 20 種合法指令交錯	18 種結果 1、2 種結果 2	相符


V3 實測與驗收
本輪 Node.js 核心測試 29 項通過（原有 20、新增 9）。Chromium 以 set_content 載入自包含 HTML，實際操作六個頁面，9 組檢查通過。直接 file:// 導航遭環境政策阻擋（ERR_BLOCKED_BY_ADMINISTRATOR）；此測試不代表 Windows 本機、GitHub Pages 或所有瀏覽器均已驗收。實際輸出保存在 tests/。
延伸測試	預期	實際
空 buffer 消費	阻塞且數量仍為 0	相符
容量 2，生產三次，消費一次	第三次阻塞，先消費物品 1	相符
Banker 預設安全案例	P1→P3→P0→P2→P4，最終 Work 10 5 7	相符
Banker 不安全案例	無安全序列	相符
Paging 2500，size 1024，page 2→frame 5	physical=5572	相符
Paging 3072 / 4096（頁表長度 4）	Page Fault / 非法位址	相符


重跑核心：node tests/test.js、node tests/extra-test.js。單檔產生器：python tools/build_offline.py。瀏覽器測試需自行安裝 Playwright 及調整 Chromium 路徑。
講義來源
教師提供 Ch01 Introduction、Ch02 Operating-System Structures、Ch03 Process Management、Ch04 Threads & Concurrency、Ch05 CPU Scheduling、Ch06 Synchronization Tools、Ch07 Synchronization Examples、Ch08 Deadlock、Ch09 Memory Management、Ch10 Virtual Memory。章節頁序見學習中心。教學解說是重新整理與補充例題，並非講義全文；不將原始講義公開上傳。
V4 進階功能及學習中心
新增六項實驗（advanced/index.html），總計十二項。新增 43 個深入教學主題，與原有 40 個主題互補，包含運作流程、公式、例題、易錯觀念及章節搜尋。講義依教師 Ch01–Ch10 主題整理，補充內容非逐頁翻譯，未將原始講義 PDF 放入公開專案。
實驗	操作與測試案例	預期	實際核心測試
Priority	(AT,BT,P)=(0,5,3),(1,3,1),(2,2,2)；非搶先	CT 5,8,10	相同
Priority	同上，搶先	CT 10,4,6	相同
Fit	holes 100 500 200 300 600；jobs 212 417 112 426	Best 全部配置、First/Worst 最後一項失敗	相同
TLB	80%, 10 ns, 100 ns	130 ns	130 ns
Readers–Writers	兩個 reader、writer 請求	writer 阻擋	相同
Dining Philosophers	五人各拿左筷、再取右筷	Deadlock	相同
Dining Philosophers	全域資源排序	初始競爭無循環死結	相同
LFU/MFU	1 2 1 3，2 frames	victim 2 / 1	相同


核心測試：node tests/test.js（20）、node tests/extra-test.js（9）、node tests/advanced-test.js（17），共 46 項。瀏覽器：tests/browser-content-test.py 與 tests/browser-v4.py 共 16 個 PASS 記錄，使用 Chromium set_content 執行單檔版；未驗證使用者 Windows file:// 或 GitHub Pages。原測試章節選擇器因新增多個 details 而失敗，改成 first 後回歸通過。瀏覽器測試需要 Python Playwright 與 Chromium，腳本預設 Linux 路徑；使用網站本身不需此依賴。
本人操作驗證（請實際操作後填寫）
測試日期：［待填］
測試瀏覽器：［待填］
測試環境：［本機或 GitHub Pages，待填］
項目	操作參數	預期結果	本人實際結果
CPU A	(0,5),(1,3),(2,1)，q=2	FCFS/SJF/RR 平均等待 3.33/2.67/3.33	待填
CPU B	(2,4),(2,2),(9,1)，q=2	平均等待 1.33/0.67/1.33	待填
同步 A	無鎖，一鍵 Lost Update	Counter=1	待填
同步 B	Mutex，自動對照實驗	Counter=2	待填
頁面 A	1 2 3 1 4 1 2 5，3 Frames	FIFO/LRU Fault=7/6	待填
頁面 B	7 0 1 2 0 3 0 4 2 3 0 3 2，3 Frames	FIFO/LRU Fault=10/9	待填
網頁導航	首頁進入三個必做任務並返回	連結正常	待填


本人自行修改、檢查或修正的內容：［依實際情況填寫］。
自動化測試再次確認
本次 README 整理時重新解壓原始 V4 ZIP 並執行三個 Node.js 測試腳本，分別通過 20、9、17 項，共 46 項。瀏覽器 16 項 PASS 為原專案保存的紀錄，本次未重新執行瀏覽器測試。上述結果不代表學生本人已完成操作驗收。
專案目錄
index.html                 首頁
style.css                  共用介面樣式
core.js                    核心演算法
theme.js                   主題切換
task1/index.html           CPU 排程
task2/index.html           程序同步
task3/index.html           頁面置換
extra/                     三項延伸實驗
advanced/                  六項進階實驗
learn/                     十章學習中心
tests/                     自動化測試與紀錄
tools/                     離線版產生工具
OS-Lab-Offline.html        單檔離線版
CHAPTER_GUIDE.md           教學筆記
CHANGE_HISTORY.md          版本變更紀錄
DEPLOY.md                  部署說明
README.md                  專題說明
繳交說明
GitHub Repository 應包含完整原始碼及至少三次 Commit 紀錄，並啟用 GitHub Pages。繳交至 TronClass 的兩個檔案為 Repository_URL.txt（僅填 Repository 網址）及從 GitHub 下載的最新完整專案 ZIP。
