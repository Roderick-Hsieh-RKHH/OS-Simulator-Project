# Operating System Lab｜作業系統互動模擬器

[線上操作 GitHub Pages](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/) · [GitHub 專案](https://github.com/Roderick-Hsieh-RKHH/OS-Simulator-Project)

本專題以互動式網頁呈現 CPU 排程、程序同步與頁面置換，透過參數設定、執行過程視覺化及結果比較，協助理解作業系統的核心概念。專案使用 HTML、CSS 與 JavaScript，無須後端服務。

## 功能與操作

從線上首頁按「進入系統」，選擇「核心實驗」，即可進入下列模擬器。每個模擬器均可返回功能控制台。

### 1. CPU Scheduling｜CPU 排程

- 自訂各程序的 Arrival Time、Burst Time，選擇 FCFS、非搶先 SJF、Round Robin 或 SRTF；Round Robin 可調整 Time Quantum。
- 顯示 Gantt Chart、Ready Queue、等待時間與各演算法比較，並可逐步查看執行過程。
- 入口：[CPU 排程模擬器](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/task1/index.html)。

### 2. Process Synchronization｜程序同步

- 控制兩個 Thread 執行 LOAD、ADD、STORE，觀察各自的暫存值與共享 counter。
- 比較無鎖與 Mutex 模式，重現 Lost Update，並觀察鎖持有者和等待佇列。
- 入口：[程序同步模擬器](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/task2/index.html)。

### 3. Page Replacement｜頁面置換

- 自訂 Reference String 和 Frame 數量，選擇 FIFO、LRU、Clock 或 OPT。
- 逐步顯示 Frame 內容、Page Hit、Page Fault 與置換原因，並比較演算法結果。
- 入口：[頁面置換模擬器](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/task3/index.html)。

### 延伸學習

[十章學習中心](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/learn/index.html)提供主題搜尋、觀念說明、圖解和手算例題；[自我測驗](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/quiz/index.html)提供分章題目與作答回饋。[程式碼動畫工作台](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/code/index.html)展示各操作的教學程式碼與狀態變化。

## 創意設計

- 使用逐步播放、狀態快照與演算法比較，呈現排程和頁面置換的決策過程。
- 透過 Lost Update 與 Mutex 對照，視覺化執行緒交錯、臨界區及等待狀態。
- 結合章節搜尋、圖解、手算及題庫，將實驗連結至作業系統觀念。
- 提供多頁網站與單檔離線版本，方便不同使用情境。

## 測試紀錄

以下為專案 JavaScript 核心的測試結果；平均等待時間四捨五入至小數點後兩位。詳細輸出見 [測試結果](tests/v11-lecture-fixes-results.txt)。

| 任務 | 輸入與條件 | 預期結果 | 核心測試實際結果 |
| --- | --- | --- | --- |
| CPU A | (Arrival, Burst)：(0,5)、(1,3)、(2,1)；RR q=2 | FCFS／SJF／RR 平均 Waiting：3.33／2.67／3.33 | 3.33／2.67／3.33 |
| CPU B | (2,4)、(2,2)、(9,1)；RR q=2 | FCFS／SJF／RR 平均 Waiting：1.33／0.67／1.33 | 1.33／0.67／1.33 |
| 同步 A | 無鎖，兩個 Thread 交替執行 LOAD、ADD、STORE | counter=1，發生 Lost Update | counter=1 |
| 同步 B | 使用 Mutex，兩個 Thread 完成操作 | counter=2 | counter=2 |
| 頁面 A | 1 2 3 1 4 1 2 5，3 frames | FIFO／LRU 缺頁：7／6 | 7／6 |
| 頁面 B | 7 0 1 2 0 3 0 4 2 3 0 3 2，3 frames | FIFO／LRU 缺頁：10／9 | 10／9 |

自動化測試可在專案根目錄執行 python tests/run-lecture-regressions.py，需要 Python 3 與 Node.js。自動化測試包含核心計算與參考模型比較、資源及路由檢查。

### 瀏覽器操作紀錄

2026-12-25，Codex 在 GitHub Pages 實際操作封面、三個模擬器、十章頁面、搜尋及題庫，結果如下：

- FCFS 測資 A、B 平均 Waiting 分別為 3.33、1.33；另測試自訂程序、RR 時間片、步驟控制及無效輸入提示。
- Lost Update 與 Mutex 對照分別得到 counter=1、2；手動指令、歷史回看與自動逐步實驗可操作。
- 頁面測資 A 的 FIFO／LRU 缺頁分別為 7／6；自訂序列 1 2 1 3 1、2 frames、LRU 得到 3 次缺頁、2 次命中；無效 Frame 數量會顯示提示。
- Ch01–Ch10 均能開啟；SMT、ASID 搜尋可分別連至 Ch05、Ch09。題庫逐題作答顯示 30／30，並測試章節篩選、重新作答與錯誤回饋。

以上為所列案例的測試紀錄，不代表已窮舉所有輸入。另由作者回報先前講義修正版的章節、搜尋、部分題目及三個核心案例操作結果正常。

## 專案結構與離線使用

| 路徑 | 用途 |
| --- | --- |
| index.html | 功能控制台入口 |
| task1/、task2/、task3/ | 三個核心模擬器 |
| learn/、quiz/、code/ | 章節學習、題庫與程式碼動畫 |
| tests/ | 自動化測試與結果 |
| OS-Lab-Offline.html | 單檔離線版本 |

離線使用時可開啟單檔版；使用多頁版本時，請保留整個資料夾結構並開啟首頁 index.html。

## AI 使用與參考來源

- 使用 ChatGPT／Codex 協助規劃、編寫及修改網頁、教材與測試，並協助程式檢查和上述瀏覽器操作。作者提供作業需求、課程講義及操作回報；AI 操作紀錄與作者回報分別標示。
- 課程教師提供《OS 彈性學習 GitHub 創意模擬器》作業說明及作業系統 Ch01–Ch10 講義，作為功能規格與教材整理依據。
- [NITK OS Simulator](https://rvbilimagga.github.io/OS-simulator-v2/) 為課程提供的設計參考。既有專案紀錄表示未直接複製其完整程式。

## 模型限制

三個模擬器是作業系統概念的教學模型，並非真實作業系統核心。程式碼動畫呈現教學步驟與狀態快照，並非通用逐行除錯器。
