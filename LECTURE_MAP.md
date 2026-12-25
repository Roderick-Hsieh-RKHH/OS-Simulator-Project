# 講義閱讀索引

以 PDF 實際頁序（從第 1 頁計）整理教師上傳的十份講義。此索引對應主題而非逐頁全文，工作坊的手算題與題庫為額外補充。

| 章節 | 閱讀範圍 |
|---|---|
| Ch01 Introduction | 17–44 電腦系統組織；46–60 系統架構；62–85 OS 運作；87–107 資源管理、保護與虛擬化 |
| Ch02 Operating-System Structures | 11–18 OS 服務與介面；20–62 System Call、API 與類型；64–72 系統服務、Linker 與 Loader；74–87 設計及核心結構 |
| Ch03 Process Management | 3–27 行程、PCB、記憶體；29–45 排程與 Context Switch；47–63 行程操作；65–90 IPC |
| Ch04 Threads & Concurrency | 3–22 Thread 概念；23–31 Multicore；33–41 映射；43–71 Libraries 與 Implicit Threading；73–98 Threading Issues |
| Ch05 CPU Scheduling | 3–14 概念與指標；16–53 排程演算法；55–59 Thread Scheduling；61–78 多處理器 |
| Ch06 Synchronization Tools | 3–30 Race Condition 與臨界區；32–43 Peterson；44–80 硬體同步；82–88 Mutex；90–108 Semaphore；110–135 Monitor 與 Liveness |
| Ch07 Synchronization Examples | 5–11 Bounded Buffer；13–19 Readers–Writers；21–31 Dining Philosophers |
| Ch08 Deadlock | 5–20 系統模型及死結特徵；22–32 處理及預防；33–45 避免；48–59 偵測及復原 |
| Ch09 Memory Management | 3–36 基礎與 Address Binding；38–57 連續配置；59–101 Paging/TLB；103–125 頁表結構；127–128 Swapping |
| Ch10 Virtual Memory | 3–6 虛擬記憶體；8–21 Demand Paging；23–37 COW；38–65 Replacement；66–71 Frame Allocation；72–86 Thrashing；87–104 Compression / Kernel Memory |

補充來源：Ch04 的 Amdahl 公式與數值例是由 PDF 23–31 多核心主題延伸的教材，並非該頁段原題；Ch05 SMT／硬體執行緒對應 PDF 70–73；Ch09 ASID／TLB 對應 PDF 85–89。以上均為 PDF 實際頁序。
