"""Generate the V5.3 visual lesson data and Markdown study guide from the editable lesson text."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
data={}
for line in (root/'learn/visual-topics.txt').read_text(encoding='utf8').splitlines():
    if not line or line.startswith('#'): continue
    key,plain,*raw=line.split('|'); assert key not in data,key
    stages=[]
    for step in raw:
        title,state,reason=step.split('^'); stages.append(dict(title=title,state=state.split(';'),reason=reason))
    assert len(stages)>=3,key
    data[key]=dict(plain=plain,stages=stages)
(root/'learn/visual-data.js').write_text('globalThis.OSVisualData='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
chapters=[
('Ch01 作業系統導論','layers interrupt dma mode multi storage cache virtual architecture boot'),
('Ch02 作業系統結構','services syscall link kernel policy ui'),
('Ch03 行程管理','processmem state pcb fork ipc queue message zombie'),
('Ch04 執行緒與並行','threads parallel mapping pool amdahl threadissue threadapi'),
('Ch05 CPU 排程','burst trigger schedule rr metrics priority mlfq smp'),
('Ch06 同步工具','critical race peterson atomic mutex semaphore monitor liveness inversion cas barrier'),
('Ch07 經典同步問題','buffer rw philo'),
('Ch08 死結','deadconditions rag banker request detect'),
('Ch09 主記憶體管理','address fit fragment paging tlb pagetables swap binding dynload pagebits'),
('Ch10 虛擬記憶體','fault cow replace clock counting belady working eatfault allocation dirty compression buddy slab pff')]
titles='''layers=電腦系統四層架構
interrupt=Interrupt、Trap 與 I/O
dma=Polling、Interrupt、DMA
mode=Dual Mode 與 Timer
multi=Multiprogramming 與 Multitasking
storage=儲存階層
cache=快取與一致性
virtual=虛擬化
architecture=單處理器、多核心與叢集
boot=開機流程
services=OS 系統服務
syscall=API、ABI 與 System Call
link=Compiler、Linker、Loader
kernel=核心結構
policy=Policy 與 Mechanism
ui=CLI、GUI、觸控介面
processmem=Process 記憶體配置
state=Process State
pcb=PCB 與 Context Switch
fork=fork、exec、wait
ipc=Shared Memory 與 Message Passing
queue=Ready Queue 與 Wait Queue
message=訊息通訊方式與容量
zombie=Zombie 與 Orphan
threads=Thread 私有與共用資源
parallel=Concurrency、Parallelism 與工作分割
mapping=Thread Mapping
pool=Thread Pool
amdahl=Amdahl’s Law（補充）
threadissue=Thread Cancellation 與 TLS
threadapi=Pthreads 建立與等待
burst=CPU Burst 與 I/O Burst
trigger=排程時機
schedule=FCFS、SJF、SRTF
rr=Round Robin
metrics=CT、TAT、WT、RT
priority=Priority 與 Aging
mlfq=MLQ 與 MLFQ
smp=多核心排程與負載平衡
critical=Critical Section
race=Race Condition 與 Lost Update
peterson=Peterson’s Solution
atomic=Test-and-Set 與原子操作
mutex=Mutex
semaphore=Semaphore
monitor=Monitor 與 Condition Variable
liveness=Safety 與 Liveness
inversion=Priority Inversion
cas=Compare-and-Swap
barrier=Memory Barrier
buffer=Producer–Consumer
rw=Readers–Writers
philo=Dining Philosophers
deadconditions=死結四條件
rag=Resource Allocation Graph
banker=Banker 安全性演算法
request=Resource Request
detect=Deadlock Detection 與 Recovery
address=Logical／Physical Address 與保護
fit=First／Best／Worst Fit
fragment=Internal／External Fragmentation
paging=Paging 與位址計算
tlb=TLB 與 EAT
pagetables=多層頁表、Hashed 與 Inverted Page Table
swap=Swapping
binding=Address Binding 三種時機
dynload=Dynamic Loading／Linking
pagebits=Paging 位元與頁表大小
fault=Demand Paging 與 Page Fault
cow=Copy-on-Write
replace=FIFO、LRU、OPT
clock=Clock／Second Chance
counting=LFU 與 MFU
belady=Belady’s Anomaly
working=Working Set 與 Thrashing
eatfault=Page Fault EAT
allocation=Global／Local Allocation
dirty=Enhanced Second Chance 與 Dirty Bit
compression=Memory Compression
buddy=Buddy System
slab=Slab Allocation
pff=Page-Fault Frequency'''
titles=dict(line.split('=',1) for line in titles.splitlines()); assert set(titles)==set(data),(set(titles)-set(data),set(data)-set(titles))
ordered=[k for _,ks in chapters for k in ks.split()];assert len(set(ordered))==len(data)==len(ordered)
md=['# OS Lab V5.3｜十章圖解與動畫文字版','',f'共 {len(data)} 個不同的圖解案例。此筆記對應網站中「白話理解／圖解動畫」，可離線閱讀。','原講義的專有名詞與章節順序沿用既有學習中心；比喻、流程圖、具體數字與狀態是為教學重新設計的簡化例子，不是講義圖像逐頁重製。頁碼以 PDF 實際頁序為主，參考 LECTURE_MAP.md。','']
for ch,ks in chapters:
    md+=['## '+ch,'']
    for k in ks.split():
        x=data[k];md+=['### '+titles[k],'','**白話理解：** '+x['plain'],'']
        for i,s in enumerate(x['stages'],1): md += [f"{i}. **{s['title']}** — {'；'.join(s['state'])}。{s['reason']}"]
        md+=['']
(root/'VISUAL_GUIDE.md').write_text('\n'.join(md)+'\n',encoding='utf8')
print('Generated',len(data),'visual examples and',sum(len(x['stages']) for x in data.values()),'unique stages')
