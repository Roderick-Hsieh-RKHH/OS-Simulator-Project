# 作業系統十章教學筆記

## 講義對照補充

- Ch04：Amdahl 公式與計算例是 PDF 23–31 多核心主題的延伸補充，不是該頁段原題。
- Ch05：SMT 讓單一實體核心可同時發射不同硬體執行緒的指令；例：4 核、每核 2 個硬體執行緒，可呈現 8 個邏輯處理器。它們共享部分核心資源，效能不保證倍增。對應講義 PDF 70–73。
- Ch09：ASID 可區分不同位址空間的 TLB 項目，程序切換時不必一律清空所有項目；標籤重用、映射或權限變更仍需依架構規則失效並同步。對應講義 PDF 85–89。

依上傳講義主題整理，非逐頁翻譯。例題及問答為教學補充。

## Ch01 Introduction — 作業系統導論
講義 PDF 頁序：17–41、49–81、89–105

OS 是硬體與應用程式間的資源管理者。Interrupt 讓 CPU 回應裝置事件；同步例外則由目前指令引起。User Mode 限制特權指令，Kernel Mode 執行核心服務。多工透過切換工作提高利用率，多核心可以真正平行執行。

例題：當鍵盤送出中斷，CPU 保存必要狀態、執行處理程式，再恢復工作。

問：單核心能否同時執行兩條不同執行緒的指令？

答：在本課程的單核心單執行流模型中，不能；可交錯執行形成 concurrency。

### 重點名詞與運作細節

**電腦系統的四個組成**：Hardware 提供運算、記憶體與 I/O 資源；OS 管理資源；Application 使用服務；User 提出需求。OS 同時是 resource allocator 與 control program。

**Interrupt、Trap 與 I/O**：Interrupt 通常來自外部裝置；同步例外由指令觸發。裝置控制器完成 I/O 後可通知 CPU，避免 CPU 不斷輪詢。DMA 可減少 CPU 搬移大量資料的負擔。

**多工與保護**：多工讓等待 I/O 的工作不必一直佔用 CPU；Timer 中斷可讓核心重新取得控制權。使用者程式不可直接執行特權指令。

**儲存階層**：Registers、Cache、Main Memory、Secondary Storage 在速度、容量、成本及持久性上有不同取捨。Cache 保存可能重複使用的資料。

## Ch02 Operating-System Structures — 作業系統結構
講義 PDF 頁序：15–59、64–87

CLI、GUI 等介面供使用者操作。API 是程式使用的介面，並非每次 API 呼叫都進入核心。System Call 經由受控入口切換到 Kernel Mode，由核心檢查參數並執行服務。Monolithic Kernel 將多數服務置於核心；Microkernel 將部分服務移至使用者空間。Linker 解決符號參照，Loader 載入程式。

例題：open() 可經函式庫包裝發出系統呼叫；回傳檔案描述符或錯誤。

問：API 與 System Call 是否完全相同？

答：否，API 可能完全在使用者空間處理，也可能封裝系統呼叫。

### 重點名詞與運作細節

**系統服務**：程式執行、I/O、檔案操作、通訊、錯誤偵測、資源配置與保護是常見 OS 服務。System Call 是受控進入核心的方式。

**系統呼叫參數**：可使用暫存器、記憶體區塊位址或堆疊傳遞參數；實際 ABI 由架構與系統決定。核心仍必須驗證使用者提供的參數。

**Linker 與 Loader**：編譯器將程式轉成目的碼；Linker 解決跨模組符號；Loader 將可執行映像映射到記憶體並準備執行。

**核心架構比較**：單體核心通常直接呼叫核心服務；微核心強調隔離與訊息傳遞，可能付出 IPC 成本。模組化可提供可擴充性。

## Ch03 Process Management — 行程管理
講義 PDF 頁序：5–45、50–85

Program 是被動的程式；Process 是執行中的實體。PCB 記錄狀態、暫存器及排程資訊。New、Ready、Running、Waiting、Terminated 是典型狀態。Context Switch 保存與恢復狀態，本身不完成使用者工作。IPC 可透過 Shared Memory 或 Message Passing。

例題：Running 遇到 I/O 進入 Waiting，I/O 完成後進 Ready，並非直接保證獲得 CPU。fork 建立子行程，exec 替換程式映像。

問：Ready 和 Waiting 有何差別？

答：Ready 等 CPU；Waiting 等待事件或資源。

### 重點名詞與運作細節

**Process 記憶體配置**：Text 放指令、Data 放全域與靜態資料、Heap 供動態配置、Stack 保存函式呼叫狀態。PCB 是核心管理程序的資料結構，不是程式本身。

**狀態轉移**：New → Ready → Running；時間片用完可由 Running 回 Ready；等待 I/O 由 Running 到 Waiting；事件完成由 Waiting 回 Ready；結束進 Terminated。

**Context Switch**：保存舊執行者的 PC、暫存器與必要狀態，再恢復新執行者。排程器負責選擇，dispatcher 負責交付 CPU。

**IPC 與程序操作**：fork 建立子程序；exec 替換映像；wait 可等待子程序結束；exit 終止。Shared Memory 需要同步；Message Passing 使用 send/receive。

## Ch04 Threads & Concurrency — 執行緒與並行
講義 PDF 頁序：3–25、33–65、73–99

Thread 是排程與執行的基本單位；同一 Process 的 Threads 共享程式碼、資料與資源，但各自有 PC、registers、stack。Concurrency 是交錯進展，Parallelism 是同時執行。Many-to-one、One-to-one、Many-to-many 描述使用者與核心執行緒映射。Thread pool 重用執行緒。

例題：兩個 Thread 同讀共享 counter=0，分別加一再寫回，就可能丟失更新。

問：為何 Thread 各自需要 stack？

答：各自的函式呼叫、區域變數與返回位址不能混在一起。

### 重點名詞與運作細節

**共享與私有資源**：Threads 共用 address space 及檔案等資源，各自持有執行狀態。共享使通訊方便，也可能引起 race condition。

**多核心程式設計**：Data parallelism 將同一工作分到不同資料；Task parallelism 讓不同工作同時執行。切分、平衡、資料依賴與測試是設計挑戰。

**Thread mapping**：Many-to-one 在單一核心執行緒上管理多個使用者執行緒；One-to-one 為每個使用者執行緒提供核心執行緒；Many-to-many 可多對多映射。

**Thread libraries 與取消**：Pthreads 提供建立、等待及同步執行緒的介面。Thread pool 重用工作者；deferred cancellation 在適當取消點處理取消，較容易維持資源一致性。

## Ch05 CPU Scheduling — CPU 排程
講義 PDF 頁序：3–43、49–73

CPU-bound 通常有長 CPU burst；I/O-bound 通常有較短 CPU burst。FCFS 依到達順序，SJF 非搶先選最短 burst，SRTF 選最短剩餘時間，RR 按 quantum 輪流。Priority Scheduling 可能造成 starvation，可用 aging 改善。指標：利用率、吞吐量、等待、回應、週轉時間。

例題：P1=(0,5)、P2=(1,3)、P3=(2,1)。FCFS 執行 P1 0–5、P2 5–8、P3 8–9；等待分別 0、4、6，平均 10/3。

問：RR 的 quantum 越小越好嗎？

答：不一定，回應通常改善但切換成本可能增加；本模擬器忽略切換成本。

### 重點名詞與運作細節

**排程發生時機**：Running→Waiting、Running→Ready、Waiting→Ready、Terminated 是講義列出的四種時機。非搶先排程在執行者阻塞或結束才重新選擇；搶先允許核心收回 CPU。

**FCFS 與 SJF**：FCFS 容易實作但長工作可能造成 convoy effect。SJF 使用預測或已知 burst；在同時可用的一批工作中，短工作先做可降低平均等待。SRTF 允許較短剩餘工作搶先。

**RR 與 Priority**：RR 在 quantum 到期時將未完成工作送回 ready queue。Quantum 很大時趨近 FCFS；很小時可能增加 context switch。Priority 需要定義優先權方向及平手規則；aging 可降低飢餓。

**五項指標**：CPU utilization=busy/total；throughput=完成數/觀察時間；turnaround=完成−抵達；waiting=ready queue 等待總和；response=首次執行−抵達。本模型每個程序只含一個 CPU burst，因此 waiting=turnaround−burst。

## Ch06 Synchronization Tools — 同步工具
講義 PDF 頁序：5–31、32–42、81–108（PDF實際頁序）

Race Condition 使結果依交錯順序而異。Critical Section 解法需滿足 mutual exclusion、progress、bounded waiting。Peterson 解法假設兩個執行者及適當記憶體順序；原子 Test-and-Set、CAS 可支援鎖。Mutex 保護臨界區，Semaphore 以原子 wait/signal 控制資源與順序；Monitor 封裝共享狀態及同步。

例題：counter++ 拆成 LOAD、ADD、STORE；T1 LOAD、T2 LOAD、T1 ADD、T2 ADD、T1 STORE、T2 STORE 最終為 1。Mutex 覆蓋三步才保證此案例得到 2。

問：只鎖 STORE 能否防止 Lost Update？

答：不能，兩個執行緒仍可能讀到相同舊值。

### 重點名詞與運作細節

**Critical Section 結構**：Entry Section 嘗試取得權限；Critical Section 存取共享資料；Exit Section 釋放；Remainder Section 執行其餘工作。Mutual exclusion、progress、bounded waiting 是三項要求。

**Peterson 與硬體原子操作**：Peterson 使用 flag 與 turn 協調兩個執行者，但需要正確記憶體順序。Test-and-Set 或 CAS 是原子 read-modify-write，可用來建構鎖；反覆測試可能 busy waiting。

**Mutex 與 Semaphore**：Mutex 表達獨占權；semaphore 可表示資源數量或事件順序。wait 與 signal 必須原子化。阻塞式等待可避免一直占用 CPU，但需要排程與喚醒成本。

**Monitor 與活性**：Monitor 封裝共享資料並控制進入；condition variable 支援等待與通知。互斥只解決同時進入，不自動保證沒有 deadlock 或 starvation。

## Ch07 Synchronization Examples — 經典同步問題
講義 PDF 頁序：5–31

Bounded Buffer 使用 empty、full、mutex：先等待空位或資料，再取得互斥鎖。Readers-Writers 允許多讀者，但寫者須獨占；策略不同可能導致飢餓。Dining Philosophers 若人人持有一支叉子並等另一支，可能死結。

例題：容量 3 的 buffer：empty=3、full=0；生產一件後 empty=2、full=1；消費後恢復。

問：為何不能在持有 buffer mutex 時等待 full？

答：如果 buffer 空，producer 可能無法取得 mutex 放入資料，形成無法前進的狀態。

### 重點名詞與運作細節

**Producer–Consumer**：empty 表示空位，full 表示資料數量，mutex 保護 buffer。生產前 wait(empty)，消費前 wait(full)；取得 mutex 後操作，再釋放並 signal 對方。

**Readers–Writers**：允許多個 reader 同時讀取，但 writer 需要獨占。常見方案用 read_count 搭配鎖協調首位與末位讀者；讀者優先可能讓 writer 飢餓。

**Dining Philosophers**：每位哲學家需要兩支叉子。如果所有人先拿左叉，便可能形成循環等待。固定資源取得順序、限制同時取叉者數量或 monitor 都可作為避免死結的方法。

**安全性與活性**：安全性要求不發生非法同時存取或 buffer overflow；活性要求系統能前進。只滿足一者不足以保證正確。

## Ch08 Deadlock — 死結
講義 PDF 頁序：5–57

四個必要條件：互斥、持有並等待、不可搶占、循環等待。Prevention 破壞至少一條件；Avoidance 在分配前檢查安全性；Detection 找出已發生的死結，Recovery 再終止或回收資源。Banker 安全性演算法使用 Need=Max−Allocation，反覆找 Need≤Work 的程序並釋放其 Allocation。

例題：T1 持 A 等 B，T2 持 B 等 A。若每資源只有一個實例，這個等待循環表示死結。

問：Unsafe state 一定已 deadlock 嗎？

答：不一定，只是無法保證存在讓所有程序完成的安全序列。

### 重點名詞與運作細節

**四個必要條件**：Mutual exclusion、hold and wait、no preemption、circular wait。四個同時成立才可能出現死結；破壞其中一項是 prevention 的基礎。

**Resource Allocation Graph**：程序→資源為 request，資源→程序為 assignment。沒有 cycle 則無 deadlock；資源只有一個實例時 cycle 表示 deadlock，多實例時僅表示可能。

**Banker 安全性**：Available 為可用量，Max 為最大需求，Allocation 為已分配，Need=Max−Allocation。逐一找 Need≤Work 的程序，模擬完成並歸還 Allocation，全部完成即找到安全序列。

**避免、偵測與回復**：Avoidance 在分配前測試狀態是否安全；Detection 在執行期間檢查等待；Recovery 可終止程序或搶占可回收的資源，須考慮回復成本。

## Ch09 Memory Management — 主記憶體管理
講義 PDF 頁序：3–31、41–91、101–121

Logical Address 由 CPU 產生，MMU 轉換為 Physical Address。Contiguous Allocation 可能造成外部碎片；Paging 將虛擬空間分頁、實體空間分框，可能有內部碎片。Page Table 記錄映射，TLB 快取部分映射。TLB miss 不等於 Page Fault。

例題：Page size=1024，邏輯位址 2500：page=2、offset=452；若 page 2 對應 frame 5，實體位址=5572。

問：為何 Paging 可減少外部碎片？

答：每頁可放入任意空閒且等大小的 frame，不要求整個程序連續配置。

### 重點名詞與運作細節

**位址與保護**：Base/Limit 模型檢查合法範圍並做轉譯；MMU 負責硬體地址映射。Compile-time、load-time、execution-time binding 的可重定位性不同。

**連續配置與碎片**：First Fit 選第一個可容納區塊，Best Fit 選最小可容納區塊，Worst Fit 選最大區塊。外部碎片是零散空洞；內部碎片是已配置區塊內未使用空間。

**Paging 與位址計算**：page size=2^k 時，低 k bits 為 offset。page table 將 page number 映射成 frame number，offset 不變。64 頁×1024B 的邏輯空間需 16 bits；32 frames×1024B 的實體空間需 15 bits。

**TLB 與頁表**：TLB 快取頁表項目，miss 時仍可能從 RAM 中的 page table 找到映射。階層式頁表可避免為大量未使用的位址配置完整平面頁表。

## Ch10 Virtual Memory — 虛擬記憶體
講義 PDF 頁序：3–17、25–33、41–63、73–97

Demand Paging 在頁面需要時載入。合法頁不在 RAM 時觸發 Page Fault；若無空 frame 需選 victim，dirty page 可能須寫回。FIFO 淘汰最早載入者，LRU 淘汰最久未使用者，OPT 淘汰最晚才會再次使用者，Clock 以 reference bit 近似 LRU。Copy-on-Write 延後複製；Thrashing 是頻繁換頁使有效工作下降。

例題：序列 1 2 3 4 1 2 5 1 2 3 4 5，FIFO 在 3 frames 有 9 faults，4 frames 有 10 faults（Belady 異常）。

問：OPT 為何通常只作比較基準？

答：真實系統通常無法預知完整未來存取序列。

### 重點名詞與運作細節

**Demand Paging 與 Fault**：合法虛擬頁不在 RAM 時，核心找空 frame 或選 victim，必要時寫回 dirty page，載入所需頁面、更新 page table，再重啟指令。非法存取不是正常 demand paging。

**FIFO、LRU、OPT**：FIFO 按載入先後；LRU 按上次存取時間；OPT 比較未來下一次存取距離。初始 frames 為空，每次首次載入也計為 fault。

**Clock 與 Belady**：Clock 的 reference bit 在存取時設 1，置換掃描遇 1 清除並前進，遇 0 選為 victim。FIFO 可能出現 Belady 異常，LRU 與 OPT 在標準固定參考序列模型下不會。

**EAT、COW 與 Thrashing**：有效存取時間可用 (1−p)×memory time + p×fault service time（後者包含完整 fault 路徑）。COW 在寫入時才複製共享頁。Working set 超過可供分配的 frames 時，頻繁換頁可能使 CPU 利用率下降。


# V4 詳細補充教學
以下依十章主題展開；數字例題、模型假設與推導為自行編寫的教學補充，不是講義逐字翻譯。

## Ch01 深入講解

### Interrupt / Polling / DMA
- 觀念：Polling 由 CPU 反覆讀取裝置狀態；Interrupt 由裝置通知 CPU。DMA 讓控制器直接搬移資料，CPU 負責設定傳輸並處理完成事件。
- 運作：CPU 發出 I/O → 裝置處理 → DMA 搬移資料 → 完成中斷 → 核心處理 → 恢復執行。
- 例題／易錯：若每次輪詢消耗 2 個時間單位，輪詢 50 次即消耗 100 單位；中斷方式則需計入中斷處理成本，不能單憑此數字判定整體速度。

### Dual Mode 與 Timer
- 觀念：User mode 不得任意執行特權指令；kernel mode 可管理硬體與頁表。Timer 可防止使用者程式永久占用 CPU。
- 運作：使用者提出系統呼叫 → 硬體受控進入核心 → 驗證權限與參數 → 服務 → 返回。
- 例題／易錯：系統呼叫是否一定造成 process switch？不一定，模式切換可在同一個 process 內完成。

### Multiprogramming / Multitasking / SMP
- 觀念：多元程式提高 CPU 利用率；時間分享讓互動工作取得 CPU；SMP 的多個處理器由同一 OS 協調。
- 運作：單核工作 A 等 I/O 時換 B；雙核可讓 A、B 真正同時執行。
- 例題／易錯：若兩個獨立 CPU 工作各需 5 秒，理想雙核心可在 5 秒完成，單核心需 10 秒；實際仍有排程及共享資源成本。

### Caching 與一致性
- 觀念：快取保存較可能再次使用的資料，利用時間與空間區域性。多層快取須處理資料一致性。
- 運作：讀取先查快取，miss 再到下一層，取得後更新快取。
- 例題／易錯：Hit 率 90%，hit 2 ns，miss 額外 80 ns，平均 2+0.1×80=10 ns（補充簡化模型）。

## Ch02 深入講解

### System Call 類別
- 觀念：行程控制、檔案管理、裝置管理、資訊維護、通訊與保護是常見系統呼叫類別。
- 運作：例如 read：應用程式呼叫函式庫 → 核心驗證描述符與緩衝區 → 取得資料 → 回傳讀取量。
- 例題／易錯：read 回傳 3 不代表讀完要求的 10 bytes；程式應依實際回傳值處理。

### API、ABI 與參數
- 觀念：API 描述程式可使用的介面，ABI 描述二進位呼叫約定；系統呼叫編號及參數位置依平台而異。
- 運作：將編號與參數放到指定位置，再執行受控核心入口。
- 例題／易錯：同名 API 在不同 OS 上可以有不同實作，不能假設系統呼叫編號相同。

### Linker / Loader
- 觀念：編譯生成目的碼，linker 解決符號與 relocation，loader 建立執行映像；動態連結可在載入或執行期間解析。
- 運作：a.o 呼叫 b.o 的函式，linker 解析符號後產生執行檔；loader 建立位址空間。
- 例題／易錯：未定義符號通常是連結問題，而非 CPU 排程錯誤。

### OS 結構
- 觀念：Monolithic、Layered、Microkernel、Modules、Hybrid 的服務位置和通訊方式不同。
- 運作：微核心將部分服務移到使用者空間，透過 IPC 溝通；模組化核心可載入擴充元件。
- 例題／易錯：微核心隔離較強不代表必然更快；比較須考量 IPC、切換及實作成本。

## Ch03 深入講解

### PCB 與 Context Switch
- 觀念：PCB 包含 process state、PC、register、排程、記憶體及 I/O 等資訊。
- 運作：保存 A 的 PC/register → 更新 PCB → 選 B → 恢復 B → 執行 B。
- 例題／易錯：Context switch 不等於 mode switch；核心可能進入後仍回同一行程。

### Process State
- 觀念：Ready 等 CPU，Waiting 等 I/O 或事件，Running 正在執行。
- 運作：New→Ready→Running→Waiting→Ready→Running→Terminated。
- 例題／易錯：I/O 完成後先進 Ready；是否立即搶先取決於排程政策。

### fork / exec / wait
- 觀念：fork 建立子行程；父端取得子 PID、子端取得 0，失敗回傳負值；exec 成功時替換映像而不返回。
- 運作：父行程 fork → 子行程 exec → 父行程 wait → 子行程 exit → 父收取狀態。
- 例題／易錯：一次成功 fork 後兩個行程皆會從 fork 返回處繼續；不保證父先執行。

### IPC
- 觀念：共享記憶體可直接交換資料，但需同步；訊息傳遞使用 send/receive，可能阻塞或非阻塞。
- 運作：Producer 寫入 shared buffer，Consumer 讀取；以 semaphore 協調空位與資料。
- 例題／易錯：共享記憶體不會自動保證 counter++ 原子性。

## Ch04 深入講解

### Thread 資源分配
- 觀念：同一 process 的 threads 共享 code、data、heap、開啟檔案，各自保存 stack、PC、register。
- 運作：T1 進函式時將返回位址放入自己的 stack；T2 可同時執行另一函式。
- 例題／易錯：共享 heap 不代表每個區域變數都共享；仍須注意指標指向共享資料的情況。

### Concurrency / Parallelism
- 觀念：Concurrency 是多工作交錯進展；parallelism 是同時執行。Data parallelism 分資料，task parallelism 分工作。
- 運作：四核心可將 100 筆獨立資料分成四組各 25 筆。
- 例題／易錯：若 20% 工作不可平行，4 核理想加速 1/(0.2+0.8/4)=2.5 倍（Amdahl）。

### Thread Mapping
- 觀念：Many-to-one 的多個 user threads 對一 kernel thread；one-to-one 各自映射；many-to-many 多對多。
- 運作：Many-to-one 模型中，阻塞式核心呼叫可能阻塞所有映射到同一 kernel thread 的工作。
- 例題／易錯：One-to-one 可多核心平行，但有核心資源及管理成本。

### Thread Library 與 Pool
- 觀念：Pthreads 是 POSIX thread API；thread pool 預先建立工作者、使用工作佇列分派。
- 運作：提交任務 → 入 queue → worker 取任務 → 完成 → 回到等待。
- 例題／易錯：Pool 過大不必然加速，可能造成切換與鎖競爭。

## Ch05 深入講解

### Scheduling Criteria
- 觀念：CPU utilization 越高、throughput 越大通常越好；waiting、turnaround、response 通常越小越好。
- 運作：CT=完成時間；TAT=CT−AT；WT=TAT−BT；RT=首次開始−AT。此式假設每個工作只有 CPU burst。
- 例題／易錯：P1 AT=2 BT=4，首次開始=5、完成=11：TAT=9、WT=5、RT=3。

### FCFS / SJF / SRTF
- 觀念：FCFS 按到達順序；非搶先 SJF 從 ready queue 選最短 burst；SRTF 比剩餘時間並可搶先。
- 運作：P1(0,5), P2(1,2)：FCFS 與非搶先 SJF 都先 P1；SRTF 於 t=1 改跑 P2，t=3 回 P1。
- 例題／易錯：SJF 不可選尚未到達的工作。SRTF 的 P1 完成 7、P2 完成 3，WT 分別 2、0。

### Round Robin
- 觀念：每個 ready process 最多使用 q 時間單位；未完成則移到隊尾。q 太大接近 FCFS，太小使切換頻繁。
- 運作：P1(0,5), P2(0,3), q=2：P1 0–2、P2 2–4、P1 4–6、P2 6–7、P1 7–8。
- 例題／易錯：P1 WT=8−5=3，P2 WT=7−3=4，平均 3.5。

### Priority / Aging / MLQ / MLFQ
- 觀念：Priority 可搶先或非搶先；低優先工作可能 starvation，aging 可逐漸提高其優先權。MLQ 固定分類，MLFQ 可依行為移動佇列。
- 運作：例如高層 RR q=2，未完成工作降到低層；這是補充示例而非唯一規格。
- 例題／易錯：Priority 數字方向需先定義；本實驗數字越小越優先。

### Thread / SMP Scheduling
- 觀念：PCS 是同 process 內競爭，SCS 是全系統競爭；SMP 可使用共同 queue 或 per-core queue。
- 運作：Per-core queue 減少共用鎖競爭，但需 load balancing 避免某核空閒。
- 例題／易錯：Processor affinity 可提高快取重用；遷移工作可能降低區域性。

## Ch06 深入講解

### Race Condition 與三條件
- 觀念：共享資料的結果依執行順序變動。Critical-section 解法要求 mutual exclusion、progress、bounded waiting。
- 運作：counter++ 分成 LOAD、ADD、STORE；兩者先讀 0，各自寫 1 就遺失一次更新。
- 例題／易錯：保護 STORE 而不保護 LOAD/ADD 不足以避免 Lost Update。

### Peterson Solution
- 觀念：兩工作使用 flag 表示進入意圖，turn 決定衝突時讓誰先走。經典證明假設適當的記憶體順序。
- 運作：flag[i]=true; turn=j; while(flag[j] && turn==j) 等待；CS 完成後 flag[i]=false。
- 例題／易錯：現代硬體/編譯器重排下不能直接以一般變數當成安全實作。

### Hardware Atomic / Mutex
- 觀念：Test-and-set、compare-and-swap 是原子讀改寫操作；mutex 的 lock/unlock 保護臨界區。
- 運作：取得鎖成功才可 LOAD→ADD→STORE；其他工作等待，釋放後再競爭。
- 例題／易錯：Spinlock 忙等，適合某些短等待場景；阻塞式 mutex 可讓出 CPU。

### Semaphore
- 觀念：wait 與 signal 必須原子；counting semaphore 表示資源數量，binary semaphore 取 0/1 概念。
- 運作：S=2：兩個 wait 成功使用資源，第三個 wait 等待，signal 後可喚醒。
- 例題／易錯：不同實作可能用負值記錄等待者；不可將所有 semaphore 都當成具有 owner 的 mutex。

### Monitor / Liveness
- 觀念：Monitor 封裝共享資料及操作，condition variable 的 wait 釋放 monitor lock，喚醒後重新競爭（常見 Mesa 語意）。
- 運作：while(!condition) wait(); 條件滿足才進行操作。
- 例題／易錯：signal 不一定立刻使條件保持為真，故常需 while 重查。Deadlock 與 starvation 皆屬 liveness 問題。

## Ch07 深入講解

### Bounded Buffer
- 觀念：empty 初值 N，full 初值 0，mutex 初值 1。Producer 先 wait(empty)，Consumer 先 wait(full)。
- 運作：N=3：生產兩次後 empty=1 full=2；消費一次後 empty=2 full=1。
- 例題／易錯：若先鎖 mutex 再等待 empty，滿 buffer 時 consumer 無法進入，可能死結。

### Readers–Writers
- 觀念：多 Reader 可並行，Writer 須獨占。第一個 reader 取得 rw_mutex，最後一個釋放；read_count 由 mutex 保護。
- 運作：R1 進入→R2 進入→W 等待→R1 離開→R2 離開→W 可取得鎖。
- 例題／易錯：Reader 優先方案可能使 writer starvation，互斥正確不代表公平。

### Dining Philosophers
- 觀念：五個哲學家競爭五支筷子；每人需要相鄰兩支。
- 運作：所有人先拿左筷，再等右筷，形成循環等待。按全域編號由小到大拿取可消除循環。
- 例題／易錯：另一策略限制最多四人同時競爭，仍需注意飢餓及實作公平性。

## Ch08 深入講解

### 四個必要條件
- 觀念：Mutual exclusion、hold and wait、no preemption、circular wait 必須同時成立才可能死結。
- 運作：T0 持 A 等 B；T1 持 B 等 A。若資源單實例且無外部釋放，形成死結。
- 例題／易錯：破壞任一必要條件即可預防；四條件存在不表示所有時刻都死結。

### Resource Allocation Graph
- 觀念：Process→Resource 是 request；Resource→Process 是 assignment。
- 運作：單實例資源的循環表示死結；多實例有循環僅表示可能。
- 例題／易錯：偵測死結須區分資源實例數以及尚未滿足的請求。

### Banker Safety Algorithm
- 觀念：Need=Max−Allocation；Work=Available。找 Need≤Work 的未完成工作，假設其完成並歸還 Allocation。
- 運作：Available=(1)，P0 Allocation=1 Max=2，P1 Allocation=1 Max=3。Need=(1,2)，先 P0 Work=2，再 P1 Work=3，安全。
- 例題／易錯：Unsafe 不是已死結；代表不能保證所有最大需求都能完成。

### Request / Detection / Recovery
- 觀念：避免法在配置前檢查安全；偵測法允許死結後再檢查；復原可終止工作或搶回可復原資源。
- 運作：Request≤Need 且 Request≤Available 後暫配，再安全檢查，不安全則回復。
- 例題／易錯：不能將所有資源都強制搶回，例如不可逆 I/O 操作。

## Ch09 深入講解

### Address Binding / MMU
- 觀念：位址可在 compile、load 或 execution time 綁定；MMU 執行邏輯至實體位址映射。
- 運作：簡化 base/limit：logical=120, base=1000, limit=500，physical=1120。
- 例題／易錯：logical=500 超界，因合法範圍 0 至 499。

### First / Best / Worst Fit
- 觀念：First 選第一個足夠洞；Best 選最小足夠洞；Worst 選最大洞。
- 運作：Holes=100,500,200,300,600；配置 212：First 用 500 剩 288；Best 用 300 剩 88；Worst 用 600 剩 388。
- 例題／易錯：總剩餘容量足夠仍可能沒有單一足夠大的洞，即外部碎裂。

### Paging
- 觀念：Page 與 frame 同大小；頁表映射 page number→frame number；offset 不變。
- 運作：page size=1024，logical=2500，p=2、d=452；若 frame=5，physical=5572。
- 例題／易錯：Paging 消除一般分頁配置的外部碎裂，最後一頁可能有內部碎裂。

### TLB / EAT
- 觀念：TLB 快取頁表項目；TLB miss 不一定是 page fault。簡化單層頁表查詢模型。
- 運作：TLB=10 ns、memory=100 ns、hit=80%：EAT=0.8×110+0.2×210=130 ns。
- 例題／易錯：必須先確認題目是否將 TLB 查詢與記憶體存取並行，以及是否計入 page fault。

### Page Table / Swapping
- 觀念：多層頁表可避免為稀疏位址空間配置所有低層頁表；hashed/inverted page table 使用不同索引方式。
- 運作：32-bit 虛擬位址、4 KiB page：offset 12 bits，page number 20 bits，單層共 2^20 項。
- 例題／易錯：若每項 4 bytes，單層頁表 4 MiB；多層頁表實際用量依配置而定。

## Ch10 深入講解

### Demand Paging / Page Fault
- 觀念：合法但不在 RAM 的頁面，存取時引發 page fault；OS 查驗位址、配置 frame、必要時置換、讀入頁面、更新頁表、重新執行。
- 運作：非法位址則不能單純載入頁面解決；合法缺頁與保護違例需區分。
- 例題／易錯：簡化 EAT=(1−p)×memory+p×fault service；若 100 ns、8 ms、p=0.001，EAT=8099.9 ns。

### FIFO / OPT / LRU
- 觀念：FIFO 淘汰最早載入，OPT 淘汰最晚再使用，LRU 淘汰最久未使用。
- 運作：Frames=2，序列 1 2 1 3：FIFO 淘汰 1；LRU 淘汰 2；皆為 3 faults。
- 例題／易錯：Hit 不代表重新入 FIFO queue；OPT 需要未來資訊，主要作比較基準。

### Second Chance / Clock / Counting
- 觀念：Clock 遇 reference bit=1 就清零前進，遇 0 淘汰；LFU 選最少次數，MFU 選最多次數。
- 運作：若 pointer 指向 bit=1,1,0 的三格，先清前兩格，再替換第三格。
- 例題／易錯：Counting 的計數範圍與同次數策略需事先明定；本實驗採駐留期間計數、FIFO tie-break。

### Belady / Frame Allocation
- 觀念：FIFO 不具 stack property，增加 frame 可能增加 faults；LRU 與 OPT 在標準模型下具 stack property。
- 運作：1 2 3 4 1 2 5 1 2 3 4 5：FIFO 3 frames=9，4 frames=10。
- 例題／易錯：Global replacement 可跨行程取 frame；local replacement 僅在分配給該行程的範圍內。

### Thrashing / Working Set / COW
- 觀念：缺頁頻繁使系統忙於換頁；working set 估計近期活躍頁，PFF 以缺頁率調整配置。COW 共享唯讀頁直到寫入時複製。
- 運作：窗口最近 4 次 2 3 2 5，working set={2,3,5}，大小 3。
- 例題／易錯：增加 multiprogramming degree 可能因 frame 不足反而降低 CPU utilization；COW 不等於所有頁立即複製。

## V5 程式碼與動畫補充（自編教學）

- Ch04：Amdahl 模型將序列時間固定，平行部分除以核心數；工作台可改參數比較理想加速比。
- Ch05：RR 每次從就緒佇列取首項，執行至時間片耗盡或完成。MLFQ 則將新工作置於最高層，耗盡時間片降層，高層工作抵達可搶先。程式碼動畫顯示 dispatch 時的佇列與執行後的剩餘量；兩者是不同時點。
- Ch06：LOAD 複製共享資料到 local，ADD 僅更新 local，STORE 才寫回共享 counter。Mutex 模型在 LOAD 前取得鎖，STORE 後釋放；阻擋步驟不推進 PC。以兩個模式比較 Lost Update。
- Ch08：死結偵測使用目前 Request 而非最大 Need。先以 Available 初始化 Work；逐一找可完成者並歸還 Allocation。沒有可完成者後，尚未完成且持有資源的程序為偵測結果。
- Ch09：TLB LRU 追蹤以由舊到新的順序維護有限快取；命中只更新順序，未命中且滿載時移除最舊項目。本模型不模擬實際硬體 TLB 或缺頁處理。
- Ch10：LRU 比較最近使用時間而非最早載入時間；Working Set 取最近 W 次存取的不同頁碼集合，大小反映近期局部性。

動畫工作台 `code/index.html` 提供八組固定測資、播放、暫停、前後步及變數快照；高亮虛擬碼表示概念對應，不是實際 JavaScript debugger。下方可展開實際核心原始碼。自訂測資請回到各模擬器。


## V5.3 — 程式碼動畫優先與視覺學習
三項必做模擬器改為左側程式碼、右側狀態動畫工作台，支援小步、跨區段前後步及連續播放；原結果表、核心演算法與自訂測資保留。同步實驗可回看操作歷史。十章教材新增 140 個圖解入口、82 組不同教學情境、329 個動畫階段，含白話比喻、原創 SVG 圖解、狀態卡、播放與完整文字流程。詳見 VISUAL_GUIDE.md。補充案例是教學模型，非逐頁翻譯。核心演算法回歸 70 項通過；Chromium 單檔內容測試 36 組檢查通過（6 原核心、22 導覽與舊工作台、8 新工作台與教材），紀錄見 tests/v5.3-*.txt。測試曾發現手機教材長字串溢出，修正換行後通過。未部署 GitHub Pages。使用最外層 index.html 或 OS-Lab-Offline.html；更新網站需上傳完整資料夾內容，保留相對路徑。
