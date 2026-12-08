# FINAL PRACTICE: WRITTEN QUESTIONS

**Operating Systems and System Programming** · Chapters IV–VII + labs, with a short I–III review

> **How to use**
>
> Write each answer on paper before reading the model answer. Model answers are in **Part 2**, using the same numbers. Questions marked ★ need reasoning or a calculation, not just a definition. Everything comes from the course slides and labs; anything extra is marked *(added)*.

## Part 1: Questions

### Chapter IV: Files and directories

**1.** Define a file system. What would a storage device look like without one?

**2.** List the six file attributes and explain each in one line. Where does the OS keep this metadata?

**3.** List the six file operations. What is the difference between *opening* a file and *seeking* in it?

**4.** Compare sequential, direct and indexed access. Give a typical use for each.

**5.** What is a directory? Give its purpose and its five operations.

**6.** Describe the five logical directory structures, with one advantage and one disadvantage of each.

**7.** ★ Why does a two-level directory structure prevent name collisions between users, and what does it still not allow?

**8.** ★ Why does a general-graph directory need garbage collection while an acyclic-graph directory does not?

**9.** ★ Using the slide's hash function (sum of letter positions, mod 10), compute the slots for "Alice", "Bob" and "Dave". What happens when "Alicia" is added, and how can it be handled?

**10.** What is the load factor of a hash table, and how does it affect performance?

**11.** ★ Compare a linear list, a hash table and a balanced tree for directory implementation (search cost, ordering, scalability). For 1,000,000 files, how many checks does a linear list need in the worst case, and how many does a balanced tree need?

**12.** Explain pathname resolution for `/home/user/file.txt`.

### Chapter IV: File system internals

**13.** List the five objectives of a file system.

**14.** Describe the layers of a file system. Which layers are always present, and which depend on the OS?

**15.** What is the Virtual File System (VFS), and why is it useful?

**16.** Classify and briefly describe: FAT, NTFS, ext4, APFS, NFS, HDFS, procfs, tmpfs.

**17.** ★ Compare contiguous, linked and indexed allocation. Which one would you choose for a file that needs frequent random access, and why?

**18.** ★ Explain the bit-vector (bitmap) method of free-space management. Given the bitmap `1 1 0 0 1 0 1 1`, which blocks are free?

**19.** What is journaling, and how does it protect a file system from crashes?

**20.** Explain the buffer cache and read-ahead.

**21.** ★ Compare RAID 0, RAID 1 and RAID 5. Which should a system choose if (a) speed is all that matters, (b) data must survive a disk failure with a full copy?

**22.** Explain the difference between a file system and a directory structure.

**23.** ★ In the week 9 lab, what does each of these do: `rglob("*")`, `p.stat().st_size`, `p.stat().st_mtime`, `p.suffix`, skipping names starting with `~$`? How does the lab relate to Chapter IV?

### Chapter V: Concurrency

**24.** Define concurrency. How is it achieved on a single-core CPU, and what changes on a multicore CPU?

**25.** ★ Time-slicing is called a *policy* and context switching a *mechanism*. Explain the difference.

**26.** ★ What is the trade-off when choosing the size of the time quantum?

**27.** ★ For each transition, say whether a context switch happens and why: New → Ready, Ready → Running, Running → Waiting, Waiting → Ready, Running → Terminated.

**28.** What is the difference between the scheduler and the dispatcher?

**29.** Give four reasons concurrency is important. Why does the slide say it does not always "simplify" design?

**30.** What is a thread? Compare user-level and kernel-level threads.

**31.** ★ Compare the Many-to-One, One-to-One and Many-to-Many multithreading models. Why does Many-to-One give no true parallelism?

**32.** ★ Two threads each run `counter++` 1,000,000 times. The result is below 2,000,000 and changes every run. Explain exactly why, name the problem, and give a fix.

**33.** What is a critical section? State the three requirements for a correct critical-section solution.

**34.** Define deadlock and state the four Coffman conditions.

**35.** ★ Explain how to prevent deadlock by breaking hold-and-wait and circular wait. Why is breaking one condition enough?

**36.** ★ Distinguish deadlock, starvation and livelock: thread state, duration, and an example or fix for each.

**37.** Compare a mutex, a semaphore and a condition variable, using the printer examples.

**38.** ★ Why can a mutex not express "at most 3 jobs at a time"? What does?

**39.** What is the producer-consumer problem? What is a buffer?

**40.** Define IPC. Compare pipes, shared memory and sockets.

**41.** ★ Shared memory is the fastest IPC. Why, and what is its danger?

**42.** ★ Explain "Parallelism ⊆ Concurrency" with an example of each.

### Chapter VI: Virtualization

**43.** Define virtualization and give its four benefits.

**44.** Describe the five types of virtualization, with an example of each.

**45.** Define VM, hypervisor, guest OS and host machine.

**46.** ★ Compare Type 1 and Type 2 hypervisors. Which type is VMware Workstation, used in our lab?

**47.** ★ Compare full virtualization (binary translation), paravirtualization and hardware-assisted virtualization: is the guest modified, and how are privileged instructions handled? Use the slide's "guest in a house" analogies.

**48.** What is vCPU scheduling? Explain it with the kitchen analogy.

**49.** ★ Explain the two mapping levels of memory virtualization. What is a shadow page table, and what do EPT/NPT replace it with?

**50.** What is I/O virtualization, and why is it needed?

**51.** ★ Compare virtual machines and containers on isolation, performance, boot time, resource use and use case. Why do containers boot faster?

**52.** What do Docker and Kubernetes each do? Define a pod, a node, a service and a controller.

**53.** ★ Compare IaaS, PaaS and serverless/FaaS: who manages what, with an example of each.

**54.** What is live VM migration, and how does it relate to load balancing? Give its use cases and challenges.

**55.** Explain dynamic resource allocation: auto-scaling, overcommitment and elastic load balancing.

**56.** ★ Explain VM escape, side-channel attacks and hypervisor vulnerabilities. Which mitigation fits each?

**57.** ★ In the VMware lab, what happens when you start a VM with no OS? What does a snapshot do?

### Chapter VII: Security basics

**58.** Define security. Explain the CIA triad, the question each pillar answers, and one OS mechanism for each.

**59.** ★ The triad allows 8 combinations of high/low. Why 8? Describe the two extreme cases.

**60.** List six OS-related threats and say which CIA pillar(s) each mainly harms. Why is privilege escalation the worst?

**61.** ★ Distinguish authentication and authorization, with an example of each.

**62.** How are password systems strengthened? Explain salting and hashing.

**63.** What is MFA? Why is "password + PIN" not real MFA *(added reasoning)*?

**64.** ★ Explain SSO. What is the relation between OpenID Connect and OAuth 2.0?

**65.** ★ Compare DAC, MAC, RBAC and ABAC with an example of each. What is the reference monitor?

**66.** Name five security tools and what each does. How does an IDS differ from an IPS?

**67.** Explain the shared responsibility model, VM isolation and container security.

**68.** List five best practices for users and administrators.

**69.** ★ (Slide discussion question) A hospital needs instant access to patient records in emergencies, even offline, but the data is very sensitive. How should it balance confidentiality and availability?

**70.** ★ (Slide discussion question) Do strict technical controls (MFA, password managers) make security awareness training less or more important?

### Review: Chapters I–III

**71.** What is an operating system? Name its five roles and three core components.

**72.** Compare a monolithic kernel and a microkernel.

**73.** Define a process and a thread. Why is a thread called a lightweight process?

**74.** What is a zombie process? How is it different from an orphan?

**75.** ★ Compare internal and external fragmentation. Which does paging solve?

**76.** ★ Page size 1024 bytes, logical address 2100, page 2 is in frame 7. Compute the physical address.

**77.** ★ Reference string 1, 2, 3, 1, 4, 1, 2 with 3 frames: count the page faults for FIFO and LRU.

## Part 2: Model Answers

### Chapter IV: Files and directories

**1.** A **file system** is the method and data structures an OS uses to **control how data is stored and retrieved** on storage. Without one, the data on a disk would be **one large block**, with no way to tell where one piece of data ends and the next begins: no names, no boundaries, no protection.

**2.** **Name** (human-readable identifier), **Type** (kind of data, e.g. .txt/.jpg/.exe), **Location** (pointer to where the data is stored), **Size** (current size), **Protection** (access-control information), **Time/Date** (creation, modification, access timestamps). The OS keeps them in metadata structures separate from the data: **inodes** (Unix/Linux), the **MFT** (NTFS), or file control blocks.

**3.** Creation, writing, reading, deleting, opening/closing, seeking. **Opening** prepares the file for access (loads its metadata, allocates resources); closing releases them. **Seeking** moves the **file pointer** to a specific position inside an already open file, without reading or writing.

**4.** **Sequential:** data read in linear order from start to end (text files, logs). **Direct:** any block accessed immediately by its number (databases). **Indexed:** an index maps keys to blocks; look up the index, then jump to the block (large files with frequent random access). Sequential is simplest; direct is fastest for random access; indexed pays for an index but makes key lookups fast.

**5.** A **directory** is a **special type of file** used to organize and manage other files and directories. Purpose: organize files into a **hierarchy** and enable **grouping, searching and access control**. Operations: **create, delete** (usually only when empty), **list** files, **rename, traverse**.

**6.**

| Structure | Advantage | Disadvantage |
|---|---|---|
| Single-level (all files in one directory) | Simplest | Name collisions; slow search; no grouping |
| Two-level (MFD → one UFD per user) | Same name allowed for different users; privacy | No sharing; no subdirectories |
| Tree (hierarchy of subdirectories) | Scalable; easy search and sorting | Hard to share between users; deep trees complicate search |
| Acyclic graph (sharing via links, no cycles) | Files shared; changes visible to all | Complex; deletion must remove all references |
| General graph (cycles allowed) | Most flexible | Most expensive; needs garbage collection |

**7.** Each user has a separate **User File Directory (UFD)**, and the **Master File Directory (MFD)** points to each user's UFD. A name only needs to be unique **inside one UFD**, so two users can both have `report.txt`. It still does **not** allow **sharing** files between users or creating **subdirectories**, and one user cannot group their own files.

**8.** In an **acyclic graph**, links cannot form loops, so the system can keep a **reference count** per file and delete it when the count reaches zero. In a **general graph**, a directory can link back to an ancestor, forming a cycle. A cycle that nobody can reach any more still has non-zero counts (members point to each other), so counting never frees it. **Garbage collection** must traverse from the root, mark what is reachable, and reclaim the rest. Cycles also risk **infinite loops** during traversal.

**9.** Alice = A1 + l12 + i9 + c3 + e5 = **30** → 30 mod 10 = **slot 0**. Bob = 2 + 15 + 2 = **19** → **slot 9**. Dave = 4 + 1 + 22 + 5 = **32** → **slot 2**. "Alicia" also hashes to **slot 0**: a **collision**. Fixes: **chaining** (slot 0 holds a small list with both names) or **open addressing** (probe for the next free slot, e.g. slot 1). *(Check: Alicia = 1+12+9+3+9+1 = 35 → slot 5 with this exact function; the slide uses it as an example of a collision. In the exam, follow the slide: both go to slot 0.)*

**10.** **Load factor = number of items ÷ number of slots.** Low → few collisions → close to **O(1)**. High → many collisions → performance approaches **O(n)**. When it gets too high, the table **resizes** (bigger array) and **rehashes** every entry.

**11.**

| | Linear list | Hash table | Balanced tree |
|---|---|---|---|
| Search | O(n) | O(1) average | O(log n) |
| Ordered? | Insertion order | No | Yes (sorted) |
| Scales? | No | Yes | Yes |

For 1,000,000 files: linear list up to **1,000,000 checks**; balanced tree about **20 checks** (2²⁰ ≈ 1,000,000).

**12.** The OS starts at the **root directory `/`**, looks up `home` in the root's entries, then `user` inside `home`, then finds **`file.txt`** in `user`'s directory entries. Each step is a directory lookup, so the directory implementation (list, hash, tree) decides how fast resolution is.

### Chapter IV: File system internals

**13.** **Storage management** (allocate/free space, prevent fragmentation), **data organization** (hierarchy of directories), **access control** (permissions), **data integrity** (consistency, e.g. journaling), **performance optimization** (caching, indexing, efficient allocation).

**14.** User application (requests operations) → **logical file system** (metadata, names, directories, permissions; ext4, NTFS, APFS) → **VFS** (one interface over many file systems) → **physical file system** (stores the data blocks) → **partitions** (divisions of the device). **Always present:** user application, logical FS, physical FS. **OS-dependent:** VFS (part of the kernel; in Linux, macOS, Android, often not in simple embedded systems) and partitions (optional; a FS can use a whole disk).

**15.** The **VFS** is a **middleware layer in the kernel** that lets the OS support **several file systems (ext4, FAT32, NTFS) through one common interface**. Applications call the same `open`/`read`/`write` whatever the underlying file system is, for example when reading a FAT32 USB stick on Linux.

**16.** **Disk-based:** **FAT** (simple, older Windows, a file allocation table tracks blocks), **NTFS** (journaling, encryption, large files, Master File Table), **ext4** (Linux default, journaling, extents), **APFS** (Apple's newer FS for Macs and iOS; HFS is the older one). **Network/distributed:** **NFS** (remote file access over a network), **HDFS** (big data across clusters). **Special-purpose:** **procfs** (`/proc`, a virtual FS showing process and system information), **tmpfs** (files stored in **RAM**: fast but volatile).

**17.**

| | Contiguous | Linked | Indexed |
|---|---|---|---|
| How | Consecutive blocks | Each block points to the next | Index block lists all blocks |
| + | Fast sequential and random access | No external fragmentation; files grow | Efficient random access; large files |
| − | External fragmentation; hard to grow | Poor random access | Index overhead |

For frequent random access in a file that may grow: **indexed**, because any block is found with one lookup in the index, without walking a chain (linked) and without needing one free contiguous region (contiguous). (Contiguous is also fast if the file never grows.)

**18.** Each disk block is one bit: **0 = free, 1 = allocated**. Bitmap `1 1 0 0 1 0 1 1` (blocks 0–7): free blocks are **2, 3 and 5**. It is compact and efficient for small to medium storage; finding a free block means scanning for a 0.

**19.** **Journaling (write-ahead logging)** writes the intended changes to a **log first**, then applies them to the disk. If the system crashes mid-update, at restart the OS replays or discards the logged changes, so the file system stays **consistent** instead of half-updated. Used in **NTFS, ext3/ext4**. It protects **integrity**.

**20.** **Buffer cache:** keeps **frequently accessed disk blocks in RAM**, so repeated reads don't go to the slow disk. **Read-ahead:** when a file is read sequentially, the OS **prefetches the next blocks** before they are requested.

**21.** **RAID 0 (striping):** data split across disks; fastest, **no redundancy** (one disk fails → data lost). **RAID 1 (mirroring):** identical copies; survives a disk failure; costs double the space. **RAID 5 (parity):** distributed parity lets lost data be rebuilt; fault tolerance with less overhead than mirroring. (a) **RAID 0**; (b) **RAID 1**.

**22.** The **file system** is the whole framework for storing and managing files: metadata, block allocation, inodes, journaling, access control (inode table, superblock, data blocks, FAT), mostly behind the scenes. The **directory structure** is the hierarchical layout of folders and files (root `/`, `/home/christian/docs`) that users see and navigate. The directory structure is **part of** the file system: the user-friendly interface on top of the engine.

**23.** `rglob("*")` walks the directory tree **recursively** (traversal). `stat().st_size` reads the **size** attribute; `st_mtime` the **last-modified** time. `p.suffix` gives the extension, i.e. the **type**. Names starting with `~$` are Office **lock files**, skipped so they aren't counted as documents. The lab puts Chapter IV into practice: **attributes** (size, time, type, location), **directory traversal**, and asking the file system for metadata.

### Chapter V: Concurrency

**24.** **Concurrency** is the ability to **make progress on multiple tasks in overlapping time periods** by **interleaving** them, so each advances without waiting for the others to finish. On a **single core** it is done by **time-slicing and context switching**: only one instruction stream runs at any instant. On a **multicore CPU** tasks can also run in **true parallel**, one per core.

**25.** **Time-slicing** is a **policy**: a rule about **how long** each task gets (a quantum) before it is preempted. **Context switching** is the **mechanism**: **how** the swap is done (save the running task's state, restore the next one's). The scheduler's policy decides; the context switch carries out the decision.

**26.** **Too small** a quantum → many context switches → high **overhead** (time spent saving/restoring state, cache effects instead of useful work). **Too large** → each task runs long before others get a turn → poor **responsiveness**.

**27.** New → Ready: **no** (nothing has run, so there is no state). Ready → Running: **yes**, the incoming task's state is **restored**. Running → Waiting: **yes**, the state is **saved** and the core switches away. Waiting → Ready: **no**, just moved to the run queue (bookkeeping); the switch happens later at Ready → Running. Running → Terminated: a **final save**, never restored; the core is freed and another task is switched in.

**28.** The **scheduler** is the OS component that **decides** which ready task runs on a core, and when (the policy). The **dispatcher** **performs** the context switch that carries out the decision (the mechanism).

**29.** **Resource sharing** (CPU, memory, I/O shared by interleaving), **responsiveness** (UI keeps working while background tasks run), **utilization / latency hiding** (compute while another task waits for I/O; real throughput on multicore), **modularity** (concurrent problems are easier to structure). It does not always simplify design because it adds **synchronization complexity**: race conditions, deadlocks, livelocks.

**30.** A **thread** is a **lightweight unit of execution within a process** that shares memory and resources with the other threads of that process.

| | User-level | Kernel-level |
|---|---|---|
| Managed by | User-space library | OS kernel |
| Scheduling | OS unaware | OS schedules each thread |
| Blocking | One blocks → **whole process blocks** | Others continue |
| Speed | Faster switching | Slower (kernel involved) |

**31.** **Many-to-One:** many user threads on **one** kernel thread. Cheap and portable, but one blocking call blocks all, and there is **no parallelism** because the kernel sees only one schedulable thread, which can use only **one core** at a time. **One-to-One:** each user thread has its own kernel thread: true parallelism, but more overhead per thread. **Many-to-Many (M:N):** a runtime multiplexes M user threads onto a pool of N kernel threads: cheap switching **and** real parallelism, at the cost of complex two-level scheduling.

**32.** `counter++` is not atomic: it is **read → modify → write**. Possible interleaving: thread A reads 5, thread B reads 5, A writes 6, B writes 6, so two increments produce +1 and **one update is lost**. How many updates are lost depends on scheduling timing, so the result is **too low and different every run**. This is a **race condition** (lost update), and it can happen even on one core. **Fix:** make the increment a **critical section** protected by a **mutex** (lock → `counter++` → unlock), or use an atomic increment *(added)*.

**33.** A **critical section** is the part of a thread's code that **accesses a shared resource** and must be run by **at most one thread at a time**. Requirements: **Mutual exclusion** (at most one thread inside); **Progress** (if nobody is inside and some want to enter, one must be chosen without indefinite postponement); **Bounded waiting** (a limit on how many times others can enter before a waiting thread gets in: no starvation).

**34.** **Deadlock:** two or more threads are **permanently blocked**, each waiting for a resource held by another; nobody can proceed or will release (state: Waiting). Coffman conditions: **Mutual exclusion** (non-shareable resource), **Hold and wait** (holding while waiting for more), **No preemption** (resources released only voluntarily), **Circular wait** (T1 → T2 → … → Tn → T1). **All four** must hold at once.

**35.** Deadlock needs **all four** conditions, so removing **any one** makes it impossible. **Hold and wait:** a thread must **acquire all its resources at once** (or hold none while requesting), so it never holds one while waiting. **Circular wait:** impose a **global resource ordering** (e.g. always lock A before B); every thread requests in increasing order, so a cycle can never form.

**36.**

| | Deadlock | Starvation | Livelock |
|---|---|---|---|
| State | Blocked in **Waiting** | **Ready** but never dispatched | Between **Ready and Running**, busy |
| Duration | **Permanent** | Indefinite, not permanent | Can persist |
| Cause | All 4 Coffman conditions | Unfair policy (low priority always passed over) | Actions cancel each other out |
| Example / fix | Two threads each hold one lock and want the other's → resource ordering | Low-priority thread under priority scheduling → **aging**, FIFO fairness | Two people sidestepping in a hallway; threads backing off in lockstep → random back-off *(added)* |

**37.**

| | Mutex | Semaphore | Condition variable |
|---|---|---|---|
| What | Binary lock, one holder | Counter with wait/signal, N permits | Sleep until a condition is true |
| Ownership | Yes: holder must unlock | No: anyone can signal | Used with a mutex |
| Printer example | **One printer**: only one thread prints at a time | **3 printers**: at most 3 jobs; a 4th waits | Print thread **sleeps until a job is in the queue** |
| Risk | Deadlock, priority inversion | Misuse, starvation | Lost/spurious wakeups (re-check in a loop) |

**38.** A mutex is **binary**: it is either free or held by one thread, so it can express "1 at a time", not "up to 3". A **counting semaphore** initialized to **3** can: each job does `wait` (count − 1), and the 4th finds 0 and blocks until someone does `signal` (count + 1).

**39.** A **producer** thread creates items and puts them in a shared **buffer**; a **consumer** removes and processes them. The **buffer** is a temporary holding area between production and consumption, so the two sides **don't have to move in lockstep**. Synchronization is needed so the consumer waits when the buffer is empty, the producer waits when it is full, and both don't corrupt it (semaphores or condition variables plus a mutex).

**40.** **IPC** = OS techniques that let **separate processes, with isolated address spaces**, communicate, synchronize and share data. **Pipes:** one-directional byte stream between related (parent-child) processes; simplest. **Shared memory:** processes map the same memory region; fastest, but needs separate synchronization. **Sockets:** bidirectional, local or across a network; the basis of client-server; most general but slower than shared memory.

**41.** It is fastest because data is **not copied**: after setup, processes read and write the same physical memory directly, without a kernel call per message. The danger: concurrent access to the shared region creates **race conditions**, so it needs an explicit synchronization mechanism such as a **semaphore**. Message passing is safer but copies data.

**42.** **Concurrency** = tasks in progress in overlapping time periods (structural; possible on one core by interleaving), e.g. multitasking on a single-core CPU with time-slicing. **Parallelism** = tasks executing at **the same instant** on multiple cores (physical), e.g. data processing split across a multicore CPU. Every parallel execution is also concurrent, but a single-core interleaving is concurrent without being parallel, so **parallelism is a subset** with the stronger requirement of simultaneity.

### Chapter VI: Virtualization

**43.** **Virtualization** creates a **virtual version** of something (hardware platform, OS, storage, network) so that **multiple environments run independently on the same physical system**. Benefits: **resource efficiency** (many VMs per host → lower hardware cost), **isolation** (security and fault tolerance), **portability** (migrate VMs between hosts with minimal downtime), **testing and development** (safe experimentation).

**44.** **Hardware (full):** abstracts hardware to run several OSes (Windows + Linux on one server; VMware, KVM). **OS-level:** several isolated user-space instances on **one kernel** (containers). **Application:** apps run isolated (virtual apps on enterprise desktops). **Storage:** pools physical storage into logical units (SAN, NAS). **Network:** splits a physical network into logical segments (VLANs, SDN).

**45.** **VM:** a software representation of a physical computer with its own virtual CPU, memory, storage and network. **Hypervisor (VMM):** the software layer that manages VMs and allocates physical resources to them. **Guest OS:** the OS inside a VM. **Host machine:** the physical computer providing the resources.

**46.** **Type 1 (bare-metal)** runs **directly on the hardware**, with guest OSes above it: less overhead, used in data centers *(examples added: VMware ESXi, Hyper-V, Xen)*. **Type 2 (hosted)** runs **as an application on top of a host OS**: easier for desktops, more overhead. **VMware Workstation is Type 2**: it ran on our Windows/macOS.

**47.**

| | Guest modified? | Privileged instructions | Speed | Analogy |
|---|---|---|---|---|
| Full (binary translation) | **No**, the guest doesn't know | **Hypervisor rewrites/intercepts** them | Slower | Unaware guest; staff silently intercept anything forbidden |
| Paravirtualization | **Yes**, the guest knows | Guest asks via **hypercalls** | Fast | Guest knows it is a guest and asks permission |
| Hardware-assisted | No | **CPU traps them automatically** (host mode / guest mode) | Fast | Unaware guest, but the house has **sensors and automatic locks** |

**48.** When there are **more vCPUs than physical cores**, the hypervisor **time-slices** them: each vCPU gets a short turn on a physical core, then the next runs, so all VMs progress without a dedicated core each. Kitchen analogy: several guests share a few **stoves**; the **kitchen manager (hypervisor scheduler)** decides who cooks next and for how long; turns are so quick that each guest feels they have their own stove.

**49.** Level 1 (**guest OS**): guest virtual → **guest physical** (ordinary paging). Level 2 (**hypervisor**): guest physical → **host physical**. The CPU needs guest virtual → host physical, but the guest's table only reaches guest physical. A **shadow page table** is a software table kept by the hypervisor that maps **guest virtual directly to host physical in one step**. **EPT (Intel) / NPT (AMD)** do the second-level translation **in hardware**, so shadow tables are not needed.

**50.** **I/O virtualization** lets multiple VMs or containers **share physical I/O devices** (network cards, storage controllers, GPUs) while keeping performance, isolation and security. Needed for **resource sharing** (many VMs, few devices), **performance** (avoid bottlenecks), **isolation** (one VM can't interfere with another's I/O), **flexibility** (assign/reassign devices dynamically).

**51.**

| | VMs | Containers |
|---|---|---|
| Isolation | Strong (full OS) | Lightweight (process-level) |
| Performance | Higher overhead | Near-native |
| Boot time | Seconds to minutes | Milliseconds |
| Resources | More CPU, memory, disk | Lightweight |
| Use case | Several OSes, legacy apps | Microservices, cloud-native |

Containers boot faster because they **share the host's kernel**: starting one means starting an isolated process, not booting a whole guest OS on virtual hardware.

**52.** **Docker** is an open-source **containerization platform**: it packages code, libraries and dependencies into portable containers, giving consistency across development, testing and production (fast deployment, simpler CI/CD, microservices). **Kubernetes** **orchestrates** containers across clusters: deployment, scaling, management. **Pod** = smallest deployable unit (one or more containers). **Node** = a machine (VM or physical) that runs pods. **Service** = exposes pods to traffic. **Controller** = keeps the desired state (ReplicaSets, Deployments). Result: high availability, auto-scaling, rolling updates and rollback.

**53.**

| | User manages | Provider manages | Example | Ideal for |
|---|---|---|---|---|
| **IaaS** | OS, applications, data | Hardware + virtualization | Amazon EC2 | Sysadmins, DevOps (full control) |
| **PaaS** | Application logic | OS, middleware, runtime | Google App Engine | Developers |
| **Serverless/FaaS** | Only functions | Everything; scales automatically; pay per execution | AWS Lambda | Event-driven apps |

Going from IaaS to FaaS, the user manages less and the provider more.

**54.** **Live migration** moves a **running VM** from one physical host to another with **minimal or zero downtime** (e.g. **VMware vMotion** transfers memory, CPU state and network connections while the VM runs). **Load balancing triggers migration:** when a host is overloaded, the orchestrator moves VMs to less busy hosts. Use cases: hardware maintenance without interruption, load redistribution, energy-efficient data centers. Challenges: maintaining network connectivity, synchronizing memory state, avoiding performance degradation.

**55.** It adjusts the CPU, memory and I/O given to VMs according to real-time demand. **Auto-scaling** adds or removes instances with traffic. **Overcommitment** allocates **more virtual resources than physically exist**, assuming not all VMs use theirs at once. **Elastic load balancing** spreads incoming traffic across instances. Results: higher utilization, better responsiveness, lower cost.

**56.** **VM escape:** malicious code inside a VM breaks out of its isolation to the host or other VMs via a hypervisor flaw → full compromise. **Side-channel attacks:** infer secrets from co-resident VMs through shared hardware (CPU caches, timing), e.g. **Spectre and Meltdown**. **Hypervisor vulnerabilities:** one flaw affects **all** VMs → privilege escalation, data theft, DoS. Mitigations: **hardware-enforced isolation** (protects VM memory, shields against side channels and escalation), **microkernel hypervisors** (minimal privileged code → smaller attack surface against escape and hypervisor bugs), **encrypted VMs** (data stays confidential even if the host is compromised).

**57.** With no OS, the VM **powers on and its firmware tries to boot** (EFI tries the disk, CD-ROM and network/PXE), and **fails**: there is virtual hardware but no OS to load. You can simply power it off. A **snapshot** records the VM's state and settings at a point in time. After changing the RAM and **reverting**, the original settings come back.

### Chapter VII: Security basics

**58.** **Security** = protecting digital assets (data, software, hardware, networks) from **unauthorized access, damage, disruption or theft**. **Confidentiality ("who")**: only authorized people access data. OS: file permissions, user/kernel separation, process isolation, encryption. **Integrity ("what")**: data stays accurate, changed only by authorized sources. OS: write protection, journaling, checksums. **Availability ("when")**: systems usable when needed. OS: scheduler priorities, resource limits, memory management.

**59.** Three pillars, each **high or low**: 2 × 2 × 2 = **8** combinations. All low = **total compromise** (data read, altered, disrupted, unrecoverable). All high = **balanced resilience**, at high cost and complexity. In between, one pillar is traded for another, e.g. data kept secret but corrupted and unreachable.

**60.** **Malware** (C, I and A: theft, corruption, resource exhaustion); **phishing** (the initial access vector to bypass authentication, mainly C); **DoS/DDoS** (A); **Man-in-the-Middle** (C and I); **insider threats** (all, from inside the trust boundary); **privilege escalation** (all three). Privilege escalation is the worst because root/admin access bypasses every OS control: **complete system compromise**.

**61.** **Authentication ("who")** verifies the identity of a user or system, e.g. password + authenticator app at login. **Authorization ("what")** decides what an authenticated user may do, e.g. an ACL lets a user read a file but not delete it. Authentication comes first; authorization follows.

**62.** Store passwords **hashed** (a one-way function, so the password itself is not stored) and **salted** (a random value added per user before hashing, so identical passwords have different hashes and precomputed tables don't work). This protects against **offline cracking**. Against online **brute-force and dictionary attacks**: **account lockouts, rate limiting, complexity rules**.

**63.** **MFA** needs **two or more independent factors** from different categories: something you **know** (password), **have** (token, smart card), **are** (biometrics). Password + PIN are **both "know"**, one factor twice; stealing knowledge once gets both *(added reasoning)*.

**64.** **Single Sign-On** centralizes authentication: **one set of credentials gives access to many systems** (e.g. "Log in with Google"). **OAuth 2.0** is an **authorization** framework (granting access). **OpenID Connect** is built **on top of OAuth 2.0** and adds **authentication** (verifying identity).

**65.**

| Model | Decides | Example |
|---|---|---|
| DAC | The **owner** | You create a file and choose who may read/write/execute it |
| MAC | **System-wide policy** (kernel) | Even the owner cannot share a file if the policy forbids it |
| RBAC | **Roles** | Permissions given to "HR Manager"; users assigned to roles |
| ABAC | **Attributes** combined | Department + time of day + IP address |

The **reference monitor** is the kernel component that checks **every** access request against the policy, every time a process tries to use a resource.

**66.** **Firewall** (allows/blocks traffic by rules), **antivirus/antimalware** (detects and removes malware), **encryption** (protects data in transit and at rest), **IDS/IPS** (monitor for suspicious activity), **SIEM** (aggregates and analyzes logs to detect threats). An **IDS detects and alerts**; an **IPS can also block** the detected traffic.

**67.** **Shared responsibility:** the cloud provider secures the **infrastructure**; users secure their **data and applications**. **VM isolation:** prevents cross-VM attacks through **hypervisor hardening**. **Container security:** **image scanning** (known vulnerabilities in images), **runtime protection**, etc.

**68.** **Regular updates/patching**; **strong, unique passwords** (password managers); **least privilege** (only the access needed for the task); **security awareness training** (phishing, social engineering, safe browsing); **backups with tested recovery**.

**69.** Neither pillar should simply be sacrificed; the design should **balance** them. Availability: emergency **"break-glass" access** and an **encrypted local/offline copy** so records are reachable when the network is down. Confidentiality: **encryption at rest, strong authentication (MFA), RBAC** (only clinicians), and **audit logs** of every emergency access, reviewed afterwards. In a true life-or-death case availability may take priority for a moment, but **accountability** keeps confidentiality enforced after the fact. (Open question: a well-argued trade-off is what matters.)

**70.** **More important.** Technical controls reduce the impact of predictable mistakes (weak or reused passwords, stolen credentials), but attackers move to the human layer: phishing remains the **initial access vector**, along with MFA-fatigue prompts, social engineering and deepfake calls. Controls should protect users from themselves **by default**; training prepares them for what controls cannot catch (recognize, verify, report). The line: never rely on users for what can be enforced technically, but never assume technology removes the need for judgment. **Defense in depth** needs both.

### Review: Chapters I–III

**71.** An OS is software that **manages hardware and software resources** and provides common services to programs; it is the **intermediary between user and hardware**. Roles: **process, memory, file system, device management, user interface**. Components: **kernel** (talks to hardware), **shell** (talks to the user), **file system** (organizes storage).

**72.** **Monolithic:** all OS services (drivers, file systems) run in **kernel space**: fast, but one fault can crash everything (Linux). **Microkernel:** a minimal kernel; most services run in **user space** as separate processes: more robust and modular, but more communication overhead (QNX).

**73.** A **process** is a **program in execution** with its own address space and resources. A **thread** is the smallest unit of execution inside a process. It is "lightweight" because it **shares the process's memory and open files** with other threads, so creating and switching threads is cheaper. Each thread still has its own stack, registers and program counter.

**74.** A **zombie** has **terminated**, but its entry stays in the process table because the **parent has not read its exit status** (`wait()`). An **orphan** is still **running**, but its **parent has died**; the OS gives it a new parent. Too many zombies can fill the process table.

**75.** **Internal fragmentation:** wasted space **inside** an allocated block (fixed partitions; the last page of a process). **External fragmentation:** enough total free memory, but split into **gaps between** blocks, none big enough (dynamic partitioning, segmentation). **Paging solves external fragmentation**, because any page fits any frame, but it leaves a little internal fragmentation in the last page.

**76.** Page = 2100 ÷ 1024 = **2**; offset = 2100 − 2048 = **52**; page 2 → frame **7**; physical = 7 × 1024 + 52 = **7220**.

**77.** **FIFO:** 1F, 2F, 3F, 1 hit, 4F (evict 1, the oldest), 1F (evict 2), 2F (evict 3) → **6 faults**. **LRU:** 1F, 2F, 3F, 1 hit, 4F (evict 2, least recently used), 1 hit, 2F (evict 3) → **5 faults**. (Optimal would give 4.)
