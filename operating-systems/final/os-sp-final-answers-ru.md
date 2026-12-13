# OS and SP — подготовка к Final Exam: ответы

Источник: `OS and SP.pdf` (50 вопросов). Термины оставлены на английском, как в оригинале.

---

## File Systems

### 1. Three access methods — advantages
1. **Sequential access** — записи читаются/пишутся по порядку, одна за другой (как на ленте).
   - Просто реализовать: нужен только current-position pointer.
   - Очень быстро при чтении всего файла (логи, media streaming, компилятор читает исходник).
   - Работает на любом storage device, включая ленты.
2. **Direct (random/relative) access** — файл — это пронумерованный набор блоков фиксированного размера; любой блок `n` читается напрямую.
   - Мгновенный доступ к любой записи без чтения предыдущих.
   - Идеально для databases и больших файлов, где нужны только части.
   - Обновления можно делать на месте (in place).
3. **Indexed access** — index (как предметный указатель в книге) хранит keys → block pointers; ищем в index, затем переходим к блоку.
   - Быстрый поиск по ключу даже в очень больших файлах.
   - Поддерживает и sequential, и direct использование.
   - Multi-level indexes масштабируются до огромных файлов.

### 2. Three access methods — disadvantages
1. **Sequential**: долго добираться до записи в середине/конце (надо пройти всё перед ней); неэффективно при updates/inserts; плохо для интерактивных и database-нагрузок.
2. **Direct**: нужны fixed-size records и устройство с random access (диск, не лента); сложнее в управлении; при чтении всего файла по порядку особой выгоды нет, а fragmentation может снижать производительность.
3. **Indexed**: index занимает дополнительное место; его надо обновлять при каждом insert/delete (overhead); два обращения (index + data) на один поиск, если index не в кэше; самый сложный в реализации.

### 3. Three similarities: Tree, Acyclic Graph, General Graph
1. **Hierarchical organisation** — все три организуют файлы в directories и subdirectories, начиная от root.
2. **Path names** — файлы находят по absolute или relative paths, и все поддерживают current working directory.
3. **Grouping and isolation** — все позволяют группировать связанные файлы и давать каждому пользователю свои subdirectories; одно и то же имя файла может быть в разных directories.

### 4. Three differences
| | Tree | Acyclic Graph | General Graph |
|---|---|---|---|
| **Sharing** | Нет sharing — у каждого файла ровно один parent | Общие files/dirs через links (hard/soft) | Sharing через links, включая ссылки на ancestors |
| **Cycles** | Невозможны | Не разрешены (cycles предотвращаются) | Разрешены |
| **Deletion / traversal** | Простое удаление; простой обход | Нужны reference counts / обработка dangling pointers; у файла может быть несколько путей | Нужны garbage collection и cycle detection; обход может зациклиться навсегда |

### 5. Logical directory structures — evolution
1. **Single-level** — одна directory для всех файлов всех пользователей. Просто, но: name collisions, нет группировки по пользователям.
2. **Two-level** — каждый пользователь получает User File Directory (UFD) внутри Master File Directory (MFD). *Решает* name collisions между пользователями и изолирует их. *Проблема*: пользователь не может группировать свои файлы, sharing затруднён.
3. **Tree-structured** — subdirectories произвольной глубины, current directory, relative/absolute paths. *Решает* группировку файлов. *Проблема*: нет sharing файла/directory между пользователями.
4. **Acyclic graph** — разрешает shared files/subdirectories через links. *Решает* sharing. *Проблема*: несколько путей к одному файлу, сложное удаление (dangling pointers).
5. **General graph** — разрешает любые links, включая cycles. *Решает* полную гибкость ссылок. *Проблема*: cycles → бесконечный обход, недостижимые self-referencing структуры → нужна garbage collection.

### 6. Why garbage collection matters in a General Graph
При cycles directory может ссылаться на саму себя (прямо или косвенно). Если удалить её из parent, reference count никогда не упадёт до 0, потому что cycle всё ещё указывает на неё, — место не освобождается, хотя из root она недостижима. Garbage collector обходит file system от root, помечает всё достижимое и освобождает непомеченное, возвращая место, которое reference counting вернуть не может. (Это дорого, поэтому системы обычно избегают cycles.)

### 7. Directory implementation — evolution
1. **Linear list** — список пар (file name, pointer to data blocks). Просто программировать. *Проблема*: lookup, create, delete — O(n), медленно для больших directories; чтобы не было дубликатов имён, надо искать.
   - Вариант: **sorted list / B-tree** ускоряет поиск до O(log n) и даёт отсортированный вывод, но вставка дороже.
2. **Hash table** — linear list плюс hash table: hash(file name) → entry. *Решает* медленный поиск: lookup становится ~O(1). *Проблемы*: collisions (два имени, один slot) и фиксированный размер таблицы → решаются через **chaining** или **open addressing**, а также resizing/rehashing при росте таблицы.

### 8. O(1) lookup yet load factor can be 1
Load factor α = n / m (items / slots). O(1) — это *средняя* стоимость lookup, равная O(1 + α). При α = 1 в среднем один item на slot, поэтому ожидаемая стоимость O(1 + 1) = O(2) = O(1) — всё ещё константа. α = 1 означает лишь, что таблица «в среднем заполнена»; хорошая hash function распределяет items равномерно, и chain в каждом bucket остаётся короткой. Константное время сохраняется, пока α ограничен константой (таблицу увеличивают, когда α превышает порог).

### 9. More items than slots?
- **With chaining: да.** Каждый slot хранит linked list, поэтому n > m допустимо; α > 1. Производительность падает постепенно (O(1 + α)), поэтому таблицу обычно делают resize/rehash.
- **With open addressing: нет.** Каждый item занимает свой slot, поэтому n ≤ m (α ≤ 1). Когда таблица заполнена, её надо увеличить и сделать rehash.

### 10. Chaining vs open addressing
- **Chaining**: каждый slot хранит pointer на linked list. При collision новый item добавляется в список этого slot. Поиск: hash → slot, затем проход по списку. Просто, удаление лёгкое, работает при α > 1; тратит память на pointers.
- **Open addressing**: все items лежат в самой таблице. При collision проверяют (probe) другие slots в фиксированной последовательности, пока не найдут свободный: **linear probing** (h+1, h+2…), **quadratic probing** (h+1², h+2²…) или **double hashing** (вторая hash задаёт шаг). Поиск идёт по той же probe sequence. Нет лишних pointers, cache-friendly; но нужно α < 1, страдает от clustering, а удаление требует маркеров «tombstone».

### 11. Load factor vs load balancing
- **Load factor** — метрика *структуры данных*: α = items / slots в hash table. Показывает, насколько заполнена таблица, и предсказывает частоту collisions; по ней решают, когда делать resize.
- **Load balancing** — техника *уровня системы*: равномерное распределение работы (requests, processes, I/O, data) между несколькими ресурсами (CPUs, servers, disks), чтобы никто не был перегружен.
- Связь: хорошая hash function «балансирует нагрузку» ключей по buckets, но load factor — это число, а load balancing — действие.

### 12. Importance of the Virtual File System (VFS)
VFS — это abstraction layer в kernel между system calls (`open`, `read`, `write`) и конкретными file systems (ext4, NTFS, FAT, NFS…).
- **One uniform interface** — приложения используют одни и те же вызовы независимо от file system или устройства.
- **Multiple file systems at once** — локальные и сетевые file systems монтируются в одно дерево.
- **Extensibility** — новые file systems подключаются, реализуя операции VFS (объекты vnode/inode).
- **Optimisation** — общее кэширование (inode cache, dentry cache, page cache) для всех file systems, поэтому lookups и reads быстрые.
- **Transparency** — сетевые файлы выглядят как локальные.

### 13. "Directory structure is the engine, file system is the backend"?
Частично согласен, как аналогия. **Directory structure** — это логическая организация, обращённая к пользователю: она управляет naming, navigation, lookup и sharing — решает, *куда* указывает имя, и поэтому «двигает» каждый доступ к файлу. **File system** — реализация под ней: allocation блоков, free-space management, metadata, journaling, хранение на устройстве — backend, который реально хранит данные. Но directory structure сама *часть* file system (directories — это особые файлы, которые file system хранит), поэтому это не отдельный engine: file system — это вся система, где directory — front-end/index layer, а allocation/storage — back end.

---

## Concurrency

### 14. "Every parallel execution is concurrent, but not every concurrent execution is parallel"
- **Concurrency**: несколько задач *in progress* в один и тот же период времени (их жизненные интервалы пересекаются), независимо от того, выполняются ли они в один момент.
- **Parallelism**: несколько задач *выполняются в один и тот же момент* на разных cores/processors.
- Если задачи выполняются parallel, они точно в процессе одновременно → concurrent. Но на одном core задачи можно чередовать через time-slicing — это concurrent, но в каждый момент выполняется только одна → не parallel. Parallelism — подмножество concurrency.

### 15. One thread on one CPU core = concurrency?
Нет. Для concurrency нужны минимум две задачи, выполнение которых пересекается во времени. Один thread на одном core выполняет один поток инструкций последовательно — чередовать нечего. Concurrency появляется при **двух и более** threads/processes на одном core (time-slicing). (Thread всё ещё может пересекаться с I/O devices, работающими в фоне, но это hardware concurrency, а не concurrency самого thread.)

### 16. What makes concurrency and parallelism different
- **Concurrency** — про *structure / dealing with* многими задачами: чередование, переключение между ними; возможна на одном core. Цель: responsiveness, resource sharing.
- **Parallelism** — про *execution / doing* многих задач одновременно; требует нескольких cores/CPUs. Цель: speed-up/throughput.
- Concurrency = иллюзия одновременности (time-slicing); parallelism = настоящая одновременность (hardware).

### 17. Preemptive policy and time quantum
- **Preemptive policy**: ОС может принудительно забрать CPU у работающего process/thread (например, когда timer interrupt сообщает, что time quantum истёк, или пришла задача с более высоким priority), не дожидаясь, пока он сам отдаст CPU. Context switch сохраняет его state и загружает другой.
- **Why important**: не даёт одному процессу монополизировать CPU (бесконечные циклы, долгие jobs), обеспечивает fairness и хороший response time для интерактивных задач, делает систему устойчивой.
- **Quantum trade-off**:
  - *Too small* → много context switches; overhead переключения (сохранение/восстановление registers, сброс cache/TLB) съедает время CPU → низкий throughput.
  - *Too large* → ведёт себя как FCFS; плохой response time, интерактивные задачи ждут.
  - Правило: quantum намного больше времени context switch, но достаточно мал, чтобы ~80% CPU bursts завершались за один quantum.

### 18. Does context switching happen on preemption?
Да — preemption всегда вызывает context switch (работающую задачу убирают и загружают другую). Но не каждый context switch происходит из-за preemption: переключения бывают и **voluntary** (процесс блокируется на I/O, ждёт lock, вызывает `sleep`/`yield` или завершается). Итак: preemption ⇒ context switch, но context switch ⇏ preemption.

### 19. Why context switching is between Running and Ready
Context switch — это забрать CPU у одной задачи и отдать другой. CPU держит только задача в состоянии **Running**, а получить его может только задача в **Ready** (она загружена и ждёт только CPU). Задача в **Waiting/Blocked** не может выполняться, пока не случится её событие (I/O), — сначала она должна перейти в Ready. **New** задачи сначала допускаются в Ready; **Terminated** уже закончены. Поэтому scheduler/dispatcher всегда берёт замену для Running из очереди Ready. (Сама Running задача может уйти в Ready, Waiting или Terminated.)

### 20. Two similarities of concurrency challenges
(Challenges: race conditions, deadlock, starvation, livelock.)
1. **Same root cause — shared resources accessed by multiple tasks**: все возникают потому, что concurrent задачи конкурируют за shared data, locks или время CPU при плохой или отсутствующей координации.
2. **Non-deterministic and timing-dependent**: зависят от порядка планирования/чередования, поэтому проявляются непредсказуемо, их трудно воспроизвести и отладить, а решаются они механизмами synchronisation (mutexes, semaphores, правила порядка, fair scheduling).

(Также: все они снижают correctness или progress системы.)

### 21. Four conditions for deadlock (Coffman) — all must hold
1. **Mutual exclusion** — ресурс может держать только один процесс одновременно.
2. **Hold and wait** — процесс держит хотя бы один ресурс и ждёт другие.
3. **No preemption** — ресурсы нельзя отобрать принудительно; их освобождают только добровольно.
4. **Circular wait** — цикл P1 → P2 → … → Pn → P1, где каждый ждёт ресурс, удерживаемый следующим.
Нарушение любого из них предотвращает deadlock.

### 22. Fairness and aging vs starvation
- **Starvation**: процесс ждёт бесконечно, потому что всегда выбирают других (например, с более высоким priority).
- **Fairness**: scheduler гарантирует, что каждый процесс получит долю CPU/ресурса за ограниченное время — например round robin, FIFO-очереди для locks, fair-share scheduling. Никого не пропускают вечно.
- **Aging**: priority процесса постепенно растёт, пока он ждёт (например, +1 каждые N ms). Рано или поздно даже самый низкоприоритетный процесс становится самым приоритетным и выполняется, после чего priority сбрасывается.

### 23. Two similarities: Mutex vs Semaphore
1. **Both are synchronisation primitives** — защищают critical sections / shared resources и предотвращают race conditions.
2. **Both block (or sleep) waiting tasks** атомарными операциями — lock/unlock против wait (P)/signal (V), — поддерживаемыми ОС/hardware, и оба при неправильном использовании приводят к deadlock.

### 24. Two differences
1. **Count / number of holders**: mutex бинарный — ровно один владелец одновременно. Counting semaphore имеет целое значение и пускает до *N* задач к пулу ресурсов.
2. **Ownership / purpose**: у mutex есть владелец — разблокировать может только тот thread, который заблокировал; используется для **mutual exclusion**. У semaphore нет владельца — signal может сделать любой thread; используется для **signalling/coordination** (например, producer–consumer) и подсчёта ресурсов.

### 25. "Concurrency and parallelism can be observed in main memory"
Согласен.
- **Concurrency**: в памяти одновременно находится много процессов (multiprogramming); их address spaces сосуществуют, а CPU чередуется между ними. Threads одного процесса конкурентно делят одну память (shared memory IPC) — поэтому нужны locks.
- **Parallelism**: в multi-core системах несколько cores читают/пишут main memory в один и тот же момент через caches и memory controller (multi-channel memory, DMA от устройств, пока CPU работает). Протоколы cache coherence существуют именно из-за по-настоящему параллельного доступа к памяти.

### 26. Deadlock in CPU scheduling?
В строгом смысле нет: CPU — **preemptible** ресурс, ОС всегда может забрать его через timer interrupts, поэтому условие «no preemption» не выполняется и сам CPU не может быть причиной deadlock. Проблемы планирования на CPU проявляются как **starvation**, а не deadlock. Однако планируемые процессы всё равно могут попасть в deadlock из-за *других*, non-preemptible ресурсов (locks, devices), а в non-preemptive scheduler со spinlocks/priority inversion система может фактически зависнуть. Значит, deadlock — это проблема resource allocation, а не CPU scheduling.

---

## Virtualization

### 27. Virtual Machines vs Containers
- **VM**: виртуализирует **hardware**. Hypervisor запускает несколько полных guest OS, у каждой свой kernel. Сильная isolation; тяжёлые (гигабайты, загрузка за минуты).
- **Container**: виртуализирует **operating system**. Containers делят host kernel; isolation через namespaces и cgroups. Лёгкие (мегабайты, старт за секунды), но isolation слабее, и тип ОС должен совпадать с host.
- Главное отличие: **own kernel (VM) vs shared kernel (container).**

### 28. Full virtualization
Guest OS работает **unmodified** и не знает, что виртуализирована. Она выполняется в менее привилегированном ring; когда выполняет privileged/sensitive instruction, инструкция вызывает **trap** в hypervisor, который её эмулирует (**trap-and-emulate**). Sensitive instructions, не вызывающие trap на x86, обрабатываются через **binary translation** — hypervisor на лету переписывает такие инструкции guest kernel в безопасные последовательности. Память виртуализируется через shadow page tables. + Запускает любую ОС; – overhead на trapping/translation. (Например, ранние версии VMware.)

### 29. Paravirtualization
Guest OS kernel **modified**, чтобы знать, что работает на hypervisor. Вместо privileged instructions он делает явные **hypercalls** (как system calls к hypervisor) для обновления page tables, I/O, interrupts. Нет binary translation и дорогих traps → выше производительность, особенно I/O. – Требует изменить исходники ОС (трудно для закрытых ОС вроде Windows). (Например, Xen.)

### 30. Hardware-assisted virtualization
CPU даёт virtualization extensions (**Intel VT-x, AMD-V**): новый привилегированный режим (VMX root для hypervisor, non-root для guests). Guests работают **unmodified** прямо на CPU, в своём обычном ring 0 режима non-root; sensitive instructions автоматически вызывают **VM exit** в hypervisor, который их обрабатывает и делает **VM entry** обратно. Управляющая структура (VMCS/VMCB) хранит состояние guest. Память обрабатывается **EPT/NPT** в hardware. + Нет binary translation и изменения ОС, скорость близка к native.

### 31. Shadow page table and its importance
В VM три уровня адресов: Guest Virtual (GVA) → Guest Physical (GPA) → Host Physical (HPA). Page table гостя отображает только GVA→GPA, а настоящему MMU нужно GVA→HPA. **Shadow page table** поддерживается hypervisor, напрямую отображает **GVA → HPA**, и именно она загружается в MMU. Hypervisor ставит write-protect на guest page tables, перехватывает любое изменение и обновляет shadow table.
- **Importance**: позволяет unmodified guests использовать virtual memory на hardware без nested paging; гарантирует isolation (guest никогда не отобразит чужую host memory). Цена: много traps → overhead и дополнительная память на каждый процесс.

### 32. Without a shadow page table, can a VM save data in host physical memory?
Да — через **hardware-assisted nested paging (EPT у Intel / NPT у AMD)**. Guest свободно управляет своей page table (GVA→GPA), а hypervisor держит вторую таблицу (GPA→HPA). При TLB miss MMU аппаратно выполняет **two-dimensional page walk** по обеим таблицам, получает GVA→HPA и кэширует в TLB. Без shadow table и без trapping при обновлениях guest page table. (Paravirtualization — другой способ: guest через hypercalls просит hypervisor напрямую установить проверенные отображения.)

### 33. "Without EPT, NPT and shadow tables, VM data cannot be saved on host physical memory"
Guest думает, что его «физические» адреса (GPA) — настоящая RAM, но это иллюзия, созданная hypervisor. Что-то должно переводить GPA в настоящий HPA:
- **Shadow page tables** (software), или
- **EPT/NPT** (hardware nested paging).
Без такого слоя трансляции адреса guest либо указывали бы на неверную host memory (порча host и других VM — нет isolation), либо вообще не разрешались бы. Поэтому один из этих механизмов (или paravirtual hypercalls, делающие то же самое) обязателен, чтобы данные VM безопасно попадали в нужные host frames. Утверждение по существу верно для unmodified guests.

### 34. Shadow page table vs shadow copy — the same?
Нет.
- **Shadow page table** — структура *memory virtualization*, отображающая GVA→HPA; hypervisor синхронизирует её с guest page table, используется для трансляции адресов.
- **Shadow copy** (shadow paging / copy-on-write) — техника *сохранения данных*: при изменении копия пишется в новое место, а оригинал сохраняется до commit (snapshots, VM checkpoints, Windows Volume Shadow Copy, live-migration pre-copy). Цель — consistency/backup, а не трансляция.
Общее только слово «shadow» (скрытый дубликат), а назначение разное.

### 35. Why discuss cloud computing when discussing virtualization
Virtualization — **фундамент** cloud computing. Из неё вытекают ключевые свойства cloud:
- **Resource pooling / multi-tenancy** — VM/containers многих клиентов на одних физических серверах.
- **Rapid elasticity** — VM создаются, клонируются, меняют размер и уничтожаются за секунды.
- **On-demand self-service & measured service** — виртуальные ресурсы выделяются через API и измеряются.
- **Live migration, snapshots, high availability.**
IaaS продаёт VM напрямую; PaaS и FaaS работают поверх виртуализированной инфраструктуры. То есть virtualization — это технология, cloud — сервисная модель на ней, и именно в cloud security risks виртуализации важнее всего.

### 36. Two risks of live migration
1. **Data exposure in transit (confidentiality/integrity)** — память VM, включая пароли, ключи и данные сессий, передаётся по сети; без шифрования/аутентификации **MitM** может читать или изменять её либо подсунуть вредоносную VM.
2. **Unauthorised / malicious migration and availability issues** — атакующий, контролирующий интерфейс миграции, может перенести VM на скомпрометированный host или завалить hosts миграциями (DoS); неудачная миграция или долгий downtime приводят к потере данных или отказу сервиса. Кроме того, security policies (firewall rules, access controls) могут не переехать вместе с VM.

### 37. Microkernel vs monolithic hypervisors and attacks
Нет, не в одинаковой степени. **Microkernel-based hypervisor** (например, Hyper-V, Xen-style) держит в самом привилегированном слое минимум кода (scheduling, memory, IPC); drivers и management работают в отдельных, менее привилегированных partitions. Маленький **Trusted Computing Base** → малая attack surface, а скомпрометированный driver изолирован. **Monolithic hypervisor** (например, ESXi, KVM style) держит drivers и многие services внутри себя: больше кода → больше багов, больше attack surface, и один скомпрометированный компонент (например, device driver) компрометирует весь hypervisor и все VM. Monolithic выигрывает в производительности, но не в минимизации рисков.

### 38. How virtualization addresses the CIA triad
- **Confidentiality** — сильная isolation между VM (отдельные address spaces через EPT/shadow tables, отдельные virtual devices); один tenant не может читать память/диск другого; зашифрованные VM images.
- **Integrity** — snapshots и checkpoints позволяют откатиться к known-good state; hypervisor контролирует и проверяет privileged operations; VM introspection обнаруживает tampering; immutable images.
- **Availability** — live migration (переносим VM с отказывающих hosts), high-availability clustering, быстрое восстановление из snapshots/backups, resource limits не дают одной VM «уморить голодом» другие.
(Оговорка: hypervisor становится single point of failure — hyperjacking, VM escape.)

### 39. High confidentiality, low integrity and availability — dominant risk
Доминирующий риск: **data corruption / tampering and service outage**. Данные хорошо скрыты, но их можно незаметно изменить (низкая integrity) → неверные, недостоверные данные и решения, — и они могут быть недоступны, когда нужны (DoS, сбои, нет backups). Из двух обычно опаснее риск **integrity**: владелец продолжает использовать испорченные данные, считая их правильными; конфиденциальные, но неверные данные бесполезны. С точки зрения бизнеса система «secure but unusable/unreliable».

### 40. High confidentiality, integrity and availability — dominant risk
Ни одна слабость CIA не доминирует; остаточные риски:
- **Over-trust / insider and human risk** — social engineering, скомпрометированные авторизованные аккаунты, злоупотребления инсайдеров обходят технические меры.
- **Complexity and cost** — сильная защита всех трёх столпов дорога и сложна; сложность порождает misconfiguration risk и конфликты между столпами (жёсткая confidentiality может снижать availability/usability).
- **Unknown/zero-day threats** — ни одна система не защищена на 100%.
Значит, доминирующий риск — человеческий фактор/insider threat и misconfiguration плюс риск самоуспокоенности.

### 41. Authorization addresses confidentiality?
В основном верно, но неполно. Authorization (access control) решает, **кто что может делать**: запрет неавторизованного **read** защищает **confidentiality**. Но она также контролирует права write/modify/delete, то есть защищает **integrity**, и может ограничивать, кто может останавливать/потреблять сервисы, что поддерживает **availability**. Значит, authorization в первую очередь, но не только, про confidentiality. (И она сначала опирается на authentication.)

### 42. Salting and hashing
- **Hashing**: система хранит `H(password)` с one-way function (желательно медленной: bcrypt, scrypt, Argon2, PBKDF2), никогда не plaintext. При login хэшируют введённый пароль и сравнивают. Если база утечёт, plaintext атакующим не достанется.
- **Problem**: одинаковые пароли дают одинаковые hashes; атакующие используют заранее вычисленные **rainbow tables** и dictionary attacks.
- **Salting**: для каждого пользователя генерируют уникальный случайный salt и хранят `H(salt || password)` вместе с salt. Одинаковые пароли → разные hashes; rainbow tables бесполезны; каждый пароль надо взламывать отдельно.
- (Опционально **pepper**: секрет, хранимый вне БД.)

### 43. Complementarity of the three authentication methods
Три фактора:
1. **Something you know** — password, PIN. Дёшево и просто, но можно угадать, выманить фишингом, «слить».
2. **Something you have** — phone OTP, smart card, security key. Трудно украсть удалённо, но можно потерять или украсть физически.
3. **Something you are** — biometrics (отпечаток, лицо). Всегда с тобой, трудно передать, но нельзя сменить при компрометации, бывают false matches.
Каждый закрывает слабости других: украденный пароль бесполезен без токена; украденный токен — без PIN/biometric; biometrics привязывает личность. В **MFA** атакующему надо одновременно победить несколько независимых механизмов.

### 44. RBAC vs ABAC
- **RBAC (Role-Based Access Control)** — permissions назначаются **roles** (admin, teacher, student), пользователи получают roles. Доступ = «есть ли у роли пользователя это permission?». Просто, легко аудировать, но грубо — при тонких правилах возникает «role explosion».
- **ABAC (Attribute-Based Access Control)** — решения принимаются **policies над attributes** пользователя (department, clearance), ресурса (owner, sensitivity), действия и окружения (time, location, device). Например: «doctors may read records of their own patients during working hours from the hospital network». Тонко, динамично, context-aware, но сложно проектировать и аудировать.

### 45. Shared security responsibility in the cloud
Безопасность разделена между **cloud provider** и **customer**: provider защищает *сам cloud* (физические data centres, hardware, network, hypervisor), а customer — *то, что он туда кладёт* (data, identities/access, configuration, applications). Граница сдвигается в зависимости от service model:
- **IaaS** — customer управляет OS, patches, middleware, apps, data, firewall config.
- **PaaS** — provider также управляет OS и runtime; customer — apps, data, access.
- **SaaS/FaaS** — provider управляет почти всем; за customer остаются data, user access и configuration.
Логика: кто контролирует слой, тот отвечает за его защиту; customer **всегда** отвечает за свои данные и identities. Большинство cloud-утечек — из-за misconfiguration на стороне клиента.

### 46. Three similarities: IaaS, PaaS, FaaS
1. **Cloud delivery on virtualized infrastructure** — все работают на общих виртуализированных data centres провайдера (multi-tenancy).
2. **On-demand, elastic, pay-as-you-go** — ресурсы выделяются через self-service и оплачиваются по использованию; не нужно покупать hardware заранее.
3. **Shared responsibility model** — безопасность делится между provider и customer; customer всегда владеет своими данными и access control.

### 47. Three differences
| | IaaS | PaaS | FaaS (serverless) |
|---|---|---|---|
| **What you get / manage** | VMs, storage, network; вы управляете OS, runtime, apps | Платформа/runtime; вы управляете только app и data | Отдельные functions; вы управляете только кодом |
| **Control vs convenience** | Максимум control и админ-работы | Средне | Минимум control и админ-работы |
| **Scaling & billing** | Scaling настраиваете сами; оплата за время работы VM | Autoscaling платформы; оплата за app instances | Event-driven, автоматически scales to zero; оплата за invocation/execution time |
| Example | AWS EC2 | Heroku, Google App Engine | AWS Lambda |

### 48. Buffer in journaling vs caching
- **Journaling buffer** (log): изменения сначала пишутся в journal (область лога на диске) **до** применения к file system. Цель: **reliability / crash consistency** — после сбоя journal воспроизводят или отбрасывают, восстанавливая согласованное состояние. Он хранит *pending changes* и должен попасть на persistent storage.
- **Cache buffer** (buffer cache/page cache): держит копии часто используемых disk blocks в **RAM**. Цель: **performance** — меньше обращаться к медленному диску; запись может откладываться (write-back). Хранит *копии данных*, volatile и может пропасть при сбое.
- Коротко: journaling buffer = безопасность (durability, consistency); cache buffer = скорость.

### 49. Acronyms
| Acronym | Значение |
|---|---|
| **DDoS** | Distributed Denial of Service — множество скомпрометированных машин заваливают цель запросами, делая её недоступной |
| **MitM** | Man-in-the-Middle — атакующий тайно перехватывает/изменяет связь между двумя сторонами |
| **SSO** | Single Sign-On — один login даёт доступ к нескольким системам |
| **VMs** | Virtual Machines — программная эмуляция целого компьютера со своей ОС на hypervisor |
| **EPT** | Extended Page Tables — аппаратный nested paging от Intel (GPA→HPA) |
| **NPT** | Nested Page Tables — аналог EPT у AMD (также называется RVI) |
| **IPC** | Inter-Process Communication — механизмы обмена данными между процессами (pipes, shared memory, message queues, sockets) |
| **Mutex** | Mutual Exclusion — lock, пускающий в critical section только один thread |
| **CRUD** | Create, Read, Update, Delete — базовые операции с данными |
| **VFS** | Virtual File System — abstraction layer в kernel поверх разных file systems |
| **FAT** | File Allocation Table — простая file system (FAT12/16/32, exFAT) с таблицей связанных clusters |
| **NTFS** | New Technology File System — journaling file system Windows с ACLs, MFT |
| **APFS** | Apple File System — file system macOS/iOS с copy-on-write, snapshots, encryption |
| **HDFS** | Hadoop Distributed File System — распределённая FS, хранит большие файлы реплицированными блоками по кластеру |
| **RAID** | Redundant Array of Independent (Inexpensive) Disks — объединение дисков для избыточности и/или скорости (RAID 0, 1, 5, 6, 10) |

### 50. Surprise question
Заранее неизвестен — повторите все темы выше.
