# OS Lab V5.3｜十章圖解與動畫文字版

共 82 個不同的圖解案例。此筆記對應網站中「白話理解／圖解動畫」，可離線閱讀。
原講義的專有名詞與章節順序沿用既有學習中心；比喻、流程圖、具體數字與狀態是為教學重新設計的簡化例子，不是講義圖像逐頁重製。頁碼以 PDF 實際頁序為主，參考 LECTURE_MAP.md。

## Ch01 作業系統導論

### 電腦系統四層架構

**白話理解：** 把電腦想成餐廳：使用者是客人、應用程式是點餐員、OS 是管理廚房的經理、硬體是爐具與食材。應用程式不應直接任意占用資源，必須經由 OS 協調。

1. **使用者提出需求** — User=按下儲存；App=等待命令。人只知道想儲存檔案，不必知道磁碟位址。
2. **應用程式請求** — App=write()；OS=等待服務。程式利用 API 或系統呼叫向 OS 申請檔案服務。
3. **OS 管理資源** — Kernel=檢查權限、排程 I/O；Disk=等待。核心決定資源分配與存取方式，同時控制操作是否合法。
4. **硬體完成** — Disk=寫入完成；App=收到結果。硬體執行實際操作，OS 將結果交回應用程式。

### Interrupt、Trap 與 I/O

**白話理解：** 中斷像店員送餐時按鈴，CPU 不需要不斷跑去廚房看餐好了沒；Trap／同步例外則像目前執行的動作本身觸發通知。I/O 中斷、Polling 與 DMA 解決的是不同層面的問題。

1. **CPU 正在工作** — CPU=執行 A；裝置=處理 I/O。A 或其他程式可先執行；不必一直等裝置。
2. **裝置通知** — IRQ=送出；CPU=收到中斷。CPU 在適當時機保存必要的執行上下文並轉入處理常式。
3. **核心處理** — ISR=確認事件；等待者=可變 Ready。核心處理裝置狀態並可能喚醒等待 I/O 的工作。
4. **返回執行** — CPU=恢復或重新排程；IRQ=處理完成。不一定切換至其他 process；若需重新排程，選擇合適的就緒工作。

### Polling、Interrupt、DMA

**白話理解：** Polling 是反覆問「好了沒」，Interrupt 是對方完成後通知你，DMA 是請搬運工直接把一批資料送到倉庫。DMA 減少 CPU 搬移資料的工作，但資料搬運仍需時間。

1. **設定傳輸** — CPU=設定來源、目的、長度；RAM=空區域。核心或驅動程式先配置裝置與 DMA 傳輸參數。
2. **資料搬運** — DMA=Device → RAM；CPU=可執行其他工作。DMA 控制器進行區塊搬運，CPU 不必為每個資料項執行複製。
3. **完成中斷** — DMA=完成；IRQ=通知 CPU。裝置或控制器通常透過完成事件通知核心。
4. **確認結果** — Kernel=檢查狀態；App=可使用資料。CPU 處理完成通知，等待者可繼續。Polling 是另一種等待完成方式，不等同於 DMA。

### Dual Mode 與 Timer

**白話理解：** User Mode 像住戶只能使用一般房間，Kernel Mode 像管理員可以進機房。Timer 就像管理員設定的鬧鐘，避免任何程式拿著 CPU 不肯交回。

1. **User mode** — Mode=User；App=執行普通指令。一般程式只能使用被允許的操作；不能直接執行任意特權指令。
2. **受控進入核心** — 事件=System call／Timer；Mode=Kernel。系統呼叫或中斷依硬體機制將控制交給核心。
3. **處理與檢查** — Kernel=檢查、服務或排程；Mode=Kernel。核心執行特權操作，保護其他程序與裝置。
4. **回到使用者** — Mode=User；CPU=原程序或其他程序。核心返回使用者模式。模式切換不一定等同 Context Switch。

### Multiprogramming 與 Multitasking

**白話理解：** 一個廚師等待烤箱時可以切菜，這是 Multiprogramming；每位客人輪流獲得服務是 Multitasking；兩個廚師同時做菜則是多核心的 Parallelism。

1. **工作 A 執行** — Core 0=A；B=Ready。A 暫時取得 CPU。
2. **A 等 I/O** — A=Waiting；Core 0=B。單核心不必跟著 A 等待裝置，改讓 B 執行。
3. **A 完成 I/O** — A=Ready；B=Running。排程器可在後續時機讓 A 繼續。
4. **兩核心對照** — Core 0=A；Core 1=B。不同核心可以真正同時執行；單核心交錯仍屬並行概念。

### 儲存階層

**白話理解：** 暫存器像手上正在使用的資料，Cache 像桌面，RAM 像書架，SSD 像儲藏室。越近 CPU 通常越快、越小；資料不在近處才向下一層找。

1. **CPU 查暫存器** — Register=目前運算資料；Cache=候選。暫存器是指令直接操作的極小儲存空間。
2. **查 Cache** — Cache=找資料 X；RAM=候補。Hit 可直接提供資料；Miss 通常需從下一層取得。
3. **查 RAM** — Cache=Miss；RAM=找到 X。RAM 容量較大，但 CPU 存取一般比 Cache 慢。
4. **使用持久儲存** — SSD=檔案資料；RAM=載入區域。SSD/磁碟通常容量更大且可持久保存；不代表 CPU 指令直接讀取磁碟內容。

### 快取與一致性

**白話理解：** Cache 像把常用字典放在桌面。再次查同一字（時間區域性）或附近字（空間區域性）通常更快。多核心若各自保存共享資料，還需要處理快取一致性。

1. **第一次讀 X** — Cache=空；RAM[X]=42。第一次存取可能 Miss，從較慢的記憶體載入。
2. **載入快取** — Cache[X]=42；CPU=42。把資料帶入 Cache 後才可重用。
3. **再次讀 X** — Cache[X]=42；結果=Hit。不必再到 RAM 查同一資料。
4. **另一核心寫 X** — Core 1=X→43；Core 0=可能有舊副本。硬體一致性機制維持同一記憶體位置的適當可見性；程式同步仍有必要。

### 虛擬化

**白話理解：** 虛擬機像在同一棟樓中劃分多個獨立房間，每個 Guest OS 認為自己有 CPU 與記憶體，Hypervisor 負責映射與隔離；這和虛擬記憶體不是同一概念。

1. **實體硬體** — Host=CPU、RAM、Storage；VM=未建立。多個虛擬環境共用有限的實體資源。
2. **建立虛擬機** — Hypervisor=資源配置；Guest A=vCPU、vRAM。管理者為 Guest 提供虛擬硬體。
3. **Guest 執行** — Guest A=OS A；Guest B=OS B。Guest 可以各自執行自己的 OS 和應用，底層由 Hypervisor 管理。
4. **隔離與共享** — Guest A=獨立地址空間；Host=調度實體資源。隔離提供不同系統的運作環境，但仍須正確配置，且有虛擬化成本。

### 單處理器、多核心與叢集

**白話理解：** 單處理器像一個廚師，多核心像同一餐廳多個廚師，叢集像多間互相監督的餐廳。叢集不等於單機增加核心，除了效能外，重點還包括故障接手與可用性。

1. **Single processor** — CPU=1 核；工作=交錯執行。單核心一次只有一條教學模型中的執行流。
2. **Multiprocessor / multicore** — CPU 0=A；CPU 1=B。多個運算核心可平行執行；共享資源與同步成本使效能不一定成比例增加。
3. **Asymmetric cluster** — Server A=工作；B=Standby。待機節點監控工作節點，故障時接手。
4. **Symmetric cluster** — A,B=皆工作並互相監控；A 故障→B 接手。所有節點可做工作；正確設計可維持服務並優雅降級，但故障復原仍需時間。

### 開機流程

**白話理解：** 開機時 CPU 不會直接執行 Word 或瀏覽器。先執行平台韌體，找到可以啟動的系統，載入核心，再由核心初始化裝置與使用者空間服務。此為補充的一般化流程，各平台細節不同。

1. **上電** — CPU=重置狀態；Firmware=啟動。韌體初始化必要硬體並選擇開機來源。
2. **Bootloader** — Storage=核心映像；RAM=載入區域。開機載入程式依平台規則準備核心映像及參數。
3. **Kernel 初始化** — Kernel=記憶體、排程、裝置。核心建立資源管理及初始執行環境。
4. **User space** — 登入服務／Shell=啟動；使用者=可操作。一般程式開始使用核心提供的服務。

## Ch02 作業系統結構

### OS 系統服務

**白話理解：** OS 就像有分工的總務處：執行程式、檔案讀寫、裝置操作、通訊及保護都是服務。API 是程式員使用的服務窗口，而不是每個 API 都一定直接進核心。

1. **程式需求** — App=讀取檔案；檔案=已存在。程式提出檔案開啟與讀取需求。
2. **服務請求** — API=open/read；Kernel=檢查。系統服務透過適當介面執行，核心檢查權限與參數。
3. **執行服務** — File system=定位資料；Driver=裝置 I/O。OS 可透過檔案系統、驅動程式或快取取得資料。
4. **回報** — Return=資料或錯誤；App=處理結果。錯誤亦是服務結果，程式應檢查返回值。

### API、ABI 與 System Call

**白話理解：** API 像表單，System Call 像送件進管理員的受控通道，ABI 則規定表單上的資料要放在哪裡（例如暫存器與呼叫約定）。不是每個函式呼叫都必須進入核心。

1. **呼叫 API** — App=read(fd, buf, n)；Mode=User。應用程式先使用函式庫提供的介面。
2. **準備參數** — ABI=系統呼叫號＋參數；Mode=User。依架構規範透過暫存器、記憶體等傳送參數。
3. **受控切換** — Mode=Kernel；Kernel=分派 system call。核心依呼叫號選擇處理函式、檢查權限及指標。
4. **返回結果** — Return=bytes / error；Mode=User。核心完成服務後返回，程式依結果繼續。

### Compiler、Linker、Loader

**白話理解：** 程式碼像食譜，Compiler 把食譜翻成機器可讀的指令；Linker 把各道菜需要的模組接起來；Loader 則把準備好的程式載入行程的位址空間。

1. **原始程式** — main.c=呼叫 helper()；helper.c=定義 helper()。不同來源檔可以分開撰寫。
2. **編譯** — main.o=未解析 helper；helper.o=符號定義。Compiler 產生目的碼與符號資訊。
3. **連結** — Linker=解析符號與重定位；Executable=產生。Linker 將物件檔與函式庫連結成可執行檔或共享物件。
4. **載入** — Loader=映射區段；Process=進入執行入口。Loader 準備位址空間；動態連結器可能在載入／執行期間解析共享函式庫。

### 核心結構

**白話理解：** Monolithic 像同一辦公室內直接找各部門，Microkernel 像各部門在獨立房間透過訊息往來；Layers 用上下層介面控制責任，Modules 允許動態加入核心功能。

1. **單體式** — Kernel=排程＋檔案＋驅動。核心內部呼叫通常方便且快，錯誤也可能影響更大的核心範圍。
2. **分層式** — Layer 2=服務；Layer 1=硬體介面。上層透過下層提供的服務，方便分工與除錯。
3. **微核心** — Kernel=基本機制；User services=IPC。把部分服務移到使用者空間，可能增加通訊與切換成本。
4. **模組／混合** — Kernel=核心機制；Modules=可載入服務。動態模組提供彈性，但模組仍可能在核心權限下執行。混合式結合不同取捨。

### Policy 與 Mechanism

**白話理解：** 機制是「系統可以怎麼做」，政策是「系統要選哪個」。例如 CPU 切換的機制能保存與恢復 PCB，FCFS 或 RR 則決定選誰。

1. **提供機制** — Dispatcher=保存與恢復；Scheduler=待決策。機制提供能夠切換程序的操作。
2. **政策 A** — Policy=FCFS；Next=P1。依先到先服務規則選擇。
3. **政策 B** — Policy=RR；Next=P2。同一套機制可搭配另一種選擇規則。
4. **分離效果** — Mechanism=不變；Policy=可替換。分離政策與機制有利於改良策略與維護，並非所有系統都能完全獨立替換。

### CLI、GUI、觸控介面

**白話理解：** CLI 像用文字跟櫃台說明要做什麼，GUI 像按下操作按鈕，觸控則把點擊與手勢轉換成輸入事件。不同操作介面底下仍需要作業系統服務。

1. **CLI** — User=輸入命令；Shell=解析命令。命令解譯器可執行內建命令或啟動其他程式。
2. **GUI** — User=點擊圖示；App=接收事件。圖形介面將滑鼠、鍵盤等事件交給相應程式。
3. **觸控** — User=手勢；Input stack=轉換事件。觸控硬體事件由系統與應用程式共同處理。
4. **共通服務** — App/API→OS→Hardware。不同介面讓使用者不必直接操作硬體；CLI 並不是 Kernel Mode。

## Ch03 行程管理

### Process 記憶體配置

**白話理解：** Program 是磁碟上的菜單，Process 是正在運作的餐廳。Text 是指令、Data 是全域資料、Heap 是臨時申請空間、Stack 是函式呼叫使用的暫存工作區。

1. **程式載入** — Text=machine code；Data=global/static。執行檔中的程式碼與資料被映射到位址空間。
2. **呼叫函式** — Stack=參數、區域變數、返回位址。每次函式呼叫一般建立對應的執行框架。
3. **動態配置** — Heap=malloc/new；Pointer=配置結果。需要在執行期間決定大小的資料可由 allocator 配置。
4. **函式結束** — Stack=釋放對應框架；Heap=須適當管理。Stack 與 Heap 生命周期不同，區域指標消失不等於 Heap 配置已釋放。

### Process State

**白話理解：** 把 Process 當成排隊看診的人：New 是掛號、Ready 是可以看診但排隊、Running 是正在看診、Waiting 是等待檢查結果、Terminated 是看完離開。

1. **New → Ready** — P1=Ready；Ready Queue=[P1]。OS 接納程序，但不代表已取得 CPU。
2. **Ready → Running** — P1=Running；CPU=P1。Dispatcher 將 CPU 交給被選中的工作。
3. **Running → Waiting** — P1=Waiting；事件=I/O 尚未完成。程序等待外部事件，不能只靠再次分到 CPU 就繼續。
4. **Waiting → Ready** — P1=Ready；CPU=其他工作。I/O 完成後先回就緒佇列，通常仍須等待排程。
5. **Running → Terminated** — P1=完成；資源=回收。重新取得 CPU 並完成後終止。搶先排程也可能使 Running 直接回 Ready。

### PCB 與 Context Switch

**白話理解：** PCB 像每位病人的病歷。CPU 要切換工作時，先記下目前做到哪一行、暫存器內容與狀態，下次才有辦法接續。

1. **P1 執行** — CPU PC=120；Register=7；P1=Running。CPU 內有 P1 的目前執行上下文。
2. **保存上下文** — PCB P1.PC=120；PCB P1.R=7。核心保存必要的狀態、暫存器與排程資訊。
3. **恢復 P2** — PCB P2.PC=480；CPU PC=480。載入另一程序的執行上下文。
4. **P2 執行** — P1=Ready／Waiting；P2=Running。Context Switch 本身消耗 CPU 時間；切換模式不必然切換程序。

### fork、exec、wait

**白話理解：** fork 像複製一份餐廳工作流程給新店員，parent 和 child 可以各自執行；exec 是讓當前程序換成另一份工作內容，不會因此必然建立新的 PID。

1. **fork 前** — Parent PID=100；Child=無。父程序呼叫 fork。
2. **建立子程序** — Parent 返回=101；Child 返回=0。同一個 fork 呼叫在父、子程序返回不同結果，失敗時父程序收到錯誤。
3. **Child exec** — Child PID=101；Program=新程式。成功的 exec 替換行程映像，通常不返回原程式。
4. **exit / wait** — Child=退出；Parent=wait 收到狀態。父程序可等待並回收子程序的退出狀態；先後執行順序由排程決定。

### Shared Memory 與 Message Passing

**白話理解：** IPC 像兩個辦公室溝通：Shared Memory 是共用白板、Message Passing 是傳紙條。白板速度可能較好但需要同步，紙條可以由 OS 通訊機制管理。

1. **共用記憶體建立** — P1→Shared Region；P2→Shared Region。兩程序映射到共同資料區，非所有記憶體都共享。
2. **P1 寫入** — Buffer=42；Mutex=保護區域。必須防止讀到更新中的資料或同時寫壞資料。
3. **P2 讀取** — Buffer=42；P2=取得資料。正確同步使讀者看到適當的資料。
4. **訊息傳遞對照** — P1=send(42)；P2=receive()。訊息經管道、佇列等 IPC 傳遞；不必直接共享同一塊使用者資料。

### Ready Queue 與 Wait Queue

**白話理解：** Ready Queue 是在餐廳排隊等廚師，Wait Queue 是等待食材送到才能繼續；等待 I/O 的工作不能跟就緒工作當成同一組選 CPU。

1. **就緒佇列** — Ready=[P1,P2]；Wait(Disk)=[]。兩個工作皆可被排程。
2. **P1 執行** — CPU=P1；Ready=[P2]。CPU scheduler 選工作，dispatcher 負責交接 CPU。
3. **P1 等磁碟** — CPU=P2；Wait(Disk)=[P1]。P1 需要 I/O，離開 Running 進入相應等待佇列。
4. **磁碟完成** — Wait(Disk)=[]；Ready=[P1]。I/O 完成後 P1 回 Ready，不一定立刻搶先 P2。

### 訊息通訊方式與容量

**白話理解：** 直接通訊像寫信指定收件人；間接通訊像將信放入共同信箱。Blocking 會等條件成立才返回，Nonblocking 則可先返回並回報未完成；還要考慮佇列容量。

1. **直接送出** — A=send(B,42)；B=指定收件人。Direct communication 指定對象。
2. **信箱送出** — A=send(X,42)；Mailbox X=[42]。Indirect communication 透過共同中介傳遞。
3. **阻塞接收** — Mailbox=[]；B=receive() 等待。沒有可用訊息時，blocking receive 等待。
4. **容量差異** — 0=需交會；有限=滿時可能等待；無限=理想模型。真實記憶體有限；非阻塞送出也可能因容量不足而失敗，不能假設必成功。

### Zombie 與 Orphan

**白話理解：** 子程序完成後，父程序仍需讀取退出狀態。Zombie 是已退出但尚未被回收退出資訊；Orphan 是父程序先離開、子程序仍在運作，兩者不同。

1. **父子運作** — Parent=PID 100；Child=PID 101。兩程序獨立排程。
2. **子程序退出** — Child=已結束；退出狀態=保留。若父程序尚未 wait，Unix-like 教學情境可能出現 zombie。
3. **父 wait** — Parent=wait()；Child=回收。取得退出狀態後清除相應紀錄。
4. **孤兒對照** — Parent=先退出；Child=仍執行。Unix-like 系統會重新指定管理父程序；不能把所有孤兒都稱 zombie。

## Ch04 執行緒與並行

### Thread 私有與共用資源

**白話理解：** Process 像一間工廠，Thread 像工廠內的員工。員工共用設備、倉庫與資料，但各有工作進度、暫存器和自己的工作桌（Stack）。

1. **Process 建立** — PID=100；Code/Data/Heap=共用區。Process 提供位址空間和資源。
2. **Thread 1** — TID=1；PC=120；Stack 1=私有。每個執行緒維持自己的執行狀態。
3. **Thread 2** — TID=2；PC=480；Stack 2=私有。兩個執行緒共用 process 的部分資源，但有各自的 PC/register/stack。
4. **共享資料** — Global counter=0；T1、T2=可存取。共享使溝通方便，也容易造成 Race Condition，需同步。

### Concurrency、Parallelism 與工作分割

**白話理解：** 一個廚師輪流處理兩份訂單是 Concurrency；兩個廚師同時處理是 Parallelism。Data Parallelism 是把同類工作拆成多份，Task Parallelism 是不同工作同時進行。

1. **單核心 t0** — Core 0=T1；T2=Ready。T1 執行；T2 等待 CPU。
2. **單核心 t1** — Core 0=T2；T1=Ready。快速交錯，在一段時間內都能前進，非同時使用同一執行核心。
3. **多核心** — Core 0=T1；Core 1=T2。兩個執行單元在同一時間真正執行。
4. **分割策略** — Data=兩人各算一半；Task=一人解析、一人計算。資料與任務平行的拆法不同，實際還須處理負載與資料相依。

### Thread Mapping

**白話理解：** User Thread 像餐廳員工，Kernel Thread 像真正獲得工作站的排班單位。映射方式決定員工能不能獨立阻塞與使用多個核心。

1. **Many-to-One** — U1,U2,U3→K1；CPU=至多一核心。多個使用者執行緒對應一核心執行緒；某些阻塞呼叫會阻礙整組工作。
2. **One-to-One** — U1→K1；U2→K2。每個 User Thread 對應 Kernel Thread，可獨立排程並平行，但建立成本較高。
3. **Many-to-Many** — U1,U2,U3→K1,K2；可用核心=2。多個使用者執行緒透過多個核心執行緒運作。
4. **比較** — 核心數≠執行緒數；映射=實作相關。不同 OS 或函式庫支援不同映射，不能假設所有 Thread 都必然同時執行。

### Thread Pool

**白話理解：** Thread Pool 像固定聘用的員工，不必每來一筆訂單就重新招募員工。工作進佇列，空閒員工拿走；若工作彼此依賴或資源不足仍可能等待。

1. **建立 Pool** — Worker 1=Idle；Worker 2=Idle；Queue=[]。先建立可重複使用的執行緒。
2. **工作抵達** — Queue=[A,B,C]；Workers=2。超過可用 worker 的工作等待。
3. **分派與執行** — W1=A；W2=B；Queue=[C]。空閒 worker 從工作佇列領取任務。
4. **回收 worker** — W1=完成 A→C；W2=完成 B→Idle。不必每次建立與銷毀執行緒。取消須考慮清理鎖與資源。

### Amdahl’s Law（補充）

**白話理解：** 80% 的工作可以四個人一起做，剩餘 20% 必須由一人依序做。即使增加很多人，不能平行的部分仍會限制加速倍率。這是補充理論模型，不計同步與通訊成本。

1. **序列基準** — 時間=100；序列=20；可平行=80。先把原本單核執行時間分為兩部分。
2. **4 核分工** — 序列=20；平行=80/4=20。理想平行部分時間除以核心數。
3. **合計時間** — 新時間=20+20=40；Speedup=100/40=2.5。加速比是原本時間除以新時間，並不等於核心數。
4. **極限** — N→∞；S→1/0.2=5。即使平行部分時間趨近零，序列部分仍需 20 時間單位。

### Thread Cancellation 與 TLS

**白話理解：** 執行緒可能在持有資源時被取消，就像員工離開時忘記交還鑰匙。延遲取消讓工作先走到安全檢查點；TLS 則讓每個執行緒有自己的同名變數副本。

1. **正常執行** — T1=持有 lock；T2=等待。在臨界區突然停止可能留下未釋放資源。
2. **取消請求** — T1=收到請求；資源=仍持有。延遲取消在約定的取消點處理，不一定立即停止。
3. **清理** — Cleanup=釋放 lock；T1=退出。程式必須確保取消時資源仍能清理。
4. **TLS 對照** — T1.error=3；T2.error=0。Thread-local storage 適用於每個執行緒需要獨立狀態的資料，而非讓所有共享資料自動安全。

### Pthreads 建立與等待

**白話理解：** Pthreads 提供建立、等待及同步 Thread 的 API。建立 Thread 不代表 parent 自動等待；pthread_join 像收集組員各自計算的結果後才進行總和。

1. **分工** — T1=1..5；T2=6..10。兩份工作分別計算，使用各自結果欄位。
2. **pthread_create** — T1/T2=可執行；Parent=可繼續。呼叫建立函式應檢查返回值；排程順序不保證。
3. **pthread_join** — Parent=等待 T1/T2 完成；Partial=15,40。先等待子執行緒完成，才讀取計算結果。
4. **合併** — sum=15+40=55。此例不需要共享累加器；若多執行緒直接更新同一 counter，仍需同步。

## Ch05 CPU 排程

### CPU Burst 與 I/O Burst

**白話理解：** Process 不會一直用 CPU。CPU Burst 是計算時間，I/O Burst 是等待裝置；CPU-bound 通常長時間計算，I/O-bound 常短時間計算後等待資料。

1. **CPU Burst** — P1=Running；CPU=計算。例如處理一段資料。
2. **I/O Burst** — P1=Waiting；Disk=讀檔。等待 I/O 時 P1 不需要占用 CPU。
3. **排程其他程序** — P2=Running；P1=Waiting。OS 讓 CPU 繼續工作，提升利用率。
4. **I/O 完成** — P1=Ready；P2=Running。P1 回到就緒佇列，下一次 CPU Burst 待排程。

### 排程時機

**白話理解：** 排程是決定「下一個誰使用 CPU」。當目前程序等待 I/O、被搶先、等待者醒來或程序完成時，排程器可能重新選擇。

1. **Running → Waiting** — P1=等待 I/O；CPU=可選新工作。目前程序不能執行，非搶先也必須重新排程。
2. **Running → Ready** — P1=時間片到期；CPU=可搶先。搶先式排程允許暫停尚未完成的工作。
3. **Waiting → Ready** — P2=I/O 完成；P1=正在執行。新就緒者可能觸發重新比較，取決於排程政策。
4. **Running → Terminated** — P1=完成；Ready Queue=[P2]。目前工作結束，選下一個可執行程序。

### FCFS、SJF、SRTF

**白話理解：** FCFS 像照到場順序排隊；SJF 像從現場等待的人挑最短工作；SRTF 還能中途暫停目前工作，改做剩餘時間更短的新工作。

1. **t=0** — P1:AT=0,BT=5；P2:AT=1,BT=2。當下只有 P1，三種策略皆先執行 P1。
2. **t=1** — P1.remaining=4；P2=Ready,remaining=2。非搶先 FCFS/SJF 不打斷 P1；SRTF 比較 4 和 2。
3. **SRTF t=1–3** — CPU=P2；P1.remaining=4。P2 剩餘較短，搶先並於 t=3 完成。
4. **SRTF t=3–7** — CPU=P1；CT P2=3；CT P1=7。P1 繼續。FCFS/SJF 在這個例子則為 P1 0–5、P2 5–7；SJF 不可選未到工作。

### Round Robin

**白話理解：** RR 像輪流借用同一台電腦，每個人最多用 q 秒；沒做完就回到隊尾。時間片小通常回應較快，但切換更頻繁。

1. **初始** — Ready=[P1(5),P2(3)]；q=2；t=0。兩個程序同時抵達，依輸入順序。
2. **t=0–2** — CPU=P1；P1.r=3；Ready=[P2,P1]。P1 用完 2 單位還沒完成，放隊尾。
3. **t=2–4** — CPU=P2；P2.r=1；Ready=[P1,P2]。P2 也未完成，輪到 P1。
4. **後續 t=4–8** — 順序=P1(4–6),P2(6–7),P1(7–8)；CT=8,7。不足 2 的程序提早完成；平均等待 (8−5+7−3)/2=3.5。

### CT、TAT、WT、RT

**白話理解：** Turnaround 是從掛號到看診結束的總時間；Waiting 是純排隊時間；Response 是第一次被服務前等多久。只有單一 CPU Burst 且無 I/O 等額外等待時，WT 才可直接用 TAT−BT。

1. **輸入** — AT=2；BT=4；FirstStart=5；CT=11。先從時間表讀抵達、首次執行、完成與 CPU 使用時間。
2. **總週轉** — TAT=11−2=9。抵達到完成的時間長度。
3. **排隊時間** — WT=9−4=5。從週轉時間扣除 CPU burst（本模型假設）。
4. **首次回應** — RT=5−2=3；WT≠RT。首次等待可能小於全部等待；利用率=Busy/Total，吞吐量=完成數/時間。

### Priority 與 Aging

**白話理解：** 優先權像急診檢傷；數值方向須先定義。低優先工作可能一直被新高優先工作插隊，Aging 讓等很久的人逐漸提高優先。MLQ 固定分類，MLFQ 則會依工作行為移動。

1. **Priority 選擇** — P1.priority=3；P2.priority=1；小數字=高優先。若兩者均 Ready，選 P2。
2. **長期等待** — P1=Ready；新高優先工作=持續抵達。P1 可能 Starvation，不必然是 Deadlock。
3. **Aging** — P1.priority=3→2→1；P1=可能取得 CPU。逐步提升等待過久者的優先權，實際需定義公平規則。
4. **MLQ / MLFQ** — MLQ=固定佇列；MLFQ=允許升降級。兩者都可多層佇列，但回饋機制才允許程序跨層移動。

### MLQ 與 MLFQ

**白話理解：** 像分流服務台：短工作先在快速窗口處理，長工作用完時間片就移往較低優先佇列。講義的例子 Q0=8 ms RR、Q1=16 ms RR、Q2=FCFS；本專案可調的三層 RR 是另一個教學模型。

1. **Q0 接納** — P1.remaining=30 ms；Q0 quantum=8。新程序先進最高優先層，取得最多 8 ms。
2. **降到 Q1** — P1.remaining=22 ms；Q1 quantum=16。耗盡 Q0 時間片且未完成，移到下一層。
3. **降到 Q2** — P1.remaining=6 ms；Q2=FCFS。再耗盡 16 ms，剩餘 6 ms 進底層。
4. **完成／防飢餓** — P1=完成；等待過久=可提升優先。講義例子底層 FCFS；高層新工作可能優先，實作可加 priority boost 防止飢餓。

### 多核心排程與負載平衡

**白話理解：** 多核心像多個收銀台。共用一條隊伍很容易平衡，但大家要競爭同一個隊伍鎖；每個核心有自己的隊伍能減少鎖競爭，卻可能一台空閒另一台很忙。

1. **共同佇列** — Q=[P1,P2,P3]；Core0=Idle；Core1=Idle。兩核心共享 Ready Queue，取工作需協調。
2. **分派** — Core0=P1；Core1=P2；Q=[P3]。同時執行不同工作。
3. **Per-core Queue** — Q0=[P3,P4]；Q1=[]。每個核心有自己的佇列，可能出現負載不均。
4. **Load balancing** — Core0→Core1:P4；Affinity=需考慮。Push/pull migration 可改善負載，但遷移可能失去 Cache 局部性。PCS/SCS 則描述競爭範圍。

## Ch06 同步工具

### Critical Section

**白話理解：** Critical Section 像只能讓一個人進入的保險櫃。Entry 要先拿鑰匙，CS 存取資料，Exit 歸還鑰匙，Remainder 做不需要共享資源的其他工作。

1. **Entry** — T1=請求進入；T2=請求進入。互斥機制決定誰能進入臨界區。
2. **Critical Section** — T1=持有鎖；T2=等待。Mutual exclusion：兩者不能同時操作受保護的共享資料。
3. **Exit** — T1=釋放鎖；T2=可取得。Progress：沒有工作在臨界區時，不能無限拖延選擇。
4. **Remainder** — T1=其他工作；T2=進入。Bounded waiting 要求請求後其他工作超越次數有界；單有互斥不等於公平。

### Race Condition 與 Lost Update

**白話理解：** 兩個人都讀到銀行帳戶 0 元、各自算成 1 元再寫回，最後只剩 1 元。counter++ 看起來是一行，其實通常包含讀、加、寫三步；交錯順序會影響結果。

1. **共同讀取** — Counter=0；T1.local=0；T2.local=0。兩個 Thread 分別 LOAD 同一個舊值。
2. **各自加一** — Counter=0；T1.local=1；T2.local=1。ADD 只修改自己的暫存值。
3. **T1 寫回** — Counter=1；T2.local=1。第一次更新到共享變數。
4. **T2 覆蓋** — Counter=1；Expected=2。第二次 STORE 又寫 1，Lost Update。只有整段 Read–Modify–Write 原子化或受同步保護才安全。

### Peterson’s Solution

**白話理解：** flag 像兩人舉手表示想進去，turn 像兩人同時搶時禮讓對方的標誌。經典 Peterson 只適用兩個執行者及適當記憶體順序的假設。

1. **P0 宣告意圖** — flag[0]=true；turn=1。P0 表示想進入，衝突時讓 P1 優先。
2. **P1 宣告意圖** — flag[1]=true；turn=0。P1 最後設定 turn=0，衝突時 P0 優先。
3. **P0 進入** — P0: flag[1] && turn==1 = false；P1=等待。P0 等待條件為假，P1 的條件為真。
4. **P0 離開** — flag[0]=false；P1=可進入。P0 清除旗標後，P1 的等待條件不再成立。現代記憶體模型需正確同步原語。

### Test-and-Set 與原子操作

**白話理解：** 原子操作像一台機器完成「檢查＋更新」時，不允許另一人插進兩步中間。Test-and-Set/CAS 能用來建構鎖或重試演算法，普通讀寫不能當成原子讀改寫。

1. **鎖空閒** — lock=0；T1=請求；T2=請求。兩者都想取得同一把鎖。
2. **原子交換** — T1.TAS 舊值=0；lock=1。原子 Test-and-Set 讀到舊值並設成 1，T1 成功。
3. **T2 嘗試** — T2.TAS 舊值=1；lock=1。T2 不會同時成功，必須等待或重試。
4. **釋放** — T1.unlock；lock=0。下一個競爭者可取得鎖；公平、記憶體順序與等待方式仍須正確設計。

### Mutex

**白話理解：** Mutex 是一把唯一的鑰匙，取得的人才能操作共享資料。應把 LOAD、ADD、STORE 全部鎖住，而不是只鎖最後寫入。

1. **T1 取得** — Owner=T1；Counter=0；T2=等待。T1 成功 lock 並讀取共享變數。
2. **T1 更新** — Owner=T1；T1.local=1；Counter=1。T1 執行 ADD 和 STORE，T2 尚不能進入。
3. **交接** — Owner=T2；Counter=1。T1 釋放後，T2 可依本教學模型等待佇列取得鎖。
4. **T2 更新** — Counter=2；Owner=Free。T2 讀取更新後的值並完成，兩次加一皆保留。

### Semaphore

**白話理解：** Counting Semaphore 像停車場剩餘車位，wait 取一張入場券，signal 歸還一張。和 Mutex 不同，Semaphore 可以管理多個可用資源或事件順序，不一定具有持有者概念。

1. **初始** — S=2；T1,T2,T3=請求。兩個可用資源。
2. **兩次 wait** — S=0；T1,T2=使用中。兩個原子 wait 成功取得資源。
3. **第三次 wait** — S=0；T3=阻塞。無資源時依教學阻塞模型等待；不能直接進入。
4. **signal** — T1=釋放；T3=獲准使用。歸還資源可喚醒等待者；不同 semaphore 實作的內部計數規則可能不同。

### Monitor 與 Condition Variable

**白話理解：** Monitor 像一間只有一位員工可進入的辦公室。若需要某個條件才可繼續，例如 Buffer 有資料，員工先放下鎖等待通知，醒來仍要重新檢查條件。

1. **Consumer 進入** — Monitor=Consumer；Buffer=空。Monitor 保護共享資料。
2. **條件等待** — condition=notEmpty false；Consumer=wait；lock=釋放。wait 讓 Producer 有機會進入並改變條件。
3. **Producer 放入** — Buffer=[item]；signal(notEmpty)。Producer 產生資料並通知等待者。
4. **Consumer 醒來** — 重新取得 lock；重新檢查 notEmpty。Mesa 語意下通知不保證條件仍為真，所以通常使用 while 檢查。

### Safety 與 Liveness

**白話理解：** 安全性問「壞事會不會發生」，活性問「好事能不能終於發生」。互斥是安全性；飢餓、死結、優先權倒置屬於進展相關問題。

1. **Mutual exclusion** — CS=只有 T1；T2=等待。安全性維持：不會兩個人同時進入。
2. **可能 Starvation** — T2=持續等待；其他工作=繼續。整個系統仍前進，但 T2 長期得不到服務。
3. **可能 Deadlock** — T1 等 T2；T2 等 T1。形成互相等待，無法前進。
4. **改善** — 策略=公平排隊／資源排序／適當繼承優先權。要依問題原因選擇措施，不能只因為用了 Mutex 就宣稱保證 Liveness。

### Priority Inversion

**白話理解：** 優先權倒置像重要客戶 H 等低優先員工 L 手中的鑰匙，而中優先員工 M 一直搶走 L 的 CPU，導致 H 反而被 M 延誤。

1. **低優先先拿鎖** — L=持有 mutex；H=未抵達。L 進入臨界區。
2. **高優先阻塞** — H=等待 mutex；L=Ready。H 需要 L 持有的鎖，等待本身合理。
3. **中優先搶先** — M=Running；L=Ready；H=Waiting。M 不需要該鎖卻可能讓 L 無法完成，延長 H 的等待。
4. **Priority inheritance** — L.effective=H priority；L=完成並釋放；H=可執行。讓 L 暫時繼承較高優先權，縮短不必要的阻塞；釋放後恢復有效優先權。

### Compare-and-Swap

**白話理解：** CAS 像結帳時檢查「帳戶還是不是我剛才讀到的金額」，只有相符才能寫入新值。別人已修改時就失敗、重新讀取再試。

1. **共同讀取** — Counter=5；P1.expected=5；P2.expected=5。兩者都想做 counter++。
2. **P1 CAS** — CAS(5,6)=成功；Counter=6。實際值等於 expected，原子寫入 6。
3. **P2 CAS** — CAS(5,6)=失敗；Counter=6。值已不是 5，不能覆蓋。
4. **P2 重試** — expected=6；CAS(6,7)=成功；Counter=7。重新讀取最新值並計算新值，避免遺失更新；Lock-free 不保證每個執行緒都有界完成。

### Memory Barrier

**白話理解：** Memory Barrier 是限制特定記憶體讀寫重排的機制，像要求一批表單必須先完成某些步驟，才允許其他步驟向外可見。它本身不是一把 Mutex。

1. **程式順序** — 寫入 data=42；再發布 flag。來源程式中的書寫順序不代表所有核心的觀察順序自然符合要求。
2. **風險** — Reader=看到 flag；Data 可見性=需保證。若缺乏正確同步，編譯器或處理器的記憶體順序可能造成問題。
3. **同步原語** — Writer=release；Reader=acquire。使用語言與平台正確定義的 atomic／fence 配對，建立適當的可見性與順序。
4. **正確讀取** — Reader=觀察已發布狀態並讀資料。原子與記憶體順序需要符合完整同步協定；不可只加入任意 barrier 就保證 CS 安全。

## Ch07 經典同步問題

### Producer–Consumer

**白話理解：** 有限 Buffer 像只有兩格的貨架。Producer 不能塞進滿貨架，Consumer 不能從空貨架取物；empty、full 控制數量，mutex 保護貨架本身。

1. **空 Buffer** — Capacity=2；empty=2；full=0；mutex=1。消費者此時 wait(full) 會等待。
2. **第一次生產** — Buffer=[A]；empty=1；full=1；mutex=1。wait(empty)、wait(mutex)、放入 A、signal(mutex)、signal(full)。
3. **第二次生產** — Buffer=[A,B]；empty=0；full=2。貨架已滿，下一次生產需等消費。
4. **消費一次** — Buffer=[B]；empty=1；full=1。wait(full)、wait(mutex)、取出 A、signal(mutex)、signal(empty)。顯示的是完整操作後狀態。

### Readers–Writers

**白話理解：** 很多人可同時看一本共用的書，但修改內容的人必須獨占。第一位 Reader 阻止 Writer，最後一位 Reader 離開才允許 Writer；read_count 更新也要互斥。

1. **R1 讀取** — read_count=1；rw_mutex=被讀者群持有。第一位 Reader 取得共享資料的群組權限。
2. **R2 讀取** — read_count=2；Writer=等待。Reader 可共享唯讀存取。
3. **R1 離開** — read_count=1；Writer=仍等待。仍有人閱讀，不可讓 Writer 寫入。
4. **R2 離開** — read_count=0；Writer=可獨占。最後一位 Reader 釋放群組鎖；讀者優先可能讓 Writer 飢餓。

### Dining Philosophers

**白話理解：** 五位哲學家每人需要左右兩支筷子才可吃飯。如果每個人先拿左邊再等右邊，就可能全體握著一支、永遠無法吃。

1. **初始化** — F0…F4=Free；P0…P4=思考。五個資源各只能由一人持有。
2. **各拿左筷** — P0:F0；P1:F1；P2:F2；P3:F3；P4:F4。每人持有一支，但仍需第二支。
3. **等待右筷** — P0→F1；P1→F2；P2→F3；P3→F4；P4→F0。形成循環等待，所有人無法取得第二支筷子。
4. **全域排序** — 取得規則=先小編號再大編號；循環=被破壞。統一資源排序消除循環等待；不因此自動保證完全公平。

## Ch08 死結

### 死結四條件

**白話理解：** 死結像兩人各握一把鑰匙，又各自等對方的鑰匙；四個必要條件同時成立才可能死結。破壞其中一個條件可預防這類死結。

1. **Mutual Exclusion** — A,B=不可同時共享。每個資源只有一個持有者。
2. **Hold and Wait** — P0 持 A 等 B；P1 持 B 等 A。持有一部分資源又等待其他資源。
3. **No Preemption** — A,B=不能任意被搶走。資源須由持有者釋放。
4. **Circular Wait** — P0→P1→P0；進度=0。在單實例例子形成死結；統一取資源順序可破壞循環等待。

### Resource Allocation Graph

**白話理解：** Resource Allocation Graph 像資源的借用地圖。Process→Resource 是「我想借」，Resource→Process 是「這資源目前被誰借走」。

1. **資源配置** — R1→P0；R2→P1。每種資源各只有一個實例。
2. **P0 請求** — P0→R2；R2→P1。P0 等待 P1 釋放 R2。
3. **P1 請求** — P1→R1；R1→P0。P1 等待 P0 釋放 R1。
4. **偵測循環** — P0→R2→P1→R1→P0。單實例時有循環即死結；多實例時循環是必要但未必充分。

### Banker 安全性演算法

**白話理解：** 銀行家演算法像銀行評估貸款：不是看現在能不能借出，而是試算把資源借出後，是否仍存在一個順序讓所有客戶完成並歸還資源。

1. **初始化** — Available=1；Alloc(P0,P1)=(1,1)；Max=(2,3)。單一資源的補充示例；Need=(1,2)。
2. **P0 可完成** — Need0=1≤Work=1；Finish0=true。先讓 P0 完成，原本持有的資源會歸還。
3. **更新 Work** — Work=1+1=2；Need1=2。現在 P1 的剩餘需求可以滿足。
4. **安全序列** — P1 完成；Work=3；Sequence=P0→P1。存在完整安全序列即 Safe。Need=Max−Allocation；Unsafe 不等於此刻已死結。

### Resource Request

**白話理解：** Banker 的資源請求檢查像先試借，再檢查全體是否還能完成；若試借後不安全，就撤銷假配置，讓程序等待。

1. **請求檢查** — Request_i≤Need_i?；Request_i≤Available?。超過最大宣告需求屬錯誤；可用不足則等待。
2. **暫時配置** — Available-=Request；Allocation+=Request；Need-=Request。暫時改變狀態，尚未正式核准。
3. **安全檢查** — Work=Available；逐一找 Need≤Work。使用 Safety Algorithm 尋找完整安全序列。
4. **核准／撤銷** — Safe=保留；Unsafe=恢復原值。只有安全狀態才核准。銀行家用 Max/Need；死結偵測用目前 Request，不可混淆。

### Deadlock Detection 與 Recovery

**白話理解：** 死結偵測不是預測未來最大需求，而是看目前誰還能拿到自己正在等待的資源並完成。一直找不到可完成者時，未完成且持有資源者可能死結。

1. **初始化** — Available=(0,0)；P0.alloc=(1,0)；P1.alloc=(0,1)。兩種資源都被占用。
2. **檢查 P0** — Request0=(0,1)；Work=(0,0)；結果=不滿足。無法先完成 P0。
3. **檢查 P1** — Request1=(1,0)；Work=(0,0)；結果=不滿足。也無法先完成 P1，沒有進度。
4. **偵測與復原** — Deadlocked=P0,P1；處置=終止／回收／回滾。偵測結果需由系統選擇復原方式，並考慮成本、優先權與飢餓風險。

## Ch09 主記憶體管理

### Logical／Physical Address 與保護

**白話理解：** Logical Address 像公寓內的房號，Physical Address 是整棟大樓的實際位置。MMU 負責把程式看到的位址轉成真正的記憶體位置。Base/Limit 是連續配置模型的保護範例。

1. **邏輯位址** — Address=120；Base=1000；Limit=400。程式使用相對於自身位址空間的位址。
2. **界限檢查** — 120<400；結果=合法。先檢查是否落在合法範圍，再做轉譯。
3. **轉成實體位址** — Physical=1000+120=1120。Base + logical address（此模型）。
4. **非法案例** — Logical=450；450≥400；結果=Trap。不應任意讀寫其他程序的區域；分頁模型使用頁表及權限檢查。

### First／Best／Worst Fit

**白話理解：** 連續記憶體像停車場的連續車位。First Fit 找第一塊夠大的、Best Fit 找最小且夠大的、Worst Fit 找最大的。總空間足夠不代表有一塊連續空間夠大。

1. **初始** — Holes=[100,500,200,300,600] KB；Job=212 KB。先列出各連續空閒區塊。
2. **First Fit** — 選擇=500；剩餘=288 KB。由頭往後找到第一塊可容納者。
3. **Best Fit** — 選擇=300；剩餘=88 KB。選最小且夠大的區塊。
4. **Worst Fit** — 選擇=600；剩餘=388 KB。選最大區塊；每種策略需依後續需求比較，不能只看單次配置。

### Internal／External Fragmentation

**白話理解：** 外部碎片像停車位分散在不同地方，合計空位夠卻放不下一輛長車；內部碎片是分配一整格後，格內沒有使用完的空間。

1. **External 初始** — Holes=[10,20,15]；Total=45 KB。連續區塊被已配置空間分隔。
2. **請求 30 KB** — 最大連續區=20 KB；需求=30 KB。雖總共 45 KB，仍無法配置。
3. **Internal 範例** — Allocated=16 KB；Requested=14 KB。固定大小或對齊後的配置，可能比需求大。
4. **差異** — External=區塊外分散；Internal=區塊內剩 2 KB。Paging 可避免一般連續配置的外部碎片，但最後一頁可能有內部碎片。

### Paging 與位址計算

**白話理解：** Page 像書的頁碼，Frame 像書架上的格子；不用把整本書連續擺放，頁表記錄每一頁放在哪一格。Offset 是頁內的第幾個 byte。

1. **切分位址** — Logical=2500；Page size=1024。計算 page=floor(2500/1024)=2。
2. **計算 Offset** — Offset=2500 mod 1024=452。位移量不因頁面放到不同 Frame 而改變。
3. **查頁表** — Page 2→Frame 5；Present=1。頁表找出實體頁框編號，並檢查狀態及權限。
4. **組合位址** — Physical=5×1024+452=5572。Frame 起始位址加上相同的 Offset。如果頁面未駐留或位址非法，處理方式不同。

### TLB 與 EAT

**白話理解：** TLB 像你手上記住的常用房號與樓層對照表：有記錄就快速找到 Frame，沒有記錄才查完整 Page Table。TLB Miss 不等於 Page Fault。

1. **查 TLB** — Page=2；TLB=未命中。TLB miss 只代表位址轉譯快取中沒有映射。
2. **查頁表** — Page 2→Frame 5；Present=1。頁面仍在實體記憶體中，因此不是 Page Fault。
3. **填入 TLB** — TLB[2]=5；實體位址=frame+offset。快取映射後存取目標資料。
4. **再度存取** — Page=2；TLB=Hit。單層序列模型：h=0.8,T=10,M=100 ns，EAT=10+(2−0.8)×100=130 ns。

### 多層頁表、Hashed 與 Inverted Page Table

**白話理解：** 頁表是一份很大的目錄；多層頁表像先看樓層索引再找房間，只建立需要的子目錄。Hashed 與 Inverted Page Table 使用不同查找與儲存方法，以處理大型位址空間。

1. **單層** — Virtual page=大量；Table=全部 PTE。大型虛擬位址空間可能使每個 process 的頁表很大。
2. **多層索引** — p1=外層索引；p2=內層索引；Offset=頁內位置。只需配置有使用到的下層頁表；可能增加查表存取次數。
3. **雜湊／反向** — Hashed=以虛擬頁碼等查找；Inverted=每實體 frame 一筆。縮減某些頁表空間需求，但需要處理雜湊碰撞、查找與共享映射。
4. **TLB 加速** — TLB hit=跳過頁表遍歷。多層頁表及其他結構通常仍利用快取提高轉譯效率。

### Swapping

**白話理解：** Swapping 像將暫時不用的物品移到倉庫，釋出桌面。現代虛擬記憶體常以頁面為單位搬移，而傳統 swapping 可能搬移整個程序。

1. **記憶體緊張** — RAM=不足；P1=部分資料暫時不用。系統需要回收可用空間。
2. **移出** — Victim=已修改匿名頁；Backing store=保存資料。必要時將資料寫到後備儲存裝置，以便日後恢復。
3. **釋放** — RAM frame=Free；PTE=Not Present。其他程序可利用釋出的 frame。
4. **重新需要** — Page Fault=載回；RAM=恢復。合法但未駐留頁面可由需求分頁處理，成本通常遠高於 RAM 存取。

### Address Binding 三種時機

**白話理解：** Address Binding 決定「程式裡的位址何時對應實體位置」。編譯時已確定位置最不彈性；載入時才決定位置可重定位；執行時由 MMU 轉譯可支援更靈活的映射。

1. **Compile time** — 預定起點=2000；Absolute code=固定。若預定位址改變，固定絕對碼模型通常需重新產生。
2. **Load time** — Relocatable code；Loader base=40000。載入時依重定位資訊調整位址。
3. **Execution time** — Logical=346；MMU base=14000。每次存取由硬體依映射轉譯，不必每次系統呼叫。
4. **轉譯結果** — Physical=14346；Logical 仍=346。若映射改變，程式可繼續使用相同虛擬位址；實際現代 OS 常採 Paging。

### Dynamic Loading／Linking

**白話理解：** Dynamic Loading 是需要某個 Routine 才將其載入；Dynamic Linking 是較晚解析外部函式庫符號的連結方式。兩者名稱相近，但分別回答何時載入、何時完成連結。

1. **程式啟動** — Main=載入；Routine A=未載入。動態載入可減少未使用的程式碼占用。
2. **首次呼叫** — A=第一次需要；Loader=準備 A。載入 routine、進行必要重定位與連結。
3. **動態連結** — printf=外部參照；Library=載入／解析。執行檔可保留外部函式庫參照，載入時或執行時完成連結。
4. **再次呼叫** — A=已載入；共享函式庫=可重用唯讀頁。不要把動態載入直接等同於動態連結；靜態連結會把所需庫程式碼納入執行檔。

### Paging 位元與頁表大小

**白話理解：** 分頁位址可看成二進位的兩個欄位：高位是 Page Number、低位是 Offset。Page Size 若為 2 的次方，Offset 位元數就是 log2(Page Size)。

1. **輸入** — Address space=16 bits；Page size=1024 bytes。1024=2 的 10 次方，所以 offset 需 10 bits。
2. **欄位切分** — Page number=16−10=6 bits；Offset=10 bits。虛擬空間最多有 2 的 6 次方=64 個頁面。
3. **位址例** — Logical=2500；Page=2；Offset=452。除法與取餘數對應二進位的高低位欄位。
4. **頁表大小** — 64 entries × 4 B = 256 B。在單層完整頁表且每 PTE 4 bytes 的補充假設下，頁表為 256 bytes。

## Ch10 虛擬記憶體

### Demand Paging 與 Page Fault

**白話理解：** Demand Paging 像看書時只把目前需要的頁放在桌上。想讀的頁不在桌上，才去書架拿；Page Fault 是核心處理該合法但不在實體記憶體的頁面。

1. **CPU 存取** — Page 3；PTE present=0。MMU 發現此映射未駐留，引發同步例外。
2. **核心驗證** — 合法位址?=是；Frame=待配置。核心確認存取合法；非法位址可能直接產生錯誤。
3. **載入與更新** — Disk/Backing store→Frame；PTE present=1。若無空 Frame 可能要置換；必要時保存 dirty victim。更新頁表及相關快取。
4. **重新執行** — CPU=restart instruction；Page 3=可存取。合法缺頁處理完成後，重試造成缺頁的指令；Page Fault 不一定需要磁碟 I/O（例如某些零頁）。

### Copy-on-Write

**白話理解：** Copy-on-Write 像兩人先共享同一份文件；只要都在閱讀就沒必要複製。一方想修改時才建立獨立副本，保留另一人的原始版本。

1. **fork 後** — P1 Page A→F1；P2 Page A→F1；權限=COW/read-only。共享實體頁面並標記寫入需處理。
2. **P2 讀取** — P2 讀 F1；Copy=不需要。讀取不改變資料，節省記憶體。
3. **P2 寫入** — Write fault；Kernel=建立副本 F2。核心為需要修改的一方建立副本（若仍共享）並更新映射。
4. **獨立內容** — P1→F1 原資料；P2→F2 新資料。之後各自修改，不會覆蓋另一方資料；不是每次 fork 都立刻複製所有頁面。

### FIFO、LRU、OPT

**白話理解：** FIFO 看誰先住進來；LRU 看誰最久沒使用；OPT 看未來誰最晚會用到。三種策略在同樣 Frames 下可能選不同 victim。

1. **已滿** — Frames=[1,2,3]；載入順序=1→2→3。三個 Frame 已有資料。
2. **剛讀 Page 1** — Hit=1；LRU 由舊到新=[2,3,1]。FIFO 載入順序不變；LRU 使用順序更新。
3. **新頁面 4** — Fault；FIFO victim=1；LRU victim=2。兩者對「舊」的定義不同。
4. **OPT 比較** — 未來參考=[1,2,5]；OPT victim=3。Page 3 不再使用，理論上優先淘汰。OPT 需要未來資訊，只用於比較。

### Clock／Second Chance

**白話理解：** Clock 像巡邏員沿圓形座位找可移除的頁面。R=1 代表近期有使用，先清為 0 並給一次機會；遇到 R=0 才選它。

1. **起始** — Frames=[1,2,3]；R=[1,0,1]；Hand=F1。新頁面 4 缺頁，需要找 victim。
2. **掃描 F1** — R1=1→0；Hand=F2。不立刻淘汰，清除 Reference bit 並前進。
3. **掃描 F2** — R2=0；Victim=Page 2。找到不需第二次機會的候選。
4. **載入與移動** — Frames=[1,4,3]；R=[0,1,1]；Hand=F3。載入新頁並更新 R bit，指標向下一格。

### LFU 與 MFU

**白話理解：** LFU 像把最少被借閱的書移出桌面；MFU 反過來淘汰借閱最多的頁面，背後假設低次數可能是剛進來尚未充分使用。沒有一種在所有測資都最好。

1. **初始** — Frames=[1,2]；Count=[1,1]。兩頁各讀過一次。
2. **再次讀 1** — Frames=[1,2]；Count=[2,1]；Hit=1。更新頁面使用頻率。
3. **新頁 3** — Fault；LFU victim=2；MFU victim=1。根據最小或最大使用次數選 victim。
4. **新狀態** — LFU=[1,3]；MFU=[3,2]。本專案駐留期間重新計數，平手依最早載入；不同實作可使用不同歷史與 tie-break。

### Belady’s Anomaly

**白話理解：** 以為多一個 Frame 一定會減少缺頁，但 FIFO 可能改變淘汰順序，使頁面反而更常被移出。這就是 Belady 異常，不代表每次增加 Frame 都會變差。

1. **固定序列** — Reference=1 2 3 4 1 2 5 1 2 3 4 5。比較時只更動 Frame 數量，不更換序列或策略。
2. **FIFO 3 Frames** — Frame=3；Fault=9。依載入順序模擬 12 次存取，9 次缺頁。
3. **FIFO 4 Frames** — Frame=4；Fault=10。較大的容量改變置換歷史，缺頁反而多 1 次。
4. **對照** — LRU=stack property；OPT=stack property。標準 LRU 和 OPT 不會出現此 FIFO 異常；可以在 Task3 載入 Belady 測資比較。

### Working Set 與 Thrashing

**白話理解：** Working Set 像你最近幾分鐘真正放在桌上使用的書，而不是所有擁有的書。若 RAM 容量不足以保存活躍頁，可能一直缺頁，形成 Thrashing。

1. **最近 3 次** — Reference=[1,2,1]；Set={1,2}；WSS=2。同一頁多次出現，只計為一個不同頁。
2. **新頁 3** — Window=[2,1,3]；Set={1,2,3}；WSS=3。視窗滑動並移除超出範圍的舊參考。
3. **Frame 不足** — WSS=3；Frames=2。活躍頁比可用頁框多，可能頻繁置換。
4. **調整** — 增加 frames／降低多工程度；目標=降低 fault rate。Working Set 或 PFF 可協助調整。不是每一次 Page Fault 都等於 Thrashing。

### Page Fault EAT

**白話理解：** 一次普通記憶體存取可能只要幾十或幾百 ns，而缺頁處理可能需更長時間，所以很小的缺頁機率也可能明顯增加平均存取時間。

1. **定義** — M=100 ns；F=8 ms=8,000,000 ns。F 視為包含完整缺頁服務的總時間，所有單位要一致。
2. **缺頁率** — p=0.001；正常比例=0.999。假設每千次約一次缺頁。
3. **代入** — EAT=(1−p)M+pF。正常與缺頁路徑互斥，以機率加權平均。
4. **結果** — EAT=99.9+8000=8099.9 ns。約 8.10 μs，遠高於 100 ns；此簡化例題不代表真實所有硬體。

### Global／Local Allocation

**白話理解：** Global replacement 像所有班級共用一間借書室，某班可能借走另一班的位置；Local replacement 像各班有固定座位，只能換掉自己的書。

1. **分配** — P1=3 Frames；P2=3 Frames。兩個程序共使用 6 個頁框。
2. **Global** — P1 缺頁；Victim=可來自 P2。可能讓 P1 有更大置換範圍，但兩程序的缺頁率互相影響。
3. **Local** — P1 缺頁；Victim=只從 P1 自己找。資源彼此較隔離，但可用置換空間可能較小。
4. **回收閾值** — Free<Minimum → Reaper；Free≥Maximum → Pause。背景回收可預先維持一定的可用頁框。分配策略與置換演算法不同。

### Enhanced Second Chance 與 Dirty Bit

**白話理解：** Enhanced Second-Chance 不只看近期是否使用（R），還考慮是否曾修改（M/dirty）。乾淨且近期未使用的 (0,0) 頁面通常較適合作 victim，因為不用額外保存修改。

1. **起始** — P1=(0,1)；P2=(1,0)；P3=(0,0)；P4=(1,1)。沿用講義的四類頁面狀態例子。
2. **找低成本類別** — R=0 表示未近期使用；M=0 表示乾淨。在其他條件相同時，(0,0) 最適合。
3. **選擇 victim** — Victim=P3；Write-back=無需。若目前掃描策略可選 P3，直接淘汰乾淨頁。
4. **載入新頁** — Frame P3→X；更新 PTE 與 bits。具體掃描與清 R 的方式依實作；若淘汰 dirty 頁通常需要先保存其修改。

### Memory Compression

**白話理解：** 記憶體壓縮像把數件衣服抽真空放進同一袋。可減少 RAM 使用量與部分 swap I/O，但壓縮及解壓縮本身也消耗 CPU。

1. **RAM 緊張** — Free Frames=低；候選頁=可壓縮。OS 需回收可用頁框。
2. **壓縮頁面** — Page A+B=壓縮後存於較小 RAM 空間。能壓縮多少取決於資料特性；並非每頁皆可大幅縮小。
3. **釋放空間** — Free Frames=增加；Disk I/O=可能減少。用額外 CPU 工作換較少記憶體使用。
4. **再次使用** — Compressed page→解壓縮→正常 frame。需要資料時解壓；壓縮不能完全取代所有換頁情況。

### Buddy System

**白話理解：** Buddy System 像把 256 KB 大方格不斷對半切，直到足以容納需求的最小 2 的次方區塊。相鄰同大小且同屬一對的 buddy 空閒時可以合併。

1. **初始** — Free=256 KB；Request=14 KB。需求向上取整為最小 2 的次方：16 KB。
2. **逐層拆分** — 256→128+128→64+64→32+32→16+16。持續對半切分其中一塊，直到 16 KB。
3. **配置** — Allocated=16 KB；Used=14 KB；Internal=2 KB。未使用部分屬於已配置區塊內的碎片。
4. **釋放與合併** — Free 16+同層空閒 buddy 16→32 KB。若真正的 buddy 仍被使用，不能只因相鄰就任意合併；可逐層向上合併。

### Slab Allocation

**白話理解：** Slab Allocation 像事先準備固定規格的零件架：每種核心物件有自己的 cache，slab 內切成同尺寸物件槽，需要時直接拿空槽，減少反覆配置成本。

1. **建立 Cache** — Type=PCB；Object size=7 KB。講義示意為 PCB 建立專用 cache。
2. **取得 Slab** — From Buddy=16 KB；slots=floor(16/7)=2。一個 slab 可由一個或多個連續頁面組成；簡化例忽略對齊與 metadata。
3. **配置物件** — Slot 0=Used；Slot 1=Free。取空槽並建立 PCB；若 slab 滿則找其他 slab。
4. **釋放重用** — Slot 0=Free；Cache=可重用。同類物件可以快速重複配置；例中仍可能有尾部空間與管理成本，不能理解為任何實作都零碎片。

### Page-Fault Frequency

**白話理解：** PFF 像監控圖書桌上常常缺少需要的書嗎：缺頁率過高就考慮分配更多 Frame，過低則可能回收一些。它不必每次都精確追蹤 Working Set。

1. **設定區間** — Lower=教學閾值；Upper=教學閾值。OS 先定義可接受的缺頁頻率範圍。
2. **高於上限** — P1 fault rate=偏高；Frames=不足候選。可增加 P1 的頁框，避免過度頻繁置換。
3. **低於下限** — P2 fault rate=偏低；Frames=可回收候選。釋出部分頁框供其他程序使用。
4. **總資源不足** — 沒有額外 frame；決策=可能暫停部分程序。需要系統層級資源管理；增加單一程序 frame 並非永遠可行。

