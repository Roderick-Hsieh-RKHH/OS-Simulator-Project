globalThis.OSQuestions = [
  {
    "id": "01-1",
    "chapter": 1,
    "title": "從硬體事件到核心：Interrupt、Polling、DMA",
    "question": "大量連續 I/O 想減少 CPU 搬移工作，哪一種最適合？",
    "choices": [
      "持續 Polling",
      "DMA",
      "增加 Context Switch"
    ],
    "correct": 1,
    "explanation": "DMA 將區塊資料搬移工作交給控制器，CPU 主要設定與處理完成事件。"
  },
  {
    "id": "01-2",
    "chapter": 1,
    "title": "多工、保護與 Timer",
    "question": "下列哪個機制讓 OS 不必依賴使用者程式主動交還 CPU？",
    "choices": [
      "Timer interrupt",
      "Linker",
      "Page size"
    ],
    "correct": 0,
    "explanation": "Timer 可週期或依設定觸發中斷，讓核心重新取得控制權。"
  },
  {
    "id": "01-3",
    "chapter": 1,
    "title": "儲存階層、快取與保護",
    "question": "完整 hit=2 ns、完整 miss=52 ns、hit ratio=90%，平均時間？",
    "choices": [
      "7 ns",
      "52 ns",
      "5 ns"
    ],
    "correct": 0,
    "explanation": "0.9×2 + 0.1×52 = 1.8 + 5.2 = 7 ns。"
  },
  {
    "id": "02-1",
    "chapter": 2,
    "title": "API 與 System Call 的完整路徑",
    "question": "每一次 API 呼叫都會進入 Kernel Mode 嗎？",
    "choices": [
      "一定會",
      "不一定",
      "只有 GUI 才會"
    ],
    "correct": 1,
    "explanation": "純使用者空間函式不需要核心服務；某些 API 才會使用 System Call。"
  },
  {
    "id": "02-2",
    "chapter": 2,
    "title": "程式如何從原始碼變成行程",
    "question": "undefined reference to add 常見於哪個階段？",
    "choices": [
      "Linking",
      "CPU dispatch",
      "Page replacement"
    ],
    "correct": 0,
    "explanation": "呼叫點存在，但連結器找不到 add 的定義，屬於符號解析問題。"
  },
  {
    "id": "02-3",
    "chapter": 2,
    "title": "Kernel 結構與政策、機制分離",
    "question": "選擇 Round Robin 及 Time Quantum 屬於？",
    "choices": [
      "Policy",
      "Hardware register",
      "Loader"
    ],
    "correct": 0,
    "explanation": "選擇誰先使用 CPU 與用多久是政策，切換的能力是機制。"
  },
  {
    "id": "03-1",
    "chapter": 3,
    "title": "Process State、PCB 與 Context Switch",
    "question": "磁碟 I/O 完成後，阻塞程序通常先轉為什麼狀態？",
    "choices": [
      "New",
      "Ready",
      "Terminated"
    ],
    "correct": 1,
    "explanation": "事件已滿足，程序有資格被排程，但不一定立即取得 CPU。"
  },
  {
    "id": "03-2",
    "chapter": 3,
    "title": "fork、exec、wait、exit",
    "question": "成功 exec 後發生什麼事？",
    "choices": [
      "原行程被新的程式映像取代",
      "一定新增一個 PID",
      "所有子行程都被刪除"
    ],
    "correct": 0,
    "explanation": "exec 取代呼叫行程的程式映像，不像 fork 另建行程。"
  },
  {
    "id": "03-3",
    "chapter": 3,
    "title": "IPC：共享記憶體與訊息傳遞",
    "question": "下列何者需要額外同步機制來保護共享變數？",
    "choices": [
      "共享記憶體 IPC",
      "只讀的獨立私人資料",
      "完全沒有共用資源的程序"
    ],
    "correct": 0,
    "explanation": "共享可寫狀態會受到交錯操作影響，因此需定義互斥與同步協議。"
  },
  {
    "id": "04-1",
    "chapter": 4,
    "title": "共享資源與 Thread 私有執行上下文",
    "question": "同一 Process 的 Thread 通常不共用哪一項？",
    "choices": [
      "程式碼",
      "各自的 Stack",
      "全域資料"
    ],
    "correct": 1,
    "explanation": "每個 Thread 需要自己的 Stack、PC、暫存器等執行上下文。"
  },
  {
    "id": "04-2",
    "chapter": 4,
    "title": "Amdahl’s Law：理想加速的上限",
    "question": "80% 可平行化、4 核理想加速為？",
    "choices": [
      "4 倍",
      "2.5 倍",
      "5 倍"
    ],
    "correct": 1,
    "explanation": "1/(0.2+0.8/4)=2.5。5 倍是核心數趨近無限的上限。"
  },
  {
    "id": "04-3",
    "chapter": 4,
    "title": "Thread Mapping、Thread Pool 與取消",
    "question": "Many-to-one 模型的主要平行限制？",
    "choices": [
      "多個 user thread 可同時在不同核心執行",
      "只有一個對應 kernel thread，不能同時跨核心執行這些 user thread",
      "無法切換 user thread"
    ],
    "correct": 1,
    "explanation": "一個 kernel thread 同一時間只由一個核心執行，使用者層可交錯但無法在多核心同時執行。"
  },
  {
    "id": "05-1",
    "chapter": 5,
    "title": "從 Gantt Chart 手算 FCFS、SJF 與 RR",
    "question": "P1=(0,5)、P2=(1,3)、P3=(2,1) 非搶先 SJF 的平均 WT？",
    "choices": [
      "2.67",
      "3.33",
      "0"
    ],
    "correct": 0,
    "explanation": "P1 先執行，t=5 選 P3 再 P2；(0+5+3)/3=2.67。"
  },
  {
    "id": "05-2",
    "chapter": 5,
    "title": "Priority、Aging、MLQ、MLFQ 的比較",
    "question": "MLFQ 與固定 MLQ 最關鍵的差別？",
    "choices": [
      "是否允許程序依行為跨佇列移動",
      "是否可以有多個佇列",
      "是否有 CPU"
    ],
    "correct": 0,
    "explanation": "Feedback Queue 可依執行行為改變優先層級。"
  },
  {
    "id": "05-3",
    "chapter": 5,
    "title": "效能指標與多核心排程",
    "question": "觀測 0–10、Busy=7、完成 3 個程序，CPU 利用率？",
    "choices": [
      "30%",
      "70%",
      "100%"
    ],
    "correct": 1,
    "explanation": "Busy / Total = 7/10 = 70%。"
  },
  {
    "id": "06-1",
    "chapter": 6,
    "title": "Lost Update：為什麼 counter++ 不是原子操作",
    "question": "兩個 Thread 各加一、都先讀到 0，最後可能為？",
    "choices": [
      "1",
      "必定 2",
      "不可能寫回"
    ],
    "correct": 0,
    "explanation": "兩個 Thread 都計算 1 並寫回，造成一次更新遺失。"
  },
  {
    "id": "06-2",
    "chapter": 6,
    "title": "Peterson、硬體原子操作與 Mutex",
    "question": "Peterson 的 turn 主要目的？",
    "choices": [
      "記錄 counter 最終值",
      "兩方都想進入時決定讓誰先進",
      "儲存實體頁碼"
    ],
    "correct": 1,
    "explanation": "turn 在雙方都有意圖時打破競爭，決定等待的一方。"
  },
  {
    "id": "06-3",
    "chapter": 6,
    "title": "Semaphore、Monitor 與 Liveness",
    "question": "容量為 3 的資源管理適合使用？",
    "choices": [
      "初值 3 的 Counting Semaphore",
      "只用一個普通非原子整數",
      "將所有程序終止"
    ],
    "correct": 0,
    "explanation": "計數型 Semaphore 可控制同時取得的許可數量。"
  },
  {
    "id": "07-1",
    "chapter": 7,
    "title": "Bounded Buffer 的三個 Semaphore",
    "question": "Buffer 已滿時，Producer 應先等待哪個 Semaphore？",
    "choices": [
      "full",
      "empty",
      "任意一個"
    ],
    "correct": 1,
    "explanation": "需要先取得一個空位置的許可，empty=0 時應等待。"
  },
  {
    "id": "07-2",
    "chapter": 7,
    "title": "Readers–Writers 與讀者優先的代價",
    "question": "在經典讀者優先協議中，第一位 Reader 代表讀者群取得 rw_mutex；讀者群何時釋放它？",
    "choices": [
      "第一個 Reader 離開",
      "最後一個 Reader 離開",
      "每個 Reader 讀到一半"
    ],
    "correct": 1,
    "explanation": "在此經典讀者優先協議中，必須等最後一個 Reader 離開才能允許 Writer。"
  },
  {
    "id": "07-3",
    "chapter": 7,
    "title": "Dining Philosophers 與資源取得順序",
    "question": "統一按資源編號小到大取得，破壞哪個死結必要條件？",
    "choices": [
      "Mutual Exclusion",
      "Circular Wait",
      "No Preemption"
    ],
    "correct": 1,
    "explanation": "等待方向只能由較小資源向較大資源，不可能形成嚴格遞增的閉環。"
  },
  {
    "id": "08-1",
    "chapter": 8,
    "title": "四個必要條件與 Resource Allocation Graph",
    "question": "在每種資源只有一個實例的 RAG 中，出現環代表？",
    "choices": [
      "死結",
      "必定安全",
      "只代表 CPU Idle"
    ],
    "correct": 0,
    "explanation": "單實例情境下，循環中的程序所需資源互相占用，形成死結。"
  },
  {
    "id": "08-2",
    "chapter": 8,
    "title": "Banker’s Algorithm 安全性與資源請求",
    "question": "單一資源案例：Available=1；P0 Allocation=1、Max=3；P1 Allocation=1、Max=2。第一個可以模擬完成的程序？",
    "choices": [
      "P0",
      "P1",
      "兩個都不行"
    ],
    "correct": 1,
    "explanation": "P1 的 Need=1≤Work=1；P0 需要 2，必須等 P1 歸還資源。"
  },
  {
    "id": "08-3",
    "chapter": 8,
    "title": "Deadlock Detection 與 Recovery",
    "question": "Deadlock Detection 比較 Work 的是？",
    "choices": [
      "目前 Request",
      "所有最大 Max",
      "程序的 Arrival Time"
    ],
    "correct": 0,
    "explanation": "偵測關注當下未滿足請求，而非最大未來需求。"
  },
  {
    "id": "09-1",
    "chapter": 9,
    "title": "連續配置與 Fragmentation 手算",
    "question": "若總空間 500 KB 分成 200 和 300 KB，連續需求 400 KB 無法放入，是？",
    "choices": [
      "Internal Fragmentation",
      "External Fragmentation",
      "TLB Hit"
    ],
    "correct": 1,
    "explanation": "總量足夠但最大連續 hole 不足，是外部碎片。"
  },
  {
    "id": "09-2",
    "chapter": 9,
    "title": "Paging、Offset 與頁表大小",
    "question": "VA=2500、page size=1024、page 2 對應 frame 5，PA？",
    "choices": [
      "5572",
      "2500",
      "5120"
    ],
    "correct": 0,
    "explanation": "Offset=452，PA=5×1024+452=5572。"
  },
  {
    "id": "09-3",
    "chapter": 9,
    "title": "TLB、EAT 與多層頁表",
    "question": "TLB Miss 一定會發生 Page Fault 嗎？",
    "choices": [
      "一定",
      "不一定",
      "只有 LRU 才一定"
    ],
    "correct": 1,
    "explanation": "頁面可能已在 RAM，但對應的轉譯項目不在 TLB。"
  },
  {
    "id": "10-1",
    "chapter": 10,
    "title": "Demand Paging、Page Fault 與 Copy-on-Write",
    "question": "COW 共享的頁面被其中一方寫入時？",
    "choices": [
      "直接修改所有共享者資料",
      "必要時複製成寫入者的私人頁",
      "一定終止所有行程"
    ],
    "correct": 1,
    "explanation": "COW 延遲複製直到需要寫入，以保留各行程的獨立資料語意。"
  },
  {
    "id": "10-2",
    "chapter": 10,
    "title": "FIFO、LRU、OPT、Clock 的完整手算方法",
    "question": "1 2 1 3，2 frames，LRU 最後淘汰誰？",
    "choices": [
      "1",
      "2",
      "3"
    ],
    "correct": 1,
    "explanation": "Page 1 在第三次存取中被再次使用，page 2 是最久未使用者。"
  },
  {
    "id": "10-3",
    "chapter": 10,
    "title": "Working Set、PFF、Thrashing 與核心記憶體",
    "question": "最近四次 reference 為 2 1 3 4，Working Set 大小？",
    "choices": [
      "3",
      "4",
      "10"
    ],
    "correct": 1,
    "explanation": "四個頁碼都不同，所以集合大小為4。"
  }
];
