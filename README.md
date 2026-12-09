# Operating System Lab V4.0
# 作業系統互動實驗室

## 一、專題網址

- GitHub Pages：[線上互動實驗室](https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/)
- GitHub Repository：[完整專案原始碼](https://github.com/roderick-hsieh-rkhh/OS-Simulator-Project)

---

## 二、專題介紹

本專題為作業系統課程之彈性學習個人實作專題，使用 HTML、CSS 與 JavaScript 開發一套互動式作業系統學習平台。

透過視覺化動畫、逐步模擬、參數調整、演算法比較及詳細教學，讓使用者理解作業系統中抽象且複雜的運作原理。

本專題除了完成教師要求的 CPU Scheduling、Process Synchronization 與 Page Replacement 三項核心任務外，另外擴充九項延伸實驗，並依據課程第一章至第十章的講義建立完整的章節學習中心。

### 專題特色

- 12 項互動式作業系統實驗。
- 6 種 CPU 排程演算法與模式。
- 6 種頁面置換演算法。
- 10 個章節的作業系統教學。
- 83 個基礎及延伸教學主題。
- 動態視覺化與逐步執行功能。
- 自訂參數及預設測試案例。
- 演算法效能比較與統計分析。
- 深色與淺色介面切換。
- 響應式網頁設計。
- 單一 HTML 離線執行版本。
- 完整自動化測試及驗證紀錄。

---

## 三、開發環境

| 項目 | 使用技術 |
|---|---|
| 網頁結構 | HTML5 |
| 網頁樣式 | CSS3 |
| 核心程式 | JavaScript |
| 自動化測試 | Node.js |
| 瀏覽器測試 | Python、Playwright、Chromium |
| 版本控制 | Git、GitHub |
| 網頁部署 | GitHub Pages |
| AI 輔助工具 | ChatGPT |

本專題採用純前端架構，使用者不需要安裝額外套件，也不需要架設後端伺服器，即可透過瀏覽器操作所有模擬器。

---

## 四、核心任務

### Task 1 — CPU Scheduling

CPU 排程模擬器主要用於觀察不同排程演算法如何決定程序的執行順序，以及不同排程策略對系統效能的影響。

#### 支援演算法

| 演算法 | 說明 |
|---|---|
| FCFS | 依程序抵達順序執行 |
| SJF | 選擇執行時間最短的程序，採非搶先式排程 |
| SRTF | 選擇剩餘執行時間最短的程序，採搶先式排程 |
| Round Robin | 每個程序依序取得固定的時間片 |

另外於進階實驗提供搶先式及非搶先式 Priority Scheduling。

#### 主要功能

- 自訂 Arrival Time。
- 自訂 Burst Time。
- 自訂 Time Quantum。
- 隨機產生測試資料。
- Gantt Chart 甘特圖。
- Ready Queue 就緒佇列。
- CPU 執行過程視覺化。
- 逐步播放及播放速度調整。
- Completion Time 計算。
- Turnaround Time 計算。
- Waiting Time 計算。
- Response Time 計算。
- CPU Utilization 計算。
- Throughput 計算。
- 不同排程演算法結果比較。

#### 計算公式

- Turnaround Time = Completion Time - Arrival Time
- Waiting Time = Turnaround Time - Burst Time
- Response Time = First Start Time - Arrival Time
- CPU Utilization = CPU Busy Time / Total Time × 100%
- Throughput = Completed Processes / Total Time

#### 排程規則

- 相同抵達時間的程序依輸入順序處理。
- SJF 相同 Burst Time 時，依抵達時間及輸入順序決定。
- SRTF 相同剩餘時間時，依抵達時間及輸入順序決定。
- RR 在時間片結束時，先加入已抵達的程序，再將尚未完成的程序排至佇列尾端。
- 本模型不額外計入 Context Switch 的時間成本。

#### 操作方式

1. 由首頁進入 CPU Scheduling。
2. 輸入各程序的 Arrival Time 與 Burst Time。
3. 選擇排程演算法。
4. 若選擇 RR，設定 Time Quantum。
5. 按下執行按鈕。
6. 觀察 Gantt Chart、Ready Queue 與各項效能指標。
7. 切換演算法，比較不同排程策略的結果。

#### 創意設計

透過 Ready Queue、CPU 執行狀態、甘特圖高亮與播放控制，將傳統靜態排程題目轉換成可以逐步觀察的動態實驗。

---

### Task 2 — Process Synchronization

程序同步模擬器主要展示多個執行緒同時存取共享資料時，可能產生的 Race Condition，以及 Mutex 如何保護 Critical Section。

#### 主要功能

- 兩個可獨立操作的 Thread。
- Shared Counter 共享變數。
- 各執行緒的 Local Register。
- LOAD、ADD、STORE 三階段指令。
- 無鎖模式。
- Mutex 同步模式。
- Mutex Owner 鎖持有者。
- FIFO 等待佇列。
- 指令執行進度。
- 完整操作紀錄。
- Lost Update 自動重現。
- Mutex 自動對照實驗。
- 逐步播放與暫停。

#### Lost Update 運作原理

假設共享 Counter 初始值為 0，兩個 Thread 各執行一次加一操作。

理論上最終結果應為 2。

然而，在沒有同步保護的情況下，兩個 Thread 可能同時讀取相同的初始值。

| 步驟 | Thread | 指令 | Shared Counter |
|---|---|---|---:|
| 1 | Thread 1 | LOAD 0 | 0 |
| 2 | Thread 2 | LOAD 0 | 0 |
| 3 | Thread 1 | ADD 1 | 0 |
| 4 | Thread 2 | ADD 1 | 0 |
| 5 | Thread 1 | STORE 1 | 1 |
| 6 | Thread 2 | STORE 1 | 1 |

最終 Counter 為 1，而不是預期的 2，此現象稱為 Lost Update。

#### Mutex 運作原理

Mutex 保護整個 LOAD、ADD、STORE 臨界區，使任一時間只有一個 Thread 能夠操作共享變數。

第一個 Thread 完成後釋放鎖，第二個 Thread 才能進入臨界區，最終 Counter 正確更新為 2。

#### 操作方式

1. 由首頁進入 Process Synchronization。
2. 選擇無鎖模式或 Mutex 模式。
3. 分別操作 Thread 1 與 Thread 2。
4. 觀察 LOAD、ADD、STORE 指令。
5. 查看共享變數及各 Thread 暫存值。
6. 使用自動實驗重現 Lost Update。
7. 啟用 Mutex，觀察同步前後的結果差異。

#### 創意設計

透過鎖持有者高亮、等待佇列及即時指令紀錄，使 Race Condition 與 Mutex 的運作過程更加直觀。

本模擬器使用單執行緒 JavaScript 模擬指令交錯執行，屬於教學模型，而非真正的作業系統多執行緒實作。

---

### Task 3 — Page Replacement

頁面置換模擬器主要展示實體記憶體 Frame 數量有限時，作業系統如何選擇要移除的頁面，以及不同置換策略對 Page Fault 的影響。

#### 支援演算法

| 演算法 | 說明 |
|---|---|
| FIFO | 移除最早載入記憶體的頁面 |
| LRU | 移除最久未被使用的頁面 |
| OPT | 移除未來最晚才會使用的頁面 |
| Clock | 使用 Reference Bit 實現近似 LRU 的置換策略 |

另外於進階實驗提供 LFU 與 MFU 頁面置換演算法。

#### 主要功能

- 自訂 Reference String。
- 自訂 Frame 數量。
- 每次存取的 Frame 狀態。
- Page Hit 判斷。
- Page Fault 判斷。
- Page Hit 與 Page Fault 統計。
- 頁面置換原因說明。
- 當前存取頁面高亮。
- Clock Reference Bit。
- Clock Hand 指標。
- 逐步播放與速度調整。
- 四種演算法比較。
- Frame 數量敏感度分析。
- Belady's Anomaly 特殊案例。

#### Belady's Anomaly

使用以下 Reference String：

```text
1 2 3 4 1 2 5 1 2 3 4 5
```

FIFO 的測試結果如下：

| Frame 數量 | Page Fault |
|---:|---:|
| 3 | 9 |
| 4 | 10 |

一般情況下，增加記憶體容量應能降低 Page Fault。

然而，FIFO 可能出現 Frame 數量增加，Page Fault 反而增加的情況，此現象稱為 Belady's Anomaly。

#### 操作方式

1. 由首頁進入 Page Replacement。
2. 輸入 Reference String。
3. 設定 Frame 數量。
4. 選擇頁面置換演算法。
5. 按下執行按鈕。
6. 觀察每次頁面存取後的 Frame 變化。
7. 比較不同演算法的 Page Hit 與 Page Fault。

#### 創意設計

除了呈現頁面置換結果，也提供每一步的置換原因、記憶體狀態、演算法比較及 Frame 數量敏感度分析，使使用者能夠了解不同策略造成結果差異的原因。

---

## 五、延伸實驗

為了增加專題的完整性與教學價值，本作品額外實作九項進階實驗。

| 編號 | 實驗名稱 | 主要功能 | 對應章節 |
|---|---|---|---|
| 04 | Producer-Consumer | 有限緩衝區與 Semaphore | Ch07 |
| 05 | Banker's Algorithm | 安全狀態及安全序列判斷 | Ch08 |
| 06 | Paging Address Translation | 邏輯位址與實體位址轉換 | Ch09 |
| 07 | Priority Scheduling | 搶先式與非搶先式優先權排程 | Ch05 |
| 08 | Contiguous Memory Allocation | First Fit、Best Fit、Worst Fit | Ch09 |
| 09 | TLB Effective Access Time | TLB 命中率與有效存取時間 | Ch09 |
| 10 | Readers-Writers | 讀者共享與寫者互斥 | Ch07 |
| 11 | Dining Philosophers | 資源競爭與死結 | Ch07、Ch08 |
| 12 | LFU / MFU Replacement | 依頁面使用頻率進行置換 | Ch10 |

### Task 4 — Producer-Consumer

模擬生產者與消費者之間的有限緩衝區同步問題。

主要功能：

- 自訂 Buffer 容量。
- Producer 生產資料。
- Consumer 消費資料。
- Empty Semaphore 狀態。
- Full Semaphore 狀態。
- Mutex 狀態。
- Buffer Full 與 Buffer Empty 阻擋條件。
- 操作紀錄。

本實驗以完整生產及消費操作為單位，展示 Semaphore 的同步條件。

### Task 5 — Banker's Algorithm

模擬作業系統的死結避免演算法。

主要功能：

- 自訂 Available 資源。
- 自訂 Allocation 矩陣。
- 自訂 Max 矩陣。
- 自動計算 Need 矩陣。
- Safe Sequence 判斷。
- Safe State 與 Unsafe State 判斷。
- Work 資源逐步變化。

計算公式：

Need = Max - Allocation

當程序的 Need 小於或等於 Work 時，即可模擬程序完成並歸還資源。

Work = Work + Allocation

Unsafe State 不代表系統一定已經發生 Deadlock，而是代表無法保證所有程序都能安全完成。

### Task 6 — Paging Address Translation

模擬分頁記憶體管理中的位址轉換。

主要功能：

- 自訂 Logical Address。
- 自訂 Page Size。
- 自訂 Page Table。
- Page Number 計算。
- Offset 計算。
- Frame Number 查詢。
- Physical Address 計算。
- Page Fault 判斷。
- 非法位址判斷。

計算公式：

- Page Number = floor(Logical Address / Page Size)
- Offset = Logical Address mod Page Size
- Physical Address = Frame Number × Page Size + Offset

### Task 7 — Priority Scheduling

模擬具有不同優先權的程序排程。

主要功能：

- 自訂 Arrival Time。
- 自訂 Burst Time。
- 自訂 Priority。
- Preemptive Priority Scheduling。
- Non-preemptive Priority Scheduling。
- 執行順序與 Ready Queue 紀錄。
- 排程效能比較。

本實驗採用 Priority 數值越小，優先權越高的規則。

### Task 8 — Contiguous Memory Allocation

模擬連續記憶體配置策略。

| 演算法 | 配置方式 |
|---|---|
| First Fit | 選擇第一個足夠大的記憶體區塊 |
| Best Fit | 選擇符合需求的最小區塊 |
| Worst Fit | 選擇最大的可用區塊 |

主要功能：

- 自訂記憶體區塊。
- 自訂程序需求。
- 記憶體配置結果。
- 剩餘記憶體空間。
- 最大連續空間。
- 配置失敗判斷。
- External Fragmentation 觀念展示。

### Task 9 — TLB Effective Access Time

模擬 TLB 命中率對記憶體存取效能的影響。

主要功能：

- 自訂 TLB Hit Ratio。
- 自訂 TLB Access Time。
- 自訂 Memory Access Time。
- Effective Access Time 計算。
- 公式與計算結果展示。

計算公式：

EAT = h × (T + M) + (1 - h) × (T + 2M)

其中：

- h：TLB 命中率。
- T：TLB 查詢時間。
- M：記憶體存取時間。

本模型假設使用單層頁表及序列查詢，且不計入 Page Fault 成本。

### Task 10 — Readers-Writers

模擬讀者與寫者之間的共享資源同步問題。

主要功能：

- Reader 進入及離開。
- Writer 進入及離開。
- 多個 Reader 同時讀取。
- Writer 獨占資源。
- 讀寫衝突阻擋。
- 共享資源狀態展示。

本實驗主要展示互斥條件，未完整模擬真實等待佇列及公平性政策。

### Task 11 — Dining Philosophers

模擬五位哲學家競爭五支筷子的經典同步問題。

主要功能：

- 哲學家資源取得。
- 筷子持有狀態。
- 資源釋放。
- 循環等待。
- Deadlock 重現。
- 全域資源排序。

透過資源競爭觀察死結的四個必要條件：

1. Mutual Exclusion。
2. Hold and Wait。
3. No Preemption。
4. Circular Wait。

### Task 12 — LFU / MFU Replacement

模擬依據頁面使用頻率決定置換對象的演算法。

| 演算法 | 置換規則 |
|---|---|
| LFU | 移除使用次數最少的頁面 |
| MFU | 移除使用次數最多的頁面 |

主要功能：

- 自訂 Reference String。
- 自訂 Frame 數量。
- 頁面使用次數統計。
- Victim Page 顯示。
- Hit 與 Fault 統計。
- 頁面置換過程展示。

本模型採用頁面駐留期間的使用次數，重新載入頁面後重新計數。使用次數相同時，優先淘汰最早載入的頁面。

---

## 六、章節學習中心

本專題依據教師提供的第一章至第十章課程講義，重新整理核心觀念、專有名詞、演算法流程、計算公式、手算例題及常見錯誤。

| 章節 | 名稱 | 教學內容 |
|---|---|---|
| Ch01 | Introduction | OS 功能、Interrupt、DMA、Dual Mode、儲存階層 |
| Ch02 | OS Structures | System Call、API、Linker、Loader、核心架構 |
| Ch03 | Process Management | Process State、PCB、Context Switch、IPC |
| Ch04 | Threads & Concurrency | Thread、Concurrency、Parallelism、Amdahl's Law |
| Ch05 | CPU Scheduling | FCFS、SJF、SRTF、RR、Priority、MLQ、MLFQ |
| Ch06 | Synchronization Tools | Race Condition、Mutex、Semaphore、Peterson、Monitor |
| Ch07 | Synchronization Examples | Producer-Consumer、Readers-Writers、Dining Philosophers |
| Ch08 | Deadlock | 死結四條件、Banker、Prevention、Avoidance、Detection |
| Ch09 | Main Memory | Paging、MMU、TLB、Memory Allocation、Fragmentation |
| Ch10 | Virtual Memory | Demand Paging、Page Replacement、Belady、Thrashing、COW |

學習中心提供：

- 中英文專有名詞。
- 基礎概念與深入教學。
- 演算法執行流程。
- 計算公式與推導。
- 手算例題與解答。
- 常見錯誤說明。
- 自我檢測問答。
- 章節搜尋。
- 對應互動實驗入口。

教學內容係依照教師講義主題重新整理及補充，不是逐頁複製或翻譯原始講義。

---

## 七、創意設計

### 1. 動態科技風格首頁

使用動態核心晶片、旋轉軌道、科技背景與模組化卡片，建立統一的作業系統實驗室介面。

### 2. 演算法視覺化

將傳統文字及表格形式的演算法，轉換為可觀察執行狀態的互動式視覺化模擬。

### 3. 逐步執行

使用者可以逐步觀察 CPU 排程、Thread 指令及頁面置換過程，理解每個階段的狀態變化。

### 4. 演算法比較

使用相同測試資料比較不同演算法，分析其執行結果及效能差異。

### 5. 特殊案例分析

加入 Lost Update、Belady's Anomaly、Unsafe State、External Fragmentation 及 Deadlock 等特殊案例。

### 6. 深淺色模式

提供深色與淺色介面，保存使用者的主題偏好。

### 7. 響應式設計

支援不同螢幕尺寸，使使用者可以透過電腦或手機瀏覽教學及操作實驗。

### 8. 離線操作

提供自包含 HTML 版本，在不連接網路的情況下仍可使用模擬器與教學內容。

### 9. 完整學習平台

將模擬器、課程講義、公式、例題及自我檢測整合至同一網站，而非只有單純的演算法計算功能。

---

## 八、核心任務測試紀錄

以下為開發階段的獨立預期值及 Node.js 自動化測試結果。

### Task 1 — CPU Scheduling

#### 測試資料 A

| Process | Arrival Time | Burst Time |
|---|---:|---:|
| P1 | 0 | 5 |
| P2 | 1 | 3 |
| P3 | 2 | 1 |

Time Quantum = 2

| 演算法 | 預期平均 Waiting Time | 實際結果 | 狀態 |
|---|---:|---:|---|
| FCFS | 3.33 | 3.33 | PASS |
| SJF | 2.67 | 2.67 | PASS |
| RR | 3.33 | 3.33 | PASS |

#### 測試資料 B

| Process | Arrival Time | Burst Time |
|---|---:|---:|
| P1 | 2 | 4 |
| P2 | 2 | 2 |
| P3 | 9 | 1 |

Time Quantum = 2

| 演算法 | 預期平均 Waiting Time | 實際結果 | 狀態 |
|---|---:|---:|---|
| FCFS | 1.33 | 1.33 | PASS |
| SJF | 0.67 | 0.67 | PASS |
| RR | 1.33 | 1.33 | PASS |

此測試亦確認 CPU Idle 區段的處理結果。

### Task 2 — Process Synchronization

| 測試案例 | 輸入條件 | 預期結果 | 實際結果 | 狀態 |
|---|---|---|---|---|
| A | 無鎖，兩個 Thread 交錯執行 | Counter = 1 | Counter = 1 | PASS |
| B | 啟用 Mutex | Counter = 2 | Counter = 2 | PASS |

另外枚舉兩個 Thread 的全部 20 種合法指令交錯順序。

| 最終結果 | 合法交錯順序數量 |
|---|---:|
| Counter = 1 | 18 |
| Counter = 2 | 2 |
| 合計 | 20 |

上述比例為合法指令交錯順序的枚舉結果，不代表真實作業系統發生 Race Condition 的機率。

### Task 3 — Page Replacement

#### 測試資料 A

Reference String：

```text
1 2 3 1 4 1 2 5
```

Frame 數量：3

| 演算法 | 預期 Page Fault | 實際 Page Fault | 狀態 |
|---|---:|---:|---|
| FIFO | 7 | 7 | PASS |
| LRU | 6 | 6 | PASS |
| Clock | 7 | 7 | PASS |
| OPT | 5 | 5 | PASS |

#### 測試資料 B

Reference String：

```text
7 0 1 2 0 3 0 4 2 3 0 3 2
```

Frame 數量：3

| 演算法 | 預期 Page Fault | 實際 Page Fault | 狀態 |
|---|---:|---:|---|
| FIFO | 10 | 10 | PASS |
| LRU | 9 | 9 | PASS |
| Clock | 9 | 9 | PASS |

測試結果顯示 FIFO 與 LRU 在相同輸入條件下可能產生不同的 Page Fault 次數，符合本次作業的比較要求。

---

## 九、延伸實驗測試紀錄

| 實驗 | 測試條件 | 預期結果 | 實際結果 |
|---|---|---|---|
| SRTF | (0,8)、(1,2)、(2,1) | CT = 11、3、4 | 相符 |
| Belady | FIFO，3 Frames | 9 Faults | 9 |
| Belady | FIFO，4 Frames | 10 Faults | 10 |
| Producer-Consumer | 空 Buffer 執行消費 | 阻擋操作 | 相符 |
| Producer-Consumer | 容量 2，連續生產 3 次 | 第三次阻擋 | 相符 |
| Banker | 預設安全案例 | 存在安全序列 | 相符 |
| Banker | 不安全案例 | 無安全序列 | 相符 |
| Paging | Address 2500、Size 1024、Frame 5 | Physical = 5572 | 5572 |
| Paging | Address 3072 | Page Fault | 相符 |
| Paging | Address 4096、頁表長度 4 | 非法位址 | 相符 |
| Priority | 非搶先式 | CT = 5、8、10 | 相符 |
| Priority | 搶先式 | CT = 10、4、6 | 相符 |
| First Fit | 標準記憶體配置案例 | 最後一項配置失敗 | 相符 |
| Best Fit | 標準記憶體配置案例 | 全部配置成功 | 相符 |
| Worst Fit | 標準記憶體配置案例 | 最後一項配置失敗 | 相符 |
| TLB | Hit 80%、TLB 10 ns、Memory 100 ns | 130 ns | 130 ns |
| Readers-Writers | 兩位 Reader 存取中，Writer 請求 | Writer 阻擋 | 相符 |
| Dining Philosophers | 五人持有左筷並等待右筷 | Deadlock | 相符 |
| Dining Philosophers | 全域資源排序 | 初始競爭無循環死結 | 相符 |
| LFU | 1 2 1 3，2 Frames | 淘汰頁面 2 | 相符 |
| MFU | 1 2 1 3，2 Frames | 淘汰頁面 1 | 相符 |

---

## 十、自動化驗證結果

### 核心演算法測試

| 測試檔案 | 測試數量 | 通過數量 |
|---|---:|---:|
| tests/test.js | 20 | 20 |
| tests/extra-test.js | 9 | 9 |
| tests/advanced-test.js | 17 | 17 |
| 合計 | 46 | 46 |

核心測試通過率：100%。

### 瀏覽器測試

| 測試項目 | 通過數量 |
|---|---:|
| 原有瀏覽器內容測試 | 9 |
| V4 新增瀏覽器測試 | 7 |
| 合計 | 16 |

瀏覽器測試使用 Chromium 載入自包含 HTML 內容，執行 JavaScript 與互動操作。

測試包含核心模擬器、延伸實驗、主題切換、章節教學及部分輸入驗證。

### 其他驗證

- JavaScript 語法檢查。
- 網頁相對連結檢查。
- 原有功能回歸測試。
- ZIP CRC 完整性驗證。
- 壓縮前後檔案內容比對。

### 測試限制

開發環境曾限制 file:// 網址導航，因此瀏覽器自動化測試採用 Chromium set_content 載入單檔 HTML 內容。

上述測試結果不代表所有 Windows 本機環境、瀏覽器版本或 GitHub Pages 均已完成驗收。

自動化測試由 AI 輔助執行，實際測試紀錄保存在 tests 資料夾內。

---

## 十一、本人操作驗證

本節用於記錄學生本人實際操作網站後的驗證結果。

測試環境：待填寫

測試瀏覽器：待填寫

測試日期：待填寫

| 測試項目 | 預期結果 | 本人實際結果 |
|---|---|---|
| CPU 測試 A | FCFS/SJF/RR 平均等待時間為 3.33/2.67/3.33 | 待確認 |
| CPU 測試 B | FCFS/SJF/RR 平均等待時間為 1.33/0.67/1.33 | 待確認 |
| 無鎖同步 | Counter = 1 | 待確認 |
| Mutex 同步 | Counter = 2 | 待確認 |
| 頁面置換 A | FIFO/LRU Fault = 7/6 | 待確認 |
| 頁面置換 B | FIFO/LRU Fault = 10/9 | 待確認 |
| 首頁導覽 | 可正常進入三項核心任務 | 待確認 |
| 返回首頁 | 各模擬器可正常返回首頁 | 待確認 |
| 延伸實驗 | 可正常操作與顯示結果 | 待確認 |
| 學習中心 | 可正常瀏覽與搜尋章節 | 待確認 |
| GitHub Pages | 線上網站可正常開啟 | 待確認 |

本人修改及檢查內容：依實際操作結果填寫。

---

## 十二、使用方法

### 方法一：GitHub Pages

直接開啟線上網站：

https://roderick-hsieh-rkhh.github.io/OS-Simulator-Project/

不需要安裝任何額外套件，即可使用全部模擬器。

### 方法二：本機執行

1. 下載完整專案 ZIP。
2. 解壓縮專案。
3. 開啟最外層的 index.html。
4. 使用瀏覽器操作模擬器。

### 方法三：單檔離線執行

直接開啟 OS-Lab-Offline.html。

此版本已整合網頁、樣式、JavaScript、模擬器及章節教學。

### 方法四：本機伺服器

在專案資料夾內執行：

```bash
python -m http.server 8000
```

接著開啟：

http://localhost:8000

### 重新執行核心測試

```bash
node tests/test.js
node tests/extra-test.js
node tests/advanced-test.js
```

### 重新產生離線版本

```bash
python tools/build_offline.py
```

一般使用者只需透過瀏覽器開啟網站，不需要安裝 Node.js、Python 或 Playwright。

---

## 十三、專案目錄架構

```text
OS-Simulator-Project/
├── index.html
├── style.css
├── core.js
├── theme.js
├── OS-Lab-Offline.html
│
├── task1/
│   └── index.html
│
├── task2/
│   └── index.html
│
├── task3/
│   └── index.html
│
├── extra/
│   ├── index.html
│   └── core.js
│
├── advanced/
│   └── 進階實驗相關檔案
│
├── learn/
│   └── index.html
│
├── tests/
│   ├── test.js
│   ├── extra-test.js
│   ├── advanced-test.js
│   ├── browser-content-test.py
│   ├── browser-v4.py
│   └── 測試結果紀錄
│
├── tools/
│   └── build_offline.py
│
├── README.md
├── CHAPTER_GUIDE.md
├── CHANGE_HISTORY.md
└── DEPLOY.md
```

| 檔案或資料夾 | 用途 |
|---|---|
| index.html | 專題首頁 |
| style.css | 統一網頁樣式 |
| core.js | 核心演算法 |
| theme.js | 主題切換 |
| task1 | CPU 排程模擬器 |
| task2 | 程序同步模擬器 |
| task3 | 頁面置換模擬器 |
| extra | 延伸實驗 |
| advanced | 進階實驗 |
| learn | 章節學習中心 |
| tests | 自動化測試及驗證紀錄 |
| tools | 離線版本產生工具 |
| CHAPTER_GUIDE.md | 完整章節教學 |
| CHANGE_HISTORY.md | 歷史版本及修改紀錄 |
| DEPLOY.md | 部署及操作說明 |
| README.md | 專題完整說明 |

---

## 十四、版本發展

| 版本 | 主要開發內容 |
|---|---|
| V1.0 | 完成三項核心模擬器 |
| V2.0 | 新增動畫、科技首頁、演算法及效能分析 |
| V3.0 | 新增三項延伸實驗、十章學習中心及離線版本 |
| V4.0 | 新增六項進階實驗及深化章節教材 |

### 版本功能比較

| 功能 | V1 | V2 | V3 | V4 |
|---|---:|---:|---:|---:|
| 互動實驗 | 3 | 3 | 6 | 12 |
| CPU 排程模式 | 3 | 4 | 4 | 6 |
| 頁面置換演算法 | 3 | 4 | 4 | 6 |
| 章節教學 | 0 | 0 | 10 | 10 |
| 教學主題 | 0 | 0 | 40 | 83 |
| 核心測試 | 16 | 20 | 29 | 46 |
| 瀏覽器驗證紀錄 | 0 | 0 | 9 | 16 |
| 動態視覺化 | 基礎 | 強化 | 強化 | 強化 |
| 單檔離線版本 | 無 | 無 | 有 | 有 |

詳細版本修改內容請參考 CHANGE_HISTORY.md。

---

## 十五、AI 使用說明

本專題使用 ChatGPT 作為開發輔助工具。

### AI 協助內容

- 專題架構規劃。
- HTML、CSS、JavaScript 程式設計。
- 作業系統演算法實作。
- 網頁介面與動畫設計。
- 互動式模擬器開發。
- 課程講義整理。
- 教學例題與公式說明。
- 測試資料設計。
- 自動化測試程式撰寫與執行。
- 錯誤分析及功能修正。
- README 與部署文件撰寫。

### 本人參與及驗證

本人負責專題需求確認、作品操作、GitHub 專案管理、網頁發布，以及依實際情況進行功能檢查與測試。

本人操作結果及自行修改內容記錄於「本人操作驗證」章節。

AI 自動化測試結果與本人操作驗證分開記錄，不將 AI 執行的測試直接宣稱為本人測試。

本作品未直接複製其他網站的完整專案或原始碼。

---

## 十六、參考資料

### 課程教材

1. 教師提供之《OS 彈性學習 GitHub 創意模擬器》專題規格。
2. Ch01 — Introduction。
3. Ch02 — Operating-System Structures。
4. Ch03 — Process Management。
5. Ch04 — Threads & Concurrency。
6. Ch05 — CPU Scheduling。
7. Ch06 — Synchronization Tools。
8. Ch07 — Synchronization Examples。
9. Ch08 — Deadlock。
10. Ch09 — Memory Management。
11. Ch10 — Virtual Memory。

### 參考教科書

Abraham Silberschatz, Peter B. Galvin, Greg Gagne,
Operating System Concepts, 10th Edition.

### 參考網站

- NITK OS Simulator：教師提供之介面與模擬器設計參考，未直接複製其原始碼。

### AI 輔助工具

- ChatGPT：https://chatgpt.com/

原始課程講義僅用於個人學習與教材整理，未將原始 PDF 講義公開上傳至 GitHub。

---

## 十七、專題總結

本專題透過互動式模擬器，將作業系統課程中的 CPU 排程、程序同步、死結與記憶體管理等抽象觀念，轉換成可以實際操作及觀察的學習內容。

除了完成教師要求的三項核心模擬器，也額外加入九項延伸實驗、十章學習中心、動態視覺化、演算法比較及自動化測試。

透過不同測試資料與執行結果，可以進一步理解各種演算法的優缺點、適用情境及效能差異。

本作品以提升作業系統學習效率及理解程度為主要目標，並提供可透過 GitHub Pages 公開操作的互動式學習平台。

---

**Operating System Lab V4.0**

**作業系統互動實驗室**

**Operating Systems — Interactive Simulation and Learning Platform**
