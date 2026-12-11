# OS and SP — Final Exam Preparation: Answers

Source: `OS and SP.pdf` (50 questions).

---

## File Systems

### 1. Three access methods — advantages
1. **Sequential access** — records are read/written in order, one after another (like a tape).
   - Simple to implement; only a current-position pointer is needed.
   - Very fast for reading a whole file (logs, media streaming, compilers reading source).
   - Works on any storage device, including tapes.
2. **Direct (random/relative) access** — file is a numbered set of fixed-size blocks; any block `n` can be read directly.
   - Immediate access to any record without reading earlier ones.
   - Ideal for databases and large files where only parts are needed.
   - Updates can be done in place.
3. **Indexed access** — an index (like a book index) holds keys → block pointers; search the index, then jump to the block.
   - Fast search by key, even in very large files.
   - Supports both sequential and direct use.
   - Multi-level indexes scale to huge files.

### 2. Three access methods — disadvantages
1. **Sequential**: slow to reach a record in the middle/end (must pass everything before it); inefficient for updates/inserts; poor for interactive or database workloads.
2. **Direct**: needs fixed-size records and a device that supports random access (disk, not tape); more complex to manage; reading the whole file in order gives no special benefit, and fragmentation can hurt performance.
3. **Indexed**: index takes extra storage; index must be updated on every insert/delete (overhead); two accesses (index + data) per lookup unless the index is cached; most complex to implement.

### 3. Three similarities: Tree, Acyclic Graph, General Graph
1. **Hierarchical organisation** — all three organise files in directories and subdirectories, starting from a root.
2. **Path names** — files are located with absolute or relative paths, and all support a current working directory.
3. **Grouping and isolation** — all allow users to group related files and give each user their own subdirectories; same file name can exist in different directories.

### 4. Three differences
| | Tree | Acyclic Graph | General Graph |
|---|---|---|---|
| **Sharing** | No sharing — each file has exactly one parent | Shared files/dirs via links (hard/soft) | Sharing via links, including links to ancestors |
| **Cycles** | Impossible | Not allowed (cycles are prevented) | Allowed |
| **Deletion / traversal** | Simple deletion; simple traversal | Need reference counts / dangling-pointer handling; a file may have several paths | Needs garbage collection and cycle detection; traversal can loop forever |

### 5. Logical directory structures — evolution
1. **Single-level** — one directory for all files of all users. Simple, but: name collisions, no per-user grouping.
2. **Two-level** — each user gets a User File Directory (UFD) under a Master File Directory (MFD). *Solves* name collisions between users and isolates them. *Issue*: users cannot group their own files, sharing is hard.
3. **Tree-structured** — arbitrary depth of subdirectories, current directory, relative/absolute paths. *Solves* grouping of files. *Issue*: no sharing of a file/directory between users.
4. **Acyclic graph** — allows shared files/subdirectories via links. *Solves* sharing. *Issue*: multiple paths to one file, deletion complexity (dangling pointers).
5. **General graph** — allows any links, including cycles. *Solves* full flexibility of linking. *Issue*: cycles → infinite traversal, unreachable self-referencing structures → needs garbage collection.

### 6. Why garbage collection matters in a General Graph
With cycles, a directory can reference itself (directly or indirectly). After deleting it from its parent, its reference count never drops to 0 because the cycle still points at it, so space is never freed even though it is unreachable from the root. A garbage collector traverses the file system from the root, marks everything reachable, and frees unmarked items — reclaiming the space that reference counting cannot. (It is expensive, which is why systems usually avoid cycles.)

### 7. Directory implementation — evolution
1. **Linear list** — list of (file name, pointer to data blocks). Simple to program. *Issue*: lookup, create, delete are O(n) — slow for big directories; must search to avoid duplicate names.
   - Variant: **sorted list / B-tree** improves search to O(log n) and gives sorted listings, but costs extra on insert.
2. **Hash table** — a linear list plus a hash table: hash(file name) → entry. *Solves* the slow search: lookup becomes ~O(1). *Issues*: collisions (two names, same slot) and fixed table size → solved with **chaining** or **open addressing**, and with resizing/rehashing when the table grows.

### 8. O(1) lookup yet load factor can be 1
Load factor α = n / m (items / slots). O(1) is the *average* cost of a lookup, which is O(1 + α). With α = 1, there is on average one item per slot, so the expected cost is O(1 + 1) = O(2) = O(1) — still constant. α = 1 just means the table is "full on average"; a good hash function spreads items evenly so each bucket's chain stays short. Constant time holds as long as α stays bounded by a constant (tables are resized when α exceeds a threshold).

### 9. More items than slots?
- **With chaining: yes.** Each slot holds a linked list, so n > m is allowed; α > 1. Performance degrades gradually (O(1 + α)), so the table is usually resized/rehashed.
- **With open addressing: no.** Every item must occupy its own slot, so n ≤ m (α ≤ 1). When it fills up, the table must be enlarged and rehashed.

### 10. Chaining vs open addressing
- **Chaining**: each slot stores a pointer to a linked list. On collision, the new item is appended to that slot's list. Search: hash to the slot, then walk the list. Simple, deletion is easy, works with α > 1; costs extra memory for pointers.
- **Open addressing**: all items live in the table itself. On collision, probe other slots in a fixed sequence until a free one is found — **linear probing** (h+1, h+2…), **quadratic probing** (h+1², h+2²…), or **double hashing** (second hash gives step). Search follows the same probe sequence. No extra pointers, cache-friendly; but needs α < 1, suffers clustering, and deletion needs "tombstone" markers.

### 11. Load factor vs load balancing
- **Load factor** — a *data-structure* metric: α = items / slots in a hash table. It measures how full the table is and predicts collision rate; used to decide when to resize.
- **Load balancing** — a *system-level* technique: distributing work (requests, processes, I/O, data) evenly across multiple resources (CPUs, servers, disks) so none is overloaded.
- Connection: a good hash function "load-balances" keys across buckets, but load factor is a number, load balancing is an activity.

### 12. Importance of the Virtual File System (VFS)
VFS is an abstraction layer in the kernel between system calls (`open`, `read`, `write`) and concrete file systems (ext4, NTFS, FAT, NFS…).
- **One uniform interface** — applications use the same calls regardless of the file system or device.
- **Multiple file systems at once** — local and network file systems mounted into one tree.
- **Extensibility** — new file systems plug in by implementing the VFS operations (vnode/inode objects).
- **Optimisation** — shared caching (inode cache, dentry cache, page cache) for all file systems, so lookups and reads are fast.
- **Transparency** — network files look like local files.

### 13. "Directory structure is the engine, file system is the backend"?
Partly agree, as an analogy. The **directory structure** is the logical, user-facing organisation: it drives naming, navigation, lookup and sharing — it decides *where* a name points, so it "drives" every file access. The **file system** is the implementation underneath: allocation of blocks, free-space management, metadata, journaling, storage on the device — the backend that actually stores data. But the directory structure is itself *part of* the file system (directories are special files the file system stores), so it is not a separate engine; the file system is the whole system, with the directory as its front-end/index layer and allocation/storage as its back end.

---

## Concurrency

### 14. "Every parallel execution is concurrent, but not every concurrent execution is parallel"
- **Concurrency**: multiple tasks are *in progress* during the same time period (their lifetimes overlap), whether or not they run at the same instant.
- **Parallelism**: multiple tasks *execute at the same instant* on different cores/processors.
- If tasks run in parallel, they are certainly in progress together → concurrent. But on a single core, tasks can be interleaved by time-slicing — concurrent, yet only one runs at any instant → not parallel. Parallelism is a subset of concurrency.

### 15. One thread on one CPU core = concurrency?
No. Concurrency needs at least two tasks whose executions overlap in time. A single thread on one core executes one instruction stream sequentially — there is nothing to interleave. Concurrency appears with **two or more** threads/processes on one core (time-slicing). (The thread can still overlap with I/O devices working in the background, but that is hardware concurrency, not the thread itself being concurrent.)

### 16. What makes concurrency and parallelism different
- **Concurrency** is about *structure / dealing with* many tasks: interleaving, switching between them; possible on one core. Goal: responsiveness, resource sharing.
- **Parallelism** is about *execution / doing* many tasks simultaneously; requires multiple cores/CPUs. Goal: speed-up/throughput.
- Concurrency = illusion of simultaneity (time-slicing); parallelism = real simultaneity (hardware).

### 17. Preemptive policy and time quantum
- **Preemptive policy**: the OS can forcibly take the CPU away from a running process/thread (e.g. when a timer interrupt says its time quantum has expired or a higher-priority task arrives), without waiting for it to give up the CPU voluntarily. The context switch saves its state and loads another.
- **Why important**: prevents one process from monopolising the CPU (infinite loops, long jobs), gives fairness and good response time for interactive tasks, and makes the system robust.
- **Quantum trade-off**:
  - *Too small* → many context switches; switch overhead (saving/restoring registers, cache/TLB flushes) eats CPU time → low throughput.
  - *Too large* → behaves like FCFS; poor response time, interactive tasks wait.
  - Rule of thumb: quantum much larger than context-switch time, but small enough that ~80% of CPU bursts finish within one quantum.

### 18. Does context switching happen on preemption?
Yes — preemption always causes a context switch (the running task is removed and another is loaded). But not every context switch comes from preemption: switches also happen **voluntarily** (process blocks for I/O, waits on a lock, calls `sleep`/`yield`, or terminates). So: preemption ⇒ context switch, but context switch ⇏ preemption.

### 19. Why context switching is between Running and Ready
A context switch means taking the CPU from one task and giving it to another. Only a **Running** task holds the CPU, and only a **Ready** task is eligible to receive it (it is loaded and waiting only for the CPU). A **Waiting/Blocked** task cannot run until its event (I/O) completes — it must first move to Ready. **New** tasks must be admitted to Ready first; **Terminated** ones are done. So the scheduler/dispatcher always picks from the Ready queue to replace the Running task. (The running task itself may leave to Ready, Waiting or Terminated.)

### 20. Two similarities of concurrency challenges
(Challenges: race conditions, deadlock, starvation, livelock.)
1. **Same root cause — shared resources accessed by multiple tasks**: all arise because concurrent tasks compete for shared data, locks or CPU time with no or poor coordination.
2. **Non-deterministic and timing-dependent**: they depend on scheduling order/interleaving, so they appear unpredictably, are hard to reproduce and debug, and are solved by synchronisation mechanisms (mutexes, semaphores, ordering rules, fair scheduling).

(Also: all reduce correctness or progress of the system.)

### 21. Four conditions for deadlock (Coffman) — all must hold
1. **Mutual exclusion** — a resource can be held by only one process at a time.
2. **Hold and wait** — a process holds at least one resource while waiting for others.
3. **No preemption** — resources cannot be forcibly taken; only released voluntarily.
4. **Circular wait** — a cycle P1 → P2 → … → Pn → P1, each waiting for a resource held by the next.
Breaking any one of them prevents deadlock.

### 22. Fairness and aging vs starvation
- **Starvation**: a process waits indefinitely because others (e.g. higher priority) are always chosen first.
- **Fairness**: the scheduler guarantees every process gets a share of the CPU/resource within bounded time — e.g. round robin, FIFO queues for locks, fair-share scheduling. No one is skipped forever.
- **Aging**: gradually increase the priority of a process the longer it waits (e.g. +1 priority every N ms). Eventually even the lowest-priority process becomes highest priority and runs, then its priority resets.

### 23. Two similarities: Mutex vs Semaphore
1. **Both are synchronisation primitives** that protect critical sections / shared resources and prevent race conditions.
2. **Both block (or sleep) waiting tasks** with atomic operations — lock/unlock vs wait (P)/signal (V) — supported by the OS/hardware, and both can lead to deadlock if misused.

### 24. Two differences
1. **Count / number of holders**: a mutex is binary — exactly one owner at a time. A counting semaphore has an integer value and allows up to *N* tasks to access a pool of resources.
2. **Ownership / purpose**: a mutex has an owner — only the thread that locked it can unlock it; used for **mutual exclusion**. A semaphore has no owner — any thread can signal it; used for **signalling/coordination** (e.g. producer–consumer) as well as resource counting.

### 25. "Concurrency and parallelism can be observed in main memory"
Agree.
- **Concurrency**: many processes are resident in memory at once (multiprogramming); their address spaces coexist and the CPU interleaves among them. Threads of one process share the same memory concurrently (shared memory IPC) — hence the need for locks.
- **Parallelism**: on multi-core systems, several cores read/write main memory at the same instant through caches and the memory controller (multi-channel memory, DMA from devices while the CPU runs). Cache coherence protocols exist precisely because of truly parallel memory access.

### 26. Deadlock in CPU scheduling?
In the strict sense, no: the CPU is a **preemptible** resource — the OS can always take it back via timer interrupts, so the "no preemption" condition fails and the CPU itself cannot be the cause of a deadlock. Scheduling problems on the CPU show up as **starvation**, not deadlock. However, processes that are being scheduled can still deadlock over *other*, non-preemptible resources (locks, devices), and in a non-preemptive scheduler with spinlocks/priority inversion the system can effectively hang. So deadlock is a resource-allocation problem, not a CPU-scheduling one.

---

## Virtualization

### 27. Virtual Machines vs Containers
- **VM**: virtualises the **hardware**. A hypervisor runs multiple full guest OSes, each with its own kernel. Strong isolation; heavy (GBs, boots in minutes).
- **Container**: virtualises the **operating system**. Containers share the host kernel; isolation via namespaces and cgroups. Lightweight (MBs, starts in seconds), but weaker isolation and must use the host's OS type.
- Main difference: **own kernel (VM) vs shared kernel (container).**

### 28. Full virtualization
The guest OS runs **unmodified** and does not know it is virtualised. It runs in a less privileged ring; when it executes a privileged/sensitive instruction, the instruction **traps** to the hypervisor, which emulates it (**trap-and-emulate**). Sensitive instructions that do not trap on x86 are handled by **binary translation** — the hypervisor rewrites those guest kernel instructions on the fly into safe sequences. Memory is virtualised with shadow page tables. + Runs any OS; – overhead from trapping/translation. (e.g. VMware early versions.)

### 29. Paravirtualization
The guest OS kernel is **modified** to know it runs on a hypervisor. Instead of executing privileged instructions, it makes explicit **hypercalls** (like system calls to the hypervisor) for page-table updates, I/O, interrupts. No binary translation or expensive traps → better performance, especially I/O. – Requires modifying the OS source (hard for closed OSes like Windows). (e.g. Xen.)

### 30. Hardware-assisted virtualization
The CPU provides virtualization extensions (**Intel VT-x, AMD-V**): a new privileged mode (VMX root for the hypervisor, non-root for guests). Guests run **unmodified** directly on the CPU, in their normal ring 0 of non-root mode; sensitive instructions automatically cause a **VM exit** to the hypervisor, which handles them and does a **VM entry** back. A control structure (VMCS/VMCB) stores guest state. Memory is handled by **EPT/NPT** in hardware. + No binary translation, no OS modification, near-native speed.

### 31. Shadow page table and its importance
In a VM there are three address levels: Guest Virtual (GVA) → Guest Physical (GPA) → Host Physical (HPA). The guest's page table only maps GVA→GPA, but the real MMU needs GVA→HPA. A **shadow page table** is maintained by the hypervisor, directly mapping **GVA → HPA**, and it is the table actually loaded into the MMU. The hypervisor write-protects the guest page tables, traps any change, and updates the shadow table to match.
- **Importance**: lets unmodified guests use virtual memory on hardware without nested paging; guarantees isolation (a guest can never map host memory it doesn't own). Cost: many traps → overhead, and extra memory per process.

### 32. Without a shadow page table, can a VM save data in host physical memory?
Yes — via **hardware-assisted nested paging (EPT on Intel / NPT on AMD)**. The guest manages its own page table (GVA→GPA) freely; the hypervisor maintains a second table (GPA→HPA). On a TLB miss, the MMU performs a **two-dimensional page walk** through both tables in hardware, producing GVA→HPA and caching it in the TLB. No shadow table, no trapping on guest page-table updates. (Paravirtualization is another way: the guest asks the hypervisor via hypercalls to install validated mappings directly.)

### 33. "Without EPT, NPT and shadow tables, VM data cannot be saved on host physical memory"
The guest thinks its "physical" addresses (GPA) are real RAM, but they are just an illusion created by the hypervisor. Something must translate GPA to the real HPA:
- **Shadow page tables** (software), or
- **EPT/NPT** (hardware nested paging).
Without such a translation layer, the guest's addresses would either point at wrong host memory (corrupting the host and other VMs — no isolation) or could not be resolved at all. So one of these mechanisms (or paravirtual hypercalls doing the equivalent) is required for VM data to land safely in the right host frames. The statement is essentially correct for unmodified guests.

### 34. Shadow page table vs shadow copy — the same?
No.
- **Shadow page table**: a *memory-virtualization* structure mapping GVA→HPA, kept in sync with the guest page table by the hypervisor, used for address translation.
- **Shadow copy** (shadow paging / copy-on-write): a *data-preservation* technique — when data is modified, a copy is written to a new location and the original is kept until the change commits (used in snapshots, VM checkpoints, Windows Volume Shadow Copy, live-migration pre-copy). Its purpose is consistency/backup, not translation.
They share the word "shadow" (a hidden duplicate), but the purpose differs.

### 35. Why discuss cloud computing when discussing virtualization
Virtualization is the **foundation** of cloud computing. The cloud's key properties come from it:
- **Resource pooling / multi-tenancy** — many customers' VMs/containers on the same physical servers.
- **Rapid elasticity** — VMs created, cloned, resized and destroyed in seconds.
- **On-demand self-service & measured service** — virtual resources can be provisioned via API and metered.
- **Live migration, snapshots, high availability.**
IaaS sells VMs directly; PaaS and FaaS run on top of virtualized infrastructure. So virtualization is the technology, the cloud is the service model built on it — and the cloud is also where virtualization's security risks matter most.

### 36. Two risks of live migration
1. **Data exposure in transit (confidentiality/integrity)** — VM memory, including passwords, keys and session data, is sent over the network; if not encrypted/authenticated, a **MitM** can read or modify it, or inject a malicious VM.
2. **Unauthorised / malicious migration and availability issues** — an attacker controlling the migration interface can move a VM to a compromised host or flood hosts with migrations (DoS); a failed migration or long downtime can cause data loss or service outage. Also, security policies (firewall rules, access controls) may not follow the VM to the new host.

### 37. Microkernel vs monolithic hypervisors and attacks
No, not to the same degree. A **microkernel-based hypervisor** (e.g. Hyper-V, Xen-style) keeps only minimal code (scheduling, memory, IPC) in the most privileged layer; drivers and management run in separate, less-privileged partitions. Small **Trusted Computing Base** → small attack surface, and a compromised driver is isolated. A **monolithic hypervisor** (e.g. ESXi, KVM style) puts drivers and many services inside the hypervisor itself: larger codebase → more bugs, bigger attack surface, and one compromised component (e.g. a device driver) compromises the whole hypervisor and all VMs. Monolithic designs gain performance, not security minimisation.

### 38. How virtualization addresses the CIA triad
- **Confidentiality** — strong isolation between VMs (separate address spaces via EPT/shadow tables, separate virtual devices); one tenant cannot read another's memory/disk; encrypted VM images.
- **Integrity** — snapshots and checkpoints allow rollback to a known-good state; the hypervisor controls and validates privileged operations; VM introspection can detect tampering; immutable images.
- **Availability** — live migration (move VMs off failing hosts), high-availability clustering, quick restore from snapshots/backups, resource limits preventing one VM from starving others.
(Caveat: the hypervisor becomes a single point of failure — hyperjacking, VM escape.)

### 39. High confidentiality, low integrity and availability — dominant risk
Dominant risk: **data corruption / tampering and service outage**. Data is well kept secret, but it can be modified without detection (low integrity) — leading to wrong, untrustworthy data and decisions — and it may be unavailable when needed (DoS, failures, no backups). Of the two, the **integrity** risk is usually the most dangerous: the owner keeps using corrupted data believing it is correct; confidential but wrong data is worthless. In business terms the system is "secure but unusable/unreliable".

### 40. High confidentiality, integrity and availability — dominant risk
No CIA weakness dominates; the residual risks are:
- **Over-trust / insider and human risk** — social engineering, compromised authorised accounts, insider misuse bypass technical controls.
- **Complexity and cost** — strong controls in all three pillars are expensive and complex; complexity creates misconfiguration risk, and conflicts between pillars (strong confidentiality controls can reduce availability/usability).
- **Unknown/zero-day threats** — no system is 100% secure.
So the dominant risk becomes the human factor/insider threat and misconfiguration, plus the risk of complacency.

### 41. Authorization addresses confidentiality?
Mostly correct, but incomplete. Authorization (access control) decides **who can do what**: preventing unauthorised **read** access protects **confidentiality**. But it also controls write/modify/delete rights, so it protects **integrity**, and it can restrict who can stop/consume services, which supports **availability**. So authorization addresses confidentiality primarily, but not exclusively. (And it relies on authentication first.)

### 42. Salting and hashing
- **Hashing**: the system stores `H(password)` using a one-way function (preferably slow: bcrypt, scrypt, Argon2, PBKDF2), never the plaintext. At login, hash the entered password and compare. If the database leaks, attackers don't get plaintext.
- **Problem**: identical passwords give identical hashes; attackers use precomputed **rainbow tables** and dictionary attacks.
- **Salting**: generate a unique random salt per user and store `H(salt || password)` along with the salt. Same passwords → different hashes; rainbow tables become useless; attackers must crack each password separately.
- (Optional **pepper**: secret value stored outside the DB.)

### 43. Complementarity of the three authentication methods
The three factors:
1. **Something you know** — password, PIN. Cheap, easy; but can be guessed, phished, leaked.
2. **Something you have** — phone OTP, smart card, security key. Hard to steal remotely; but can be lost or stolen physically.
3. **Something you are** — biometrics (fingerprint, face). Always with you, hard to share; but can't be changed if compromised, false matches.
Each covers the others' weaknesses: a stolen password is useless without the token; a stolen token is useless without the PIN/biometric; biometrics add identity binding. Combined in **MFA**, an attacker must defeat several independent mechanisms at once.

### 44. RBAC vs ABAC
- **RBAC (Role-Based Access Control)** — permissions are assigned to **roles** (admin, teacher, student); users get roles. Access = "does the user's role have this permission?". Simple, easy to audit; but coarse — "role explosion" when fine-grained rules are needed.
- **ABAC (Attribute-Based Access Control)** — access decisions are made by **policies over attributes** of the user (department, clearance), resource (owner, sensitivity), action and environment (time, location, device). E.g. "doctors may read records of their own patients during working hours from the hospital network". Fine-grained, dynamic, context-aware; but complex to design and audit.

### 45. Shared security responsibility in the cloud
Security is split between the **cloud provider** and the **customer**: the provider secures *the cloud* (physical data centres, hardware, network, hypervisor), and the customer secures *what they put in the cloud* (data, identities/access, configuration, applications). The split shifts with the service model:
- **IaaS** — customer manages OS, patches, middleware, apps, data, firewall config.
- **PaaS** — provider also manages OS and runtime; customer manages apps, data, access.
- **SaaS/FaaS** — provider manages almost everything; customer still owns data, user access and configuration.
Logic: whoever controls a layer is responsible for securing it; the customer is **always** responsible for their data and identities. Most cloud breaches come from customer-side misconfiguration.

### 46. Three similarities: IaaS, PaaS, FaaS
1. **Cloud delivery on virtualized infrastructure** — all run on the provider's shared, virtualized data centres (multi-tenancy).
2. **On-demand, elastic, pay-as-you-go** — resources are provisioned via self-service and billed by usage; no upfront hardware.
3. **Shared responsibility model** — security is split between provider and customer; the customer always owns their data and access control.

### 47. Three differences
| | IaaS | PaaS | FaaS (serverless) |
|---|---|---|---|
| **What you get / manage** | VMs, storage, network; you manage OS, runtime, apps | A platform/runtime; you manage only the app and data | Individual functions; you manage only the code |
| **Control vs convenience** | Most control, most admin work | Medium | Least control, least admin |
| **Scaling & billing** | You configure scaling; pay per VM running time | Platform autoscaling; pay per app instances | Event-driven, scales to zero automatically; pay per invocation/execution time |
| Example | AWS EC2 | Heroku, Google App Engine | AWS Lambda |

### 48. Buffer in journaling vs caching
- **Journaling buffer** (log): changes are first written to a journal (a log area on disk) **before** being applied to the file system. Purpose: **reliability / crash consistency** — after a crash, replay or discard the journal to restore a consistent state. It holds *pending changes* and must reach persistent storage.
- **Cache buffer** (buffer cache/page cache): keeps copies of frequently used disk blocks in **RAM**. Purpose: **performance** — avoid slow disk access; writes may be delayed (write-back). It holds *copies of data*, is volatile and can be lost in a crash.
- In short: journaling buffer = safety (durability, consistency); cache buffer = speed.

### 49. Acronyms
| Acronym | Meaning |
|---|---|
| **DDoS** | Distributed Denial of Service — many compromised machines flood a target to make it unavailable |
| **MitM** | Man-in-the-Middle — attacker secretly intercepts/modifies communication between two parties |
| **SSO** | Single Sign-On — one login gives access to multiple systems |
| **VMs** | Virtual Machines — software emulation of a full computer running its own OS on a hypervisor |
| **EPT** | Extended Page Tables — Intel hardware nested paging (GPA→HPA) |
| **NPT** | Nested Page Tables — AMD's equivalent of EPT (also called RVI) |
| **IPC** | Inter-Process Communication — mechanisms for processes to exchange data (pipes, shared memory, message queues, sockets) |
| **Mutex** | Mutual Exclusion — a lock allowing only one thread into a critical section |
| **CRUD** | Create, Read, Update, Delete — basic data operations |
| **VFS** | Virtual File System — kernel abstraction layer over different file systems |
| **FAT** | File Allocation Table — simple file system (FAT12/16/32, exFAT) using a table of linked clusters |
| **NTFS** | New Technology File System — Windows journaling file system with ACLs, MFT |
| **APFS** | Apple File System — macOS/iOS file system with copy-on-write, snapshots, encryption |
| **HDFS** | Hadoop Distributed File System — distributed FS storing large files in replicated blocks across a cluster |
| **RAID** | Redundant Array of Independent (Inexpensive) Disks — combining disks for redundancy and/or performance (RAID 0, 1, 5, 6, 10) |

### 50. Surprise question
Unknown in advance — review all the topics above.
