# FINAL STUDY GUIDE

**Operating Systems and System Programming** · Chapters I–VII + labs (Weeks 1–12)

`File systems (IV) → Concurrency (V) → Virtualization (VI) → Security basics (VII) → Recap of I–III`

> **Scope note**
>
> The professor gave no final guide, so this one is built from every PDF in the course folder: the Chapter IV–VII slides, the week 9 file-systems lab (and the "File System Explained" summary), the week 11 VMware lab, the midterm with answers, and the Chapter I–III material. The midterm (week 8) covered Chapters I–III, so the final most likely focuses on **Chapters IV–VII**. A condensed recap of I–III is at the end in case the exam is cumulative. The PDF in `week13/assignment` is an **IoT** lecture (Edge AI), not OS, so it is left out.

> **Important: exam style**
>
> The midterm was 20 multiple-choice questions of the "definition / which statement is correct" kind. The slides' own review questions (end of Chapter VII) are open discussion questions. Expect **definitions, comparison tables, and "explain why"** questions. Most slides in this course **are** tables: learn each table row by row.

## The Course as One System

| Week | Chapter | Main question | Core concepts |
|---|---|---|---|
| 2 | I. Introduction | What is an OS and system programming? | Roles, kernel/shell/file system, OS types, system calls |
| 3–4 | II. Processes & threads | What runs, and how? | Process, states, PCB, threads, Practice 1 |
| 5 | III. Memory | Where does a process live? | Paging, segmentation, virtual memory, page replacement |
| 7, 9 | IV. File systems | How is data stored persistently? | Attributes, access methods, directory structures, allocation, journaling, RAID |
| 10 | V. Concurrency | How do tasks share the CPU and data safely? | Time-slicing, context switch, race, critical section, deadlock, mutex/semaphore, IPC |
| 11 | VI. Virtualization | How do many OSes share one machine? | Hypervisors, CPU/memory/I/O virtualization, VMs vs containers, cloud models |
| 12 | VII. Security basics | How does the OS protect the system? | CIA triad, threats, authentication, access-control models, tools, cloud security |

> **Key idea**
>
> The OS core has three parts: the **kernel** (talks directly to hardware), the **shell** (talks directly to the user) and the **file system** (organizes and manages data storage). Chapters IV–VII build on these three.

## Chapter IV: Files

### Why a file system?

A **file system** is the method and data structures an OS uses to control **how data is stored and retrieved**. Without it, a disk would be **one large block** with no way to tell where one piece of data ends and the next begins.

A **file** is a **named collection of related information recorded on secondary storage**: programs, documents, images, videos or system data.

### File attributes (metadata)

| Attribute | Meaning |
|---|---|
| Name | Human-readable identifier |
| Type | Kind of data (.txt, .jpg, .exe) |
| Location | Pointer to the storage location on the device |
| Size | Current file size |
| Protection | Access-control information (who can read/write/execute) |
| Time/Date | Creation, modification and access timestamps |

Metadata is kept apart from the data itself: **inodes** (Unix/Linux), the **Master File Table (MFT)** (NTFS), File Control Blocks.

### File operations

| Operation | What the OS does |
|---|---|
| Creation | Allocates space and metadata |
| Writing | Adds data to the file |
| Reading | Retrieves data from the file |
| Deleting | Removes the file and frees its space |
| Opening / Closing | Prepares the file for access / releases resources |
| Seeking | Moves the file pointer to a specific location in the file |

### File access methods

| Method | How | Typical use |
|---|---|---|
| **Sequential** | Data accessed in linear order | Text files |
| **Direct** | Any block accessed directly | Databases |
| **Indexed** | An index locates the blocks | Large files with frequent random access |

## Chapter IV: Directories

A **directory** is a **special type of file** the file system uses to organize and manage other files and directories.

- **Purpose:** organize files into a hierarchy; enable grouping, searching and access control.
- **Operations:** create, delete (usually only if empty), list files, rename, traverse.

### A. Logical structure (the user's view)

| Structure | Description | Advantages | Disadvantages |
|---|---|---|---|
| **Single-level** | All files in **one** directory (simplest) | Simple | **Name collisions**; slow search in a large directory; cannot group files |
| **Two-level** | A **Master File Directory (MFD)** points to one **User File Directory (UFD)** per user | Same file name allowed for different users; users can't access others' files; easy search | **No sharing** between users; **no subdirectories**; poor scalability |
| **Tree-structured** | Hierarchy with subdirectories; most common in PCs | Subdirectories, easier search, **most scalable** of the first three | Prevents sharing between users; deep trees make search complicated; users can't modify the root |
| **Acyclic graph** | Files/subdirectories **shared via links**; **no cycles** | Sharing; changes visible to all sharers; flexible | Hard to implement; careful editing/deletion; must **delete all references** to remove a file |
| **General graph** | **Cycles allowed** (paths can loop back) | Most flexible | Most expensive; needs **garbage collection** |

> **Do not confuse**
>
> **Acyclic graph** = sharing **without** loops, so a reference count is enough to know when a file can be deleted. **General graph** = loops allowed, so reference counting fails and **garbage collection** is required.

### B. Implementation structure (how it is stored)

| Structure | How | Search | Ordered? | Scales? |
|---|---|---|---|---|
| **Linear list** | Entries stored one after another; scan from the start | **O(n)** (best O(1), average N/2 checks) | Insertion order | No |
| **Hash table** | Array of slots + **hash function** turns a name into an index | **O(1) average** | No | Yes |
| **Balanced tree (B-tree, B+ tree)** | Sorted hierarchical tree | **O(log n)** | Yes (sorted) | Yes |

- **Linear list:** creating a file needs a search first (to avoid a duplicate name); deleting needs a search, then freeing the space and removing the entry.
- **Hash example from the slides:** letter positions summed, then `mod 10`. "Alice" = 1+12+9+3+5 = 30 → slot 0; "Bob" = 19 → slot 9; "Dave" = 32 → slot 2.
- **Collision:** two keys hash to the same slot ("Alice" and "Alicia" → slot 0). Fixes: **chaining** (each slot holds a small list) or **open addressing** (probe for the next free slot).
- **Load factor** = items ÷ slots. Low → few collisions → close to O(1). High → many collisions → approaches O(n). Too high → **resize and rehash**.
- **Big-O** describes how running time **grows** with input size, not exact seconds: "if I double the input, how much slower does it get?"

### Pathname resolution

`/home/user/file.txt`: start at root `/` → traverse `home` → `user` → find `file.txt` in the directory entries. With 1,000,000 entries: **linear list up to 1,000,000 checks** (O(n)) vs **balanced tree about 20 checks** (O(log n), since log₂ 1,000,000 ≈ 20).

## Chapter IV: File Systems

A file system manages how data is **stored, organized and retrieved** on storage devices (HDD, SSD, USB). It is an **abstraction layer**: applications use files without knowing the hardware details.

### Five objectives

| Objective | Meaning |
|---|---|
| Storage management | Allocate/free disk space efficiently; prevent fragmentation |
| Data organization | Hierarchy of directories and subdirectories |
| Access control | Permissions: only authorized users read, write, execute |
| Data integrity | Consistency, e.g. **journaling** prevents corruption |
| Performance optimization | Caching, indexing, efficient block allocation |

### Layered structure

`User application → Logical file system → Virtual File System (VFS) → Physical file system → Partitions`

| Layer | Job | Example |
|---|---|---|
| User application | Requests file operations (read, write, delete) | Word, VS Code |
| Logical file system | Metadata, names, directories, permissions | ext4, NTFS, APFS |
| **VFS** | Bridge: **many file systems under one interface** | Linux, macOS, Android kernels |
| Physical file system | Stores the actual data blocks on disk | — |
| Partitions | Divisions of the storage device | Partition 1, 2, 3 |

> **Important**
>
> Always present: **user application, logical FS, physical FS**. OS-dependent: **VFS** (part of the kernel, not of every file system; often missing in simple embedded systems) and **partitions** (optional; a file system can use a whole disk; multi-boot systems use partitions).

### File system types

| Category | Examples |
|---|---|
| Disk-based | **FAT** (simple, older Windows, file allocation table); **NTFS** (journaling, encryption, large files, **MFT**); **ext4** (Linux default, journaling, extents); **HFS** and **APFS** (Apple) |
| Network / distributed | **NFS** (remote file access over a network); **HDFS** (big data across clusters) |
| Special-purpose | **procfs** (`/proc`, virtual FS with process/system info); **tmpfs** (files in **RAM**, fast, volatile) |

### Allocation methods

| Method | How | Advantage | Disadvantage |
|---|---|---|---|
| **Contiguous** | File in **consecutive** blocks | Fast sequential and random access | **External fragmentation**; hard to grow files |
| **Linked** | Each block **points to the next** | No external fragmentation; files grow dynamically | **Poor random access** (walk the chain) |
| **Indexed** | An **index block** holds pointers to all data blocks | Efficient random access; large files | Overhead of the index |

### Free-space management

| Method | How | Note |
|---|---|---|
| **Bit vector (bitmap)** | One bit per block: **0 = free, 1 = allocated** | Efficient for small/medium storage |
| Linked list | Free blocks linked together | Simple, slow for large storage (traversal) |
| Grouping and counting | Stores **ranges** of free blocks | Less metadata |

### Protection, reliability, performance

- **Access control:** read / write / execute permissions for **owner, group, others**. Security mechanisms: **encryption, ACLs, RBAC**.
- **Journaling (write-ahead logging):** record changes in a **log before** applying them, so a crash does not corrupt the FS (NTFS, ext3/ext4).
- **Caching and buffering:** the **buffer cache** keeps frequently used blocks in RAM; **read-ahead** prefetches data for sequential reads.

| RAID level | Technique | Gives |
|---|---|---|
| **RAID 0** | **Striping** across disks | Speed, **no redundancy** |
| **RAID 1** | **Mirroring** | Fault tolerance (a full copy) |
| **RAID 5** | **Distributed parity** | Error recovery with less overhead than mirroring |

### File system vs directory structure

| Aspect | File system | Directory structure |
|---|---|---|
| Definition | Entire framework for storing and managing files | Hierarchical layout of folders and files |
| Scope | Metadata, block allocation, inodes, journaling, access control | How files are organized and found by name |
| Components | Inode table, superblock, data blocks, FAT | Root `/`, subdirectories like `/home/christian/docs` |
| User interaction | Mostly behind the scenes | Directly visible and navigable |

> **Key idea**
>
> The directory structure is the **user-friendly interface**; the file system is the **engine** under it. The directory structure is **part of** the file system.

## Week 9 Lab: Exploring Files with Python

The lab code used `pathlib` to search the Documents folder. Know what each part asks the OS for:

| Code | Meaning |
|---|---|
| `Path.home() / "Documents"` | Build a path in an OS-independent way |
| `.resolve()`, `.parent`, `.suffix` | Absolute path, parent folder, file extension |
| `search_root.rglob("*")` | **Recursive** walk of the directory tree (traversal) |
| `skip_dirs` (venv, node_modules, .git...) | Skip folders that would flood the results |
| `name.startswith("~$")` or `"."` | Skip Office **lock files** and **hidden** files |
| `Counter(p.suffix ...)` `.most_common(10)` | Count file types, show the top 10 |
| `p.stat()` → `st_size`, `st_mtime` | Read file **metadata** (attributes): size, last-modified time |
| `is_file()`, `is_absolute()` | Type check and path check |

This lab is Chapter IV in practice: **attributes** (stat), **directory traversal** (rglob), **types** (suffix).

## Chapter V: Concurrency Basics

**Concurrency** = the ability of a system to **make progress on multiple tasks in overlapping time periods** by **interleaving** them. On one core this is done by **time-slicing and context switching**; on several cores the tasks may also run truly in parallel.

> **Key idea**
>
> Concurrency is about **dealing with** many tasks at once; parallelism is about **executing** many tasks at once.

| Term | Meaning |
|---|---|
| **Core** | An independent processing unit in a CPU with its own pipeline and instruction stream |
| **Single-core CPU** | One instruction stream at any instant; concurrency possible, **true parallelism impossible** |
| **Multicore CPU** | Several cores on one chip; genuine parallel execution |
| **Time-slicing** | A **policy**: each task gets a **time quantum** (ms), then is **preempted** by the timer interrupt |
| **Context switching** | A **mechanism**: save the outgoing task's state, restore the incoming task's state |

> **Trade-off: quantum size**
>
> Too **small** → too many switches → high overhead. Too **large** → poor responsiveness.

- Context switches have **real cost** (saving/restoring state, cache effects). They happen on **preemption, blocking (I/O)** and **voluntary yields**.
- The **scheduler** decides (policy); the **dispatcher** performs the context switch (mechanism).

### Context switching and states

| Transition | Context switch? |
|---|---|
| New → Ready (admit) | **No**: nothing has run yet |
| Ready → Running (dispatch) | **Yes**: restore the incoming state |
| Running → Ready (preempted) | **Yes**: save the outgoing state |
| Running → Waiting (blocks on I/O, lock) | **Yes**: save and switch away |
| Waiting → Ready (event done) | **No**: bookkeeping only; the switch comes later at Ready → Running |
| Running → Terminated (exit) | Final save; never restored. A process **PCB lingers as a zombie** until reaped |

Processes use a **PCB**, threads a **TCB**. A thread's termination does not end the process if other threads live.

### Why concurrency matters

**Resource sharing** (CPU, memory, I/O shared by interleaving) · **Responsiveness** (UI keeps working during background tasks) · **Utilization / latency hiding** (compute while another task waits for I/O) · **Modularity, with caveats** (it adds synchronization complexity: races, deadlocks).

## Chapter V: Threads and Multithreading

**Threads** are **lightweight units of execution within a process** that share its memory and resources: faster context switches, efficient sharing, ideal for parallel tasks (web servers, GUIs).

| Feature | User-level threads | Kernel-level threads |
|---|---|---|
| Management | User-space library | OS kernel |
| Scheduling | OS unaware | OS schedules them directly |
| Blocking | **One blocks → whole process blocks** | One blocking does not affect others |
| Performance | Faster switching | Slower (kernel involvement) |

**Multithreading** = a **process** with several threads (software) or a **CPU core** running several threads (hardware, **SMT**, Simultaneous Multithreading).

| Model | Mapping | Pros | Cons |
|---|---|---|---|
| **Many-to-One** | Many user → 1 kernel | Very cheap create/switch; portable | One blocking call blocks all; **no true parallelism** |
| **One-to-One** | 1 user → 1 kernel | **True parallelism**; one block doesn't stall others | Higher overhead; costlier switches |
| **Many-to-Many** | M user → N kernel | Cheap switching **and** real parallelism | Complex two-level scheduling |

## Chapter V: Concurrency Challenges

| Challenge | Definition | Thread state | Duration | Root cause |
|---|---|---|---|---|
| **Race condition** | Shared mutable data accessed concurrently without synchronization; result depends on **timing** | Not blocked | Momentary, corrupts a result | Missing synchronization |
| **Critical section** | Code region that touches a shared resource; **at most one** thread at a time | N/A (it is code) | N/A | — |
| **Deadlock** | Two or more threads **permanently blocked**, each waiting for a resource held by another | **Waiting** forever | Permanent | All 4 Coffman conditions |
| **Starvation** | A runnable thread is **repeatedly passed over** | **Ready**, never Running | Indefinite (not permanent) | Unfair policy |
| **Livelock** | Threads keep running and changing state but **make no progress** (actions cancel out) | Between Ready and Running | Can persist | Actions cancel out |

- **Race example:** two threads do `counter++`. It is really **read → modify → write**; both read the same value, both write back, **one increment is lost** (the "lost update"). This can happen even on a single core.
- **Livelock example:** two people sidestepping in a hallway; threads backing off and retrying in lockstep.
- **Starvation fix:** **aging** (priority rises the longer a thread waits) or fairness (FIFO).

### Requirements for a correct critical-section solution

| Requirement | Meaning |
|---|---|
| **Mutual exclusion** | At most one thread in the critical section at a time |
| **Progress** | If none is inside and some want in, the choice cannot be postponed indefinitely |
| **Bounded waiting** | A limit on how many times others can enter before a waiting thread gets in (**no starvation**) |

### The four Coffman conditions (all needed for deadlock)

| Condition | Meaning | How to break it |
|---|---|---|
| **Mutual exclusion** | At least one resource is non-shareable | Make resources shareable where possible |
| **Hold and wait** | Holding ≥1 resource while waiting for others | **Acquire everything at once** |
| **No preemption** | Resources released only voluntarily | Allow forcible reclaiming |
| **Circular wait** | T1 → T2 → … → Tn → T1 | **Resource ordering** (always lock in the same order) |

> **High-yield**
>
> Breaking **any one** condition makes deadlock impossible. That is the basis of **deadlock prevention**.

## Chapter V: Synchronization and IPC

**Synchronization mechanisms** enforce controlled access to shared resources: **mutual exclusion, ordering (happens-before) and atomicity**. They trade performance and complexity (and the risk of deadlock/livelock/starvation) for **correctness**.

| Mechanism | What it is | Key features | Risk | Example |
|---|---|---|---|---|
| **Mutex (lock)** | Binary lock, one holder at a time | **Ownership** (holder must unlock); blocking; atomic test-and-set | Deadlock, priority inversion | **One printer**: only one thread prints at a time |
| **Semaphore** | **Counter** + wait/signal | **N permits**; **no ownership** (anyone can signal); signaling and ordering | Misuse, starvation | **Pool of 3 printers**: a 4th job waits |
| **Condition variable** | Sleep until a condition is true, then wake | Avoids busy-waiting; **re-check the condition in a loop** | Lost or spurious wakeups | Print thread sleeps until a job is queued |

- **Producer** adds items to a shared **buffer**; **consumer** removes them. The buffer lets them work at different speeds.
- A **mutex** satisfies the **mutual exclusion** requirement and prevents races in the critical section. A **semaphore** is both a synchronization tool (threads) and an **IPC** tool (processes).

### Inter-Process Communication (IPC)

**IPC** = OS techniques that let **processes with isolated address spaces** communicate, synchronize and share data. It enables modular design, data sharing and inter-process synchronization; it is essential for client-server, parallel and distributed systems.

Two families: **data transfer** (pipes, message queues, shared memory, sockets) and **synchronization** (semaphores, signals).

| IPC mechanism | Key characteristic | Note |
|---|---|---|
| **Pipes** | **One-directional** byte stream between **related** processes (parent-child) | Simplest; needs a common ancestor |
| **Shared memory** | Processes map **the same memory region** | **Fastest** (no copying), but needs separate synchronization (a semaphore) |
| **Sockets** | **Bidirectional**, over a network or locally | Works across machines; basis of client-server; slower than shared memory |

> **Trade-off**
>
> Shared memory is **fastest but needs explicit synchronization**; message passing is **safer but copies data**.

### Concurrency vs parallelism

| | Concurrency | Parallelism |
|---|---|---|
| Meaning | Tasks make progress in **overlapping** time by interleaving | Tasks execute **at the same instant** on several cores |
| Property | Logical / structural | Physical / hardware (multiple cores or SMT) |
| Example | Multitasking on a single-core CPU | Data processing on a multicore CPU |

**Parallelism ⊆ Concurrency**: every parallel execution is concurrent, but not every concurrent execution is parallel.

## Chapter VI: Virtualization

**Virtualization** = creating a **virtual version** of something (hardware platform, OS, storage, network) so that **multiple environments run independently on the same physical system**.

| Benefit | Meaning |
|---|---|
| Resource efficiency | Many VMs share one host → lower hardware cost |
| Isolation | Each VM independent → security and fault tolerance |
| Portability | VMs migrate between hosts with minimal downtime |
| Testing and development | Safe experiments with different OSes and configurations |

### Types of virtualization

| Type | Description | Example |
|---|---|---|
| Hardware (full) | Abstracts hardware to run multiple OS instances | Windows + Linux on one server; VMware, KVM |
| Operating-system level | Multiple isolated **user-space instances on one kernel** | Containers (the slide prints "VMWare"; Docker is the usual example) |
| Application | Runs applications in isolated environments | Virtual apps on enterprise desktops |
| Storage | Pools physical storage into logical units | **SAN, NAS** |
| Network | Splits a physical network into logical segments | **VLANs, SDN** |

### Hardware virtualization: vocabulary

| Term | Meaning |
|---|---|
| **Virtual machine (VM)** | Software representation of a physical computer (own vCPU, memory, disk, NIC) |
| **Hypervisor (VMM)** | Software layer that manages VMs and allocates physical resources |
| **Guest OS** | The OS running inside a VM |
| **Host machine** | The physical computer providing the resources |

| Hypervisor | Runs on | Examples (added) |
|---|---|---|
| **Type 1 (bare-metal)** | **Directly on the hardware** | VMware ESXi, Hyper-V, Xen |
| **Type 2 (hosted)** | **On a host OS, as an application** | VMware Workstation (our lab), VirtualBox |

### CPU virtualization techniques

| Technique | Guest modified? | Privileged instructions handled by | Speed | Analogy |
|---|---|---|---|---|
| **Full virtualization (binary translation)** | **No** (guest doesn't know) | Hypervisor rewrites them | Slower | Staff silently intercept the unaware guest |
| **Paravirtualization** | **Yes** | Guest calls the hypervisor with **hypercalls** | Fast | Guest knows and **asks permission** |
| **Hardware-assisted** | No | **CPU traps them automatically** (host mode / guest mode) | Fast | The **house has sensors and automatic locks** |
| **CPU scheduling** | — | Not about trapping: **time-slices vCPUs onto physical cores** | Depends on load | Guests take turns on a few **stoves** |

### Memory and I/O virtualization

Memory virtualization uses **two mapping levels**:

`Guest virtual address → (guest OS page table) → Guest physical address → (hypervisor) → Host physical address`

- Hypervisor level uses **shadow page tables** (software) or **EPT (Intel) / NPT (AMD)** (hardware-assisted).
- A **shadow page table** is kept by the hypervisor and maps **guest virtual → host physical in one step**, because the guest's own table only reaches guest physical.

**I/O virtualization (IOV)** lets VMs/containers share physical devices (NICs, storage controllers, GPUs). Needed for **resource sharing, performance, isolation, flexibility** (assigning devices dynamically).

## Chapter VI: VMs, Containers and the Cloud

| Feature | Virtual machines | Containers |
|---|---|---|
| Isolation | **Strong** (full OS) | Lightweight (**process-level**) |
| Performance | Higher overhead (hypervisor + guest OS) | **Near-native** |
| Boot time | Seconds to minutes | **Milliseconds** |
| Resources | More CPU, memory, disk | Efficient, lightweight |
| Use case | Multiple OSes, legacy apps | Microservices, cloud-native apps |
| Portability | Less portable | Highly portable |
| Managed by | Hypervisors (VMware) | Container engines (Docker) |

> **Key idea**
>
> A VM virtualizes the **hardware** and carries its own OS. A container shares the **host kernel** and packages only the app and its dependencies.

- **Docker**: open-source platform that packages code, libraries and dependencies into portable containers; consistent across dev/test/prod; rapid deployment, simpler CI/CD, ideal for microservices.
- **Kubernetes (K8s)**: **orchestrates** containers across clusters. **Pods** (smallest deployable unit, one or more containers), **Nodes** (machines that run pods), **Services** (expose pods), **Controllers** (keep the desired state: ReplicaSets, Deployments). Gives high availability, auto-scaling, rolling updates and rollback.

### Virtualization in the cloud

Virtualization is the **engine**; the cloud is that engine in a huge automated **factory** that turns it into **self-service, pay-as-you-go** services over the internet.

| Model | User manages | Provider manages | Example |
|---|---|---|---|
| **IaaS** | OS, applications, data | Hardware and virtualization | **Amazon EC2** |
| **PaaS** | Application logic (and data) | OS, middleware, runtime | **Google App Engine** |
| **Serverless / FaaS** | Only the functions | Everything; pay per execution | **AWS Lambda** |

- **Live VM migration** moves a **running** VM to another host with minimal or zero downtime (**VMware vMotion** transfers memory, CPU state and network connections). Used for maintenance, load redistribution and energy efficiency. Challenges: keeping network connectivity, synchronizing memory state, avoiding slowdowns.
- **Load balancing** triggers migration: an overloaded host → the orchestrator moves VMs to less busy hosts.
- **Dynamic resource allocation:** **auto-scaling** (add/remove instances), **overcommitment** (allocate more virtual resources than physically exist, assuming not all are used at once), **elastic load balancing**.

### Security risks and mitigations

| Risk | Meaning |
|---|---|
| **VM escape** | Code inside a VM **breaks out** to the host or other VMs via a hypervisor flaw → full compromise |
| **Side-channel attacks** | Leaks from **shared hardware** (CPU caches, timing) let attackers infer data from co-resident VMs; **Spectre and Meltdown** (speculative execution) |
| **Hypervisor vulnerabilities** | A flaw in the hypervisor affects **all** VMs → privilege escalation, data theft, DoS |

| Mitigation | How it helps |
|---|---|
| **Hardware-enforced isolation** | CPU features protect VM memory; shield against side-channel and privilege escalation |
| **Microkernel hypervisors** | Only essential services run privileged → **smaller attack surface**, strong compartmentalization |
| **Encrypted VMs** | Data encrypted at rest and in transit → confidential even if the host is compromised; attestation, key management |

## Week 11 Lab: VMware Workstation

| Task | What it shows |
|---|---|
| Create **My-PC** (defaults), **Game-PC** (2 CPUs, 4 GB), **Server-PC** (2 CPUs, 8 GB, 100 GB disk) | A VM's "hardware" is just **settings** the hypervisor allocates |
| Start a VM with **no OS** | It powers on, the firmware (EFI) tries the disk, CD-ROM and network (PXE) and **fails to boot**: hardware without an OS |
| Take a **snapshot**, change RAM, **revert** | A snapshot saves the VM's state/configuration; reverting restores it |
| Install Windows/Linux + a browser; host and VM side by side | The guest OS behaves like a separate physical computer |

VMware Workstation is a **Type 2 (hosted)** hypervisor: it runs on top of Windows/macOS. (Note: the slide said the default is 2 GB RAM / 1 CPU; newer versions give a Windows 11 VM 4 GB / 2 CPUs.)

## Chapter VII: Security Basics

**Security** = protecting **digital assets** (data, software, hardware, networks) from **unauthorized access, damage, disruption or theft**, so systems work safely even with internal errors or external attacks. *"Security is not just about defense, it is about trust."*

### CIA triad and the OS

| Pillar | Question | Meaning | OS mechanisms |
|---|---|---|---|
| **Confidentiality** | **Who** | Only authorized people can access | File permissions, user/kernel separation, process isolation (virtual memory), encryption |
| **Integrity** | **What** | Data stays accurate and unaltered except by authorized sources | Write protection, **journaling** (ext4, NTFS), checksums |
| **Availability** | **When** | Systems usable when needed | **Scheduler** (real-time priorities), resource limits, memory management |

The OS is where the triad is **enforced or undermined**. Each pillar can be Low or High, giving **8 combinations** (2³): all low = total compromise; all high = balanced resilience at high cost and complexity.

### Threats

| Threat | Description | Impact |
|---|---|---|
| **Malware** | Viruses, worms, trojans, ransomware, spyware | Theft (C), corruption (I), resource exhaustion (A) |
| **Phishing** | Deceptive messages to steal credentials or run code | **Initial access vector** to bypass OS authentication |
| **DoS/DDoS** | Exhaust resources or bandwidth | Downtime (A) |
| **Man-in-the-Middle** | Intercept communication to steal/alter data | C and I (e.g. unencrypted IPC or traffic) |
| **Insider threats** | People with legitimate access misuse it | Leaks, sabotage from inside |
| **Privilege escalation** | Exploit bugs to gain root/admin | **Complete compromise: all three pillars** |

### Authentication and authorization

`Identification (claim) → Authentication: "Who are you?" → Authorization: "What may you do?"`

| Method | Details |
|---|---|
| **Passwords** | Strengthen with **salting and hashing** (against offline cracking). Brute-force/dictionary attacks → **lockouts, rate limiting, complexity** |
| **MFA** | Two or more **independent** factors: something you **know** (password), **have** (token, smart card), **are** (biometrics) |
| **SSO** | One set of credentials for many systems. **OpenID Connect (OIDC)** does **authentication** and is built on **OAuth 2.0**, an **authorization** framework (e.g. "Log in with Google") |

### Access-control models

Enforced by the kernel's **reference monitor**, which checks every access request against the policy.

| Model | Who decides | Example |
|---|---|---|
| **DAC** (Discretionary) | The **owner** | You create a file and choose who can read/write/execute it |
| **MAC** (Mandatory) | **System-wide policy** (kernel) | You cannot share a file if the policy forbids it, even as owner |
| **RBAC** (Role-Based) | **Roles** | "HR Manager", "Database Admin": users get roles, roles get permissions |
| **ABAC** (Attribute-Based) | A **combination of attributes** | Department + time of day + IP address |

### Tools, cloud, best practices

- **Tools:** firewalls (filter traffic by rules), antivirus/antimalware, encryption (in transit and at rest), **IDS/IPS** (detect / also block), **SIEM** (aggregate and analyze logs).
- **Cloud and virtual environments:** **shared responsibility model** (provider secures the infrastructure; users secure their data and apps), **VM isolation** (hypervisor hardening against cross-VM attacks), **container security** (image scanning, runtime protection).
- **Best practices:** regular **updates/patching**, **strong unique passwords** + password managers, **least privilege**, **security awareness training**, **backups with tested recovery**.

### The chapter's discussion questions

**Q1. Hospital: confidentiality vs availability.** Doctors need instant access in emergencies, even offline, but the data is very sensitive. *Suggested answer:* do not drop either pillar; **balance** them. Keep availability high for authorized clinicians (local encrypted cache or offline copy, "break-glass" emergency access) while protecting confidentiality with **encryption at rest, RBAC, strong authentication and audit logs** of every emergency access, reviewed afterwards. In a life-or-death moment availability may temporarily take priority, but **accountability** (logging) replaces prevention, so confidentiality is not simply sacrificed.

**Q2. Technical controls vs awareness training.** *Suggested answer:* strict controls (MFA, password managers, MAC, RBAC, least privilege) **reduce** the damage of human mistakes, but they make training **more** important, not less: phishing is the main initial access vector and attackers target the human (MFA-fatigue prompts, social engineering, deepfakes). Controls should protect users from **predictable** mistakes by default; training prepares them for what controls cannot catch. **Defense in depth** needs both.

## Recap: Chapters I–III (Midterm Material)

### Chapter I: OS and system programming

- **OS** = software that manages hardware and software resources and provides common services; the **intermediary between user and hardware**. Not a goal: maximizing the hardware vendor's profit.
- **Five roles:** process, memory, file system, device management, user interface.
- **Kernel** manages resources (CPU, memory). **Monolithic kernel:** all services in kernel space (fast, a fault affects everything). **Microkernel:** most services in user space (robust, more overhead).
- **OS types:** single-user (MS-DOS), multi-user (Linux), batch (IBM OS), real-time (VxWorks, QNX), distributed (Amoeba), embedded, mobile (Android, iOS).
- **System programming** = software that provides services to other software or manages hardware (kernels, drivers, shells). **System calls:** `fork()`, `exec()`, `open()`.
- **Multiprogramming:** runs several processes concurrently by switching the CPU between them.

### Chapter II: processes and threads

- **Process** = a program in execution. Attributes: PID, program counter, state, priority, I/O status.
- **States:** New → Ready → Running → Waiting (I/O) → Terminated. Waiting → Ready, never straight to Running.
- **Zombie:** terminated, but its entry stays because the parent hasn't called `wait()`. **Orphan:** alive, but its parent died.
- **Thread** = smallest unit of execution; a "lightweight process" because it **shares memory and open files** with its process. Threads share code, data, heap and files; each has its **own stack, registers, PC**.
- Process: isolated, heavyweight, slow switch, needs IPC. Thread: shared, light, fast switch, no IPC needed.
- Multiprocessing → CPU-bound work, true parallelism. Threading → I/O-bound work, responsiveness.

### Chapter III: memory management

- **Goals:** allocation, protection, sharing, optimization. Hierarchy: registers → cache → RAM → secondary → tertiary (faster = smaller, costlier).
- **Fixed partitioning → internal fragmentation**; **dynamic partitioning → external fragmentation** (fix: compaction). Placement: first-fit, **best-fit (smallest hole that fits)**, worst-fit.
- **Paging:** pages (logical) ↔ frames (physical) through a **page table**; **solves external fragmentation**; small internal fragmentation. Physical address = frame × page size + offset.
- **Segmentation:** variable-size logical units (function, stack, array); external fragmentation.
- **Virtual memory** with **demand paging**; a **page fault** loads the page. Replacement: **FIFO** (oldest), **LRU** (least recently used), **Optimal** (used furthest in future, theoretical).
- **Buddy system:** power-of-2 blocks, split and merge (Linux kernel). **Slab:** pre-allocated caches for kernel objects.

## Most Important for the Exam

1. **Directory structures** (single, two-level with MFD/UFD, tree, acyclic graph, general graph) with one advantage and one disadvantage each; acyclic = no cycles, general = cycles → **garbage collection**.
2. **Directory implementation:** linear list **O(n)**, hash table **O(1) average** (collisions → chaining/open addressing, load factor), balanced tree **O(log n)**; 1,000,000 files → about 20 checks.
3. **Allocation methods:** contiguous (fast, external fragmentation), linked (no fragmentation, poor random access), indexed (random access, index overhead). **Bitmap**: 0 = free, 1 = allocated.
4. **Reliability:** journaling = log **before** applying changes; RAID 0 striping / 1 mirroring / 5 parity; **VFS** = many file systems under one interface.
5. **Time-slicing is a policy, context switching is a mechanism**; Waiting → Ready and New → Ready involve **no** context switch.
6. **Race condition vs deadlock vs starvation vs livelock** (the summary table: blocked? state? permanent?). `counter++` = read-modify-write → lost update.
7. **Four Coffman conditions**: break one → no deadlock (resource ordering, acquire-all-at-once). Critical-section requirements: **mutual exclusion, progress, bounded waiting**.
8. **Mutex (one printer, ownership) vs semaphore (3 printers, N permits, no ownership) vs condition variable (sleep until ready)**. IPC: pipes (one-way, related processes), **shared memory (fastest, needs a semaphore)**, sockets (bidirectional, across machines).
9. **Parallelism ⊆ concurrency**. User-level vs kernel-level threads; Many-to-One / One-to-One / Many-to-Many.
10. **Hypervisor Type 1 (bare-metal) vs Type 2 (hosted)**; full virtualization vs **paravirtualization (hypercalls)** vs hardware-assisted (CPU traps); **shadow page tables / EPT / NPT**.
11. **VMs vs containers** table; Docker vs Kubernetes (pods, nodes, services, controllers); **IaaS (EC2) / PaaS (App Engine) / FaaS (Lambda)**; live migration (vMotion); VM escape, side channels (Spectre/Meltdown).
12. **CIA = who / what / when** with OS mechanisms; **authentication vs authorization**; MFA factors; SSO with OIDC on OAuth 2.0; **DAC / MAC / RBAC / ABAC** and the **reference monitor**; shared responsibility model.
