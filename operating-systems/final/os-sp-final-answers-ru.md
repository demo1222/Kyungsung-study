# OS and SP — подготовка к Final Exam: ответы

Экзамен на английском, поэтому все ключевые термины оставлены по-английски. Объяснения — обычным русским языком.

> ⚠ В нескольких вопросах (7, 13, 20, 34, 36, 39, 40, 43) слайды профессора говорят иначе, чем этот файл. Там добавлена пометка **«По слайдам»**: на экзамене лучше отвечать так, как на слайдах.

---

## File Systems

### 1. Three access methods — advantages

1. **Sequential access** — записи читаются и пишутся строго по порядку, одна за другой, как на магнитной ленте.
   - Проще всего реализовать: достаточно одного current-position pointer.
   - Самый быстрый вариант, когда файл читают целиком: логи, media streaming, компилятор, читающий исходный код.
   - Работает на любом storage device, даже на ленте.
2. **Direct (random / relative) access** — файл состоит из пронумерованных блоков одинакового размера, и к любому блоку `n` можно обратиться сразу.
   - Нужная запись читается за один шаг, без чтения предыдущих.
   - Отлично подходит для databases и больших файлов, из которых нужны только отдельные части.
   - Записи можно обновлять прямо на месте (in place).
3. **Indexed access** — есть index (как алфавитный указатель в конце книги): key → block pointer. Сначала ищем в index, потом сразу идём к нужному блоку.
   - Быстрый поиск по ключу даже в огромных файлах.
   - Позволяет работать и sequential, и direct.
   - Multi-level indexes позволяют работать с очень большими файлами.

### 2. Three access methods — disadvantages

1. **Sequential:** до записи в середине или в конце файла долго добираться — нужно пройти всё, что перед ней. Вставки и изменения в середине обходятся дорого. Плохо подходит для databases и интерактивной работы.
2. **Direct:** нужны fixed-size records и устройство с random access (диск, а не лента). Управлять сложнее. Если файл всё равно читается целиком по порядку, выигрыша нет, а fragmentation может замедлять работу.
3. **Indexed:** index занимает дополнительное место, и его нужно обновлять при каждом insert/delete (overhead). Если index не в кэше, один поиск стоит двух обращений к диску (index + data). Самый сложный из трёх в реализации.

### 3. Three similarities: Tree, Acyclic Graph, General Graph

1. **Hierarchical organisation** — во всех трёх файлы разложены по directories и subdirectories, а всё начинается с root.
2. **Path names** — во всех трёх файл находят по absolute или relative path, и везде есть current working directory.
3. **Grouping and isolation** — во всех трёх можно группировать связанные файлы и давать каждому пользователю свои subdirectories. Одинаковые имена файлов могут быть в разных directories.

### 4. Three differences

| | Tree | Acyclic Graph | General Graph |
|---|---|---|---|
| **Sharing** | Нет: у каждого файла ровно один parent | Общие files/directories через links (hard/soft) | Через любые links, даже на ancestors |
| **Cycles** | Невозможны | Запрещены | Разрешены |
| **Deletion / traversal** | Удаление и обход простые | У файла может быть несколько путей; нужны reference counts и защита от dangling pointers | Нужны garbage collection и cycle detection; обход может зациклиться |

### 5. Logical directory structures — evolution

1. **Single-level** — одна directory на все файлы всех пользователей. Просто, но возникают name collisions и нет группировки по пользователям.
2. **Two-level** — у каждого пользователя своя User File Directory (UFD), а все UFD перечислены в Master File Directory (MFD). **Решает:** name collisions между пользователями, пользователи изолированы. **Остаётся:** свои файлы нельзя разложить по папкам, sharing затруднён.
3. **Tree-structured** — subdirectories любой глубины, current directory, relative/absolute paths. **Решает:** группировку файлов. **Остаётся:** нельзя разделить файл или directory между пользователями.
4. **Acyclic graph** — общие files/subdirectories через links. **Решает:** sharing. **Остаётся:** к одному файлу ведут несколько путей, удаление усложняется (dangling pointers).
5. **General graph** — разрешены любые links, в том числе cycles. **Решает:** даёт полную свободу ссылок. **Остаётся:** из-за cycles обход может стать бесконечным, а недостижимые структуры, ссылающиеся сами на себя, не удаляются, поэтому нужна garbage collection.

### 6. Why garbage collection matters in a General Graph

Из-за cycles directory может ссылаться сама на себя (напрямую или через другие directories). Если её убрать из parent, reference count так и не станет 0: cycle продолжает на неё ссылаться. В итоге место не освобождается, хотя из root до неё уже не добраться. Garbage collector обходит file system от root, помечает всё, до чего можно дойти, и освобождает всё непомеченное. Так возвращается место, которое reference counting вернуть не может. Это дорогая операция, поэтому системы обычно стараются не допускать cycles.

### 7. Directory implementation — evolution

1. **Linear list** — список пар (file name, pointer to data blocks). Легко запрограммировать. **Проблема:** lookup, create и delete занимают O(n), и на больших directories это медленно. Перед созданием файла приходится делать поиск, чтобы не получить дубликат имени. Вариант: sorted list / B-tree ускоряет поиск до O(log n) и выдаёт файлы по порядку, но вставка становится дороже.
2. **Hash table** — тот же linear list плюс hash table: hash(file name) → entry. **Решает:** медленный поиск, lookup становится ~O(1). **Проблемы:** collisions (два имени попадают в один slot) и фиксированный размер таблицы. Их решают через chaining или open addressing, а при росте делают resizing/rehashing.

> **По слайдам:** три шага в таком порядке: **linear list → hash table → tree (B-tree / B+ tree)**. Tree решает то, чего нет у hash table: файлы хранятся отсортированными, нет collisions и rehashing, поиск O(log n) (1 000 000 файлов ≈ 20 проверок). Именно так устроены реальные file systems (ext4, NTFS, APFS).

### 8. O(1) lookup yet load factor can be 1

Load factor α = n / m (items / slots). O(1) — это средняя стоимость lookup, которая на самом деле равна O(1 + α). При α = 1 в каждом slot в среднем лежит один item, значит, поиск стоит O(1 + 1) = O(2) = O(1), то есть по-прежнему константа. α = 1 означает только, что таблица «в среднем заполнена». Хорошая hash function раскладывает items равномерно, поэтому chain в каждом bucket остаётся короткой. Время остаётся константным, пока α ограничен константой: когда α превышает порог, таблицу увеличивают.

### 9. More items than slots?

- **With chaining: да.** В каждом slot хранится linked list, поэтому n > m допустимо (α > 1). Производительность падает постепенно, O(1 + α), поэтому таблицу обычно увеличивают (resize/rehash).
- **With open addressing: нет.** Каждому item нужен свой slot, поэтому n ≤ m (α ≤ 1). Когда таблица заполнилась, её нужно увеличить и сделать rehash.

### 10. Chaining vs open addressing

- **Chaining:** в каждом slot хранится pointer на linked list. При collision новый item просто добавляется в список этого slot. Поиск: hash → slot, затем проход по списку. Просто, удаление лёгкое, работает и при α > 1; минус — память на pointers.
- **Open addressing:** все items лежат прямо в таблице. При collision проверяются (probe) другие slots в заранее заданном порядке, пока не найдётся свободный: linear probing (h+1, h+2, …), quadratic probing (h+1², h+2², …) или double hashing (шаг задаёт вторая hash function). Поиск идёт по той же probe sequence. Нет лишних pointers, хорошо работает с cache; но нужно α < 1, бывает clustering, а при удалении приходится ставить метки «tombstone», чтобы поиск не обрывался раньше времени.

### 11. Load factor vs load balancing

- **Load factor** — число, характеристика одной структуры данных: α = items / slots в hash table. Показывает, насколько таблица заполнена, позволяет предсказать количество collisions и решить, когда делать resize.
- **Load balancing** — действие на уровне всей системы: работу (requests, processes, I/O, data) распределяют равномерно между ресурсами (CPUs, servers, disks), чтобы ничто не было перегружено.
- **Связь:** хорошая hash function тоже «балансирует» ключи по buckets. Но load factor — это число, а load balancing — действие.

### 12. Importance of the Virtual File System (VFS)

VFS — это abstraction layer в kernel между system calls (`open`, `read`, `write`) и конкретными file systems (ext4, NTFS, FAT, NFS …).

- **One uniform interface** — программа вызывает одни и те же функции, на какой бы file system или устройстве ни лежал файл.
- **Multiple file systems at once** — локальные и сетевые file systems монтируются в одно общее дерево.
- **Extensibility** — новая file system подключается, если реализует операции VFS (объекты vnode/inode); программы менять не нужно.
- **Optimisation** — общие кэши (inode cache, dentry cache, page cache) работают для всех file systems, поэтому lookups и reads быстрые.
- **Transparency** — сетевые файлы выглядят так же, как локальные.

### 13. "Directory structure is the engine, file system is the backend"?

Частично согласен — как аналогия. Directory structure — это логическая организация, которую видит пользователь: naming, navigation, lookup, sharing. Она определяет, куда ведёт имя, и через неё проходит каждый доступ к файлу. File system — это реализация под ней: allocation блоков, free-space management, metadata, journaling, хранение на устройстве; то есть backend, который действительно хранит данные. Но directory structure сама является частью file system (directories — это особые файлы, которые file system хранит), поэтому отдельным engine её назвать нельзя: file system — это вся система, directory — её front-end / index layer, а allocation и storage — back end.

> **По слайдам:** утверждение **перевёрнуто, отвечай «disagree»**. Слайд: *"The directory structure is the user-friendly interface, and the file system is the engine."* Directory structure — это интерфейс (front end), а file system — engine.

---

## Concurrency

### 14. "Every parallel execution is concurrent, but not every concurrent execution is parallel"

- **Concurrency:** несколько задач находятся in progress в один и тот же промежуток времени (их время жизни пересекается), даже если в каждый конкретный момент выполняется только одна.
- **Parallelism:** несколько задач выполняются в один и тот же момент на разных cores/processors.

Если задачи выполняются parallel, то они, конечно, и in progress одновременно, значит, concurrent. Но на одном core задачи можно чередовать через time-slicing: это concurrent, но в каждый момент работает только одна, значит, не parallel. Parallelism — подмножество concurrency.

### 15. One thread on one CPU core = concurrency?

**Нет.** Для concurrency нужны минимум две задачи, выполнение которых пересекается во времени. Один thread на одном core — это один поток инструкций, выполняемый последовательно; чередовать нечего. Concurrency появляется, когда на одном core есть два и более threads/processes (time-slicing). (Thread может работать параллельно с I/O devices в фоне, но это уже hardware concurrency, а не concurrency самого thread.)

### 16. What makes concurrency and parallelism different

- **Concurrency** — это про structure, про *dealing with* many tasks: задачи чередуются, система переключается между ними. Возможна на одном core. Цель — responsiveness и resource sharing.
- **Parallelism** — это про execution, про *doing* many tasks одновременно. Нужно несколько cores/CPUs. Цель — speed-up и throughput.
- Коротко: concurrency — иллюзия одновременности (time-slicing), parallelism — настоящая одновременность (hardware).

### 17. Preemptive policy and time quantum

- **Preemptive policy:** ОС может отобрать CPU у работающего process/thread, не дожидаясь, пока он отдаст его сам, — например, когда timer interrupt сообщает, что time quantum закончился, или пришла задача с более высоким priority. Context switch сохраняет состояние (state) текущей задачи и загружает другую.
- **Why important:** ни один процесс не может занять CPU навсегда (бесконечный цикл, долгий job); обеспечивается fairness и быстрый response time для интерактивных задач; система работает стабильнее.
- **Quantum trade-off:**
  - **Too small** → слишком много context switches. На сохранение и восстановление registers, сброс cache/TLB уходит много времени CPU → низкий throughput.
  - **Too large** → система ведёт себя как FCFS: плохой response time, интерактивным задачам приходится ждать.
  - Правило: quantum должен быть намного длиннее context switch, но достаточно коротким, чтобы ~80% CPU bursts укладывались в один quantum.

### 18. Does context switching happen on preemption?

**Да:** preemption всегда приводит к context switch — работающую задачу снимают и запускают другую. Но не каждый context switch вызван preemption: бывают и voluntary переключения — процесс блокируется на I/O, ждёт lock, вызывает `sleep` / `yield` или завершается. Итак: preemption ⇒ context switch, но context switch ⇏ preemption.

### 19. Why context switching is between Running and Ready

Context switch — это когда CPU забирают у одной задачи и отдают другой. CPU занимает только задача в состоянии **Running**, а получить его может только задача в **Ready** (она уже загружена и ждёт только CPU). Задача в Waiting/Blocked выполняться не может, пока не произойдёт её событие (например, I/O), — после этого она сначала переходит в Ready. Задача в New сначала должна попасть в Ready, а задача в Terminated уже закончилась. Поэтому scheduler/dispatcher всегда берёт следующую задачу из очереди Ready. (Сама Running задача при этом может уйти в Ready, Waiting или Terminated.)

### 20. Two similarities of concurrency challenges

(Challenges: race conditions, deadlock, starvation, livelock.)

1. **Same root cause — shared resources accessed by multiple tasks.** Все они возникают, когда concurrent задачи конкурируют за shared data, locks или время CPU, а координации нет или она плохая.
2. **Non-deterministic and timing-dependent.** Все зависят от того, в каком порядке scheduler чередует задачи, поэтому проявляются непредсказуемо, их трудно воспроизвести и отладить. Лечатся они механизмами synchronisation (mutexes, semaphores, порядок захвата locks, fair scheduling).

(Ещё одно общее: все они нарушают correctness или progress системы.)

> **По слайдам:** четыре challenge — race condition, deadlock, starvation, livelock; critical section — это участок кода, за который они борются.

### 21. Four conditions for deadlock (Coffman) — all must hold

1. **Mutual exclusion** — ресурс в каждый момент может держать только один процесс.
2. **Hold and wait** — процесс держит хотя бы один ресурс и при этом ждёт другие.
3. **No preemption** — ресурс нельзя отобрать силой, процесс отдаёт его только сам.
4. **Circular wait** — есть цикл P1 → P2 → … → Pn → P1, где каждый ждёт ресурс, который держит следующий.

Если нарушить хотя бы одно условие, deadlock невозможен.

### 22. Fairness and aging vs starvation

- **Starvation:** процесс ждёт бесконечно долго, потому что CPU постоянно отдают другим (например, задачам с более высоким priority).
- **Fairness:** scheduler гарантирует, что каждый процесс получит свою долю CPU/ресурса за ограниченное время: round robin, FIFO-очереди на locks, fair-share scheduling. Никого не пропускают вечно.
- **Aging:** priority процесса растёт, пока он ждёт (например, +1 каждые N ms). В конце концов даже процесс с самым низким priority становится самым приоритетным и выполняется, после чего его priority сбрасывается.

### 23. Two similarities: Mutex vs Semaphore

1. **Both are synchronisation primitives** — оба защищают critical sections / shared resources и предотвращают race conditions.
2. **Both block (or sleep) waiting tasks using atomic operations** — lock/unlock у mutex и wait (P) / signal (V) у semaphore; атомарность обеспечивают ОС и hardware. При неправильном использовании оба могут привести к deadlock.

### 24. Two differences

1. **Count / number of holders:** mutex бинарный — в каждый момент у него ровно один владелец. Counting semaphore хранит целое число и пускает к пулу ресурсов до N задач одновременно.
2. **Ownership / purpose:** у mutex есть владелец — разблокировать его может только тот thread, который заблокировал; используется для mutual exclusion. У semaphore владельца нет — signal может вызвать любой thread; используется для signalling/coordination (например, producer–consumer) и для подсчёта свободных ресурсов.

### 25. "Concurrency and parallelism can be observed in main memory"

**Согласен.**

- **Concurrency:** в памяти одновременно находятся много процессов (multiprogramming); их address spaces существуют одновременно, а CPU переключается между ними. Threads одного процесса работают с одной и той же памятью (shared memory IPC) — именно поэтому нужны locks.
- **Parallelism:** в multi-core системе несколько cores читают и пишут main memory в один и тот же момент через caches и memory controller (multi-channel memory; устройства пишут через DMA, пока работает CPU). Протоколы cache coherence существуют именно потому, что к памяти обращаются по-настоящему параллельно.

### 26. Deadlock in CPU scheduling?

Строго говоря, **нет**. CPU — preemptible ресурс: ОС всегда может забрать его через timer interrupt. Значит, условие «no preemption» не выполняется, и сам CPU не может стать причиной deadlock. Плохое планирование CPU приводит к starvation, а не к deadlock. Но сами процессы всё равно могут попасть в deadlock из-за других, non-preemptible ресурсов (locks, devices), а при non-preemptive scheduler со spinlocks / priority inversion система может фактически зависнуть. Вывод: deadlock — это проблема resource allocation, а не CPU scheduling.

---

## Virtualization

### 27. Virtual Machines vs Containers

- **VM** виртуализирует hardware. Hypervisor запускает несколько полноценных guest OS, у каждой свой kernel. Сильная isolation, но VM тяжёлые: гигабайты, загрузка за минуты.
- **Container** виртуализирует operating system. Containers используют общий host kernel, а изолируются через namespaces и cgroups. Лёгкие: мегабайты, старт за секунды; но isolation слабее, и ОС внутри должна быть того же типа, что и host.
- **Главное отличие:** own kernel (VM) vs shared kernel (container).

### 28. Full virtualization

Guest OS работает **unmodified** и не знает, что она в VM. Она запущена с меньшими привилегиями, чем думает (в менее привилегированном ring). Когда она выполняет privileged/sensitive instruction, происходит trap в hypervisor, и тот эмулирует эту инструкцию (trap-and-emulate). На x86 некоторые sensitive instructions не вызывают trap — их hypervisor находит и на лету переписывает в безопасные последовательности (**binary translation**). Память виртуализируется через shadow page tables.
**Плюс:** можно запустить любую ОС. **Минус:** overhead на trapping и translation. (Пример: ранние версии VMware.)

### 29. Paravirtualization

Kernel guest OS **изменён (modified)**, чтобы знать, что работает поверх hypervisor. Вместо privileged instructions он явно вызывает hypervisor через **hypercalls** (как system calls, только к hypervisor) — для изменения page tables, I/O, interrupts. Нет binary translation и дорогих traps → выше производительность, особенно на I/O.
**Минус:** нужно менять исходный код ОС, а для закрытых ОС вроде Windows это сложно. (Пример: Xen.)

### 30. Hardware-assisted virtualization

CPU поддерживает virtualization extensions (**Intel VT-x, AMD-V**) с новым режимом: VMX root для hypervisor и non-root для guests. Guests работают **unmodified** прямо на CPU, их kernel — в своём обычном ring 0, но в режиме non-root. Когда guest выполняет sensitive instruction, CPU сам делает **VM exit** в hypervisor; тот обрабатывает её и возвращает управление через **VM entry**. Состояние guest хранится в управляющей структуре (VMCS/VMCB). Память транслируется аппаратно через **EPT/NPT**.
**Плюс:** не нужны ни binary translation, ни изменения ОС; скорость близка к native.

### 31. Shadow page table and its importance

В VM три уровня адресов: Guest Virtual (GVA) → Guest Physical (GPA) → Host Physical (HPA). Page table гостя переводит только GVA → GPA, а настоящему MMU нужно GVA → HPA. Поэтому hypervisor ведёт **shadow page table**, которая переводит GVA → HPA напрямую, — именно её загружают в MMU. Hypervisor ставит write-protect на page tables гостя, перехватывает каждое их изменение и обновляет shadow table.

**Importance:** благодаря ей unmodified guests могут пользоваться virtual memory на железе без nested paging; кроме того, она обеспечивает isolation — guest никогда не получит доступ к чужой host memory. **Цена:** много traps (overhead) и дополнительная память на каждый процесс.

### 32. Without a shadow page table, can a VM save data in host physical memory?

**Да — через hardware-assisted nested paging (EPT у Intel / NPT у AMD).** Guest сам свободно управляет своей page table (GVA → GPA), а hypervisor ведёт вторую таблицу (GPA → HPA). При TLB miss MMU аппаратно проходит по обеим таблицам (two-dimensional page walk), получает GVA → HPA и кэширует результат в TLB. Shadow table не нужна, и изменения guest page table не вызывают traps. (Ещё один способ — paravirtualization: guest через hypercalls просит hypervisor установить проверенные отображения.)

### 33. "Without EPT, NPT and shadow tables, VM data cannot be saved on host physical memory"

Guest считает свои «физические» адреса (GPA) настоящей RAM, но это иллюзия, которую создаёт hypervisor. Кто-то должен переводить GPA в настоящий HPA:

- **shadow page tables** (программно), или
- **EPT/NPT** (аппаратный nested paging).

Без такого слоя трансляции адреса guest указывали бы не на ту host memory (порча host и других VM — никакой isolation) или вообще не могли бы быть разрешены. Поэтому один из этих механизмов (или paravirtual hypercalls, которые делают то же самое) обязателен, чтобы данные VM безопасно попадали в нужные host frames. **Утверждение по сути верно** для unmodified guests.

### 34. Shadow page table vs shadow copy — the same?

**Нет.**

- **Shadow page table** — структура memory virtualization, переводящая GVA → HPA; hypervisor держит её в синхронизации с page table гостя. Нужна для трансляции адресов.
- **Shadow copy** (shadow paging / copy-on-write) — техника сохранения данных: изменения пишутся в новое место, а оригинал сохраняется до commit (snapshots, VM checkpoints, Windows Volume Shadow Copy, live-migration pre-copy). Цель — consistency и backup, а не трансляция адресов.

Общее у них только слово «shadow» (скрытая копия), а назначение разное.

> **По слайдам:** в этом курсе ответ **«да»**. Chapter VI, slide 20: page table гостя доходит только до guest physical, *"so the hypervisor builds a shadow copy that does the full job"*. Shadow page table — это и есть shadow copy page table гостя. Разницу с backup-техникой можно упомянуть как дополнение.

### 35. Why discuss cloud computing when discussing virtualization

Virtualization — фундамент cloud computing. Из неё напрямую вытекают главные свойства cloud:

- **Resource pooling / multi-tenancy** — VM и containers многих клиентов работают на одних и тех же физических серверах.
- **Rapid elasticity** — VM создаются, клонируются, меняют размер и удаляются за секунды.
- **On-demand self-service & measured service** — виртуальные ресурсы выдаются через API, а их использование измеряется и оплачивается.
- **Live migration, snapshots, high availability.**

IaaS продаёт VM напрямую, а PaaS и FaaS работают поверх виртуализированной инфраструктуры. Virtualization — это технология, а cloud — сервисная модель на её основе; и именно в cloud security risks виртуализации важнее всего.

### 36. Two risks of live migration

1. **Data exposure in transit (confidentiality/integrity)** — память VM, включая пароли, ключи и данные сессий, передаётся по сети. Если канал не зашифрован и не аутентифицирован, MitM может прочитать или изменить её или подсунуть вредоносную VM.
2. **Unauthorised / malicious migration and availability issues** — атакующий, получивший доступ к интерфейсу миграции, может перенести VM на скомпрометированный host или завалить hosts миграциями (DoS). Неудачная миграция или долгий downtime ведут к потере данных или отказу сервиса. Кроме того, security policies (firewall rules, access controls) могут не переехать вместе с VM.

> **По слайдам:** challenges live migration — **network connectivity** (VM должна сохранить IP и соединения), **memory-state synchronization** (память меняется во время копирования) и **performance degradation**. Отвечай сначала ими, а security risks выше — как дополнение.

### 37. Microkernel vs monolithic hypervisors and attacks

**Нет, в той же степени — нельзя.** Microkernel-based hypervisor (например, Hyper-V, Xen) держит в самом привилегированном слое минимум кода (scheduling, memory, IPC), а drivers и management работают в отдельных, менее привилегированных partitions. Маленький Trusted Computing Base → маленькая attack surface, а взломанный driver остаётся изолированным. Monolithic hypervisor (например, ESXi, KVM) держит drivers и многие services внутри себя: больше кода → больше багов → больше attack surface, и взлом одного компонента (например, device driver) даёт контроль над всем hypervisor и всеми VM. Monolithic выигрывает в производительности, но не в снижении рисков.

### 38. How virtualization addresses the CIA triad

- **Confidentiality** — сильная isolation между VM: отдельные address spaces (через EPT/shadow tables) и отдельные virtual devices; один tenant не может прочитать память или диск другого; VM images можно шифровать.
- **Integrity** — snapshots и checkpoints позволяют откатиться к known-good state; hypervisor контролирует все privileged operations; VM introspection обнаруживает вмешательство (tampering); immutable images.
- **Availability** — live migration (VM уводят с отказывающего host), high-availability clustering, быстрое восстановление из snapshots/backups; resource limits не дают одной VM отнять ресурсы у других.

(Оговорка: hypervisor становится single point of failure — hyperjacking, VM escape.)

### 39. High confidentiality, low integrity and availability — dominant risk

Главный риск — **data corruption / tampering и service outage**. Данные надёжно скрыты, но их можно незаметно изменить (low integrity) → решения принимаются на основе неверных данных; кроме того, данные могут оказаться недоступны, когда нужны (DoS, сбои, нет backups). Из двух рисков опаснее обычно integrity: владелец продолжает пользоваться испорченными данными, считая их верными. Секретные, но неправильные данные бесполезны. С точки зрения бизнеса система «secure but unusable/unreliable».

> **По слайдам** (Chapter VII, slide 10): H/L/L = *"secret data, but corrupted and unreachable; silent failure."* Ключевое слово — **silent failure**: ничего не утекает, поэтому тревогу никто не поднимает.

### 40. High confidentiality, integrity and availability — dominant risk

Ни одна из слабостей CIA не преобладает; остаются такие риски:

- **Over-trust / insider and human risk** — social engineering, взломанные аккаунты авторизованных пользователей, злоупотребления инсайдеров обходят технические меры защиты.
- **Complexity and cost** — сильная защита всех трёх pillars дорогая и сложная; сложность порождает misconfiguration и конфликты между pillars (жёсткая confidentiality может снижать availability/usability).
- **Unknown / zero-day threats** — на 100% не защищена ни одна система.

Итог: главный риск — человеческий фактор / insider threat и misconfiguration, плюс самоуспокоенность.

> **По слайдам:** H/H/H = *"balanced resilience; high cost/complexity."* Главный «риск» — цена и сложность защиты.

### 41. Authorization addresses confidentiality?

**В основном да, но не только.** Authorization (access control) решает, кто что может делать: запрет на неавторизованное чтение защищает confidentiality. Но те же права управляют и write/modify/delete, то есть защищают integrity, а ограничения на то, кто может останавливать или использовать сервисы, поддерживают availability. Значит, authorization прежде всего, но не только про confidentiality. (И работает она только после authentication: сначала нужно знать, кто ты.)

### 42. Salting and hashing

- **Hashing:** система хранит не пароль, а `H(password)` — результат one-way function (лучше медленной: bcrypt, scrypt, Argon2, PBKDF2); plaintext не хранится никогда. При login введённый пароль хэшируют и сравнивают hashes. Если база утечёт, атакующий получит hashes, а не пароли.
- **Problem:** одинаковые пароли дают одинаковые hashes, поэтому атакующие используют заранее вычисленные rainbow tables и dictionary attacks.
- **Salting:** каждому пользователю генерируют уникальный случайный salt и хранят `H(salt || password)` вместе с salt. Одинаковые пароли дают разные hashes, rainbow tables становятся бесполезны, и каждый пароль приходится взламывать отдельно.
- (Дополнительно — **pepper**: секрет, который хранится вне базы данных.)

### 43. Complementarity of the three authentication methods

Три фактора:

1. **Something you know** — password, PIN. Дёшево и просто, но пароль можно угадать, выманить через phishing или получить из утечки.
2. **Something you have** — OTP на телефоне, smart card, security key. Удалённо украсть трудно, но можно потерять или украсть физически.
3. **Something you are** — biometrics (отпечаток пальца, лицо). Всегда с тобой и его трудно передать, но при утечке его не сменишь, и бывают false matches.

Каждый фактор закрывает слабости других: украденный пароль бесполезен без токена, украденный токен — без PIN/biometrics, а biometrics привязывает вход к конкретному человеку. С MFA атакующему нужно одновременно обойти несколько независимых механизмов.

> **По слайдам:** три метода — **Password-based → MFA → SSO**. Password — базовый уровень; MFA делает так, что одного украденного пароля мало; SSO даёт один сильный login для многих систем (OIDC поверх OAuth 2.0) и убирает password fatigue, но становится single point of failure — поэтому его защищают через MFA.

### 44. RBAC vs ABAC

- **RBAC (Role-Based Access Control)** — permissions назначаются roles (admin, teacher, student), а пользователям выдаются roles. Вопрос при доступе: «есть ли у роли пользователя это permission?». Просто и легко проверять (audit), но грубо: для тонких правил ролей становится слишком много («role explosion»).
- **ABAC (Attribute-Based Access Control)** — решение принимает policy на основе attributes пользователя (department, clearance), ресурса (owner, sensitivity), действия и окружения (time, location, device). Пример: *"doctors may read records of their own patients during working hours from the hospital network"*. Гибко, учитывает контекст (context-aware), но сложно спроектировать и проверить.

### 45. Shared security responsibility in the cloud

Безопасность делится между cloud provider и customer: **provider защищает сам cloud** (физические data centres, hardware, network, hypervisor), а **customer — то, что он туда размещает** (data, identities/access, configuration, applications). Граница зависит от service model:

- **IaaS** — customer отвечает за OS, patches, middleware, apps, data, настройки firewall.
- **PaaS** — OS и runtime берёт на себя provider; за customer — apps, data, access.
- **SaaS/FaaS** — provider управляет почти всем; за customer остаются data, user access и configuration.

Логика простая: кто управляет слоем, тот за него и отвечает. За свои данные и identities customer отвечает всегда. Большинство утечек в cloud происходит из-за misconfiguration на стороне клиента.

### 46. Three similarities: IaaS, PaaS, FaaS

1. **Cloud delivery on virtualized infrastructure** — все три работают на общих виртуализированных data centres провайдера (multi-tenancy).
2. **On-demand, elastic, pay-as-you-go** — ресурсы берутся через self-service и оплачиваются по факту использования; покупать hardware заранее не нужно.
3. **Shared responsibility model** — безопасность делится между provider и customer; за свои данные и access control customer отвечает всегда.

### 47. Three differences

| | IaaS | PaaS | FaaS (serverless) |
|---|---|---|---|
| **What you get / manage** | VMs, storage, network; вы управляете OS, runtime, apps | Платформа/runtime; вы управляете только app и data | Отдельные functions; вы управляете только кодом |
| **Control vs convenience** | Максимум control и админ-работы | Средне | Минимум control и админ-работы |
| **Scaling & billing** | Scaling настраиваете сами; платите за время работы VM | Autoscaling делает платформа; платите за app instances | Event-driven, автоматически scales to zero; платите за invocation/execution time |
| **Example** | AWS EC2 | Heroku, Google App Engine | AWS Lambda |

### 48. Buffer in journaling vs caching

- **Journaling buffer (log):** изменения сначала записываются в journal (область лога на диске) и только потом применяются к file system. **Цель:** reliability / crash consistency — после сбоя journal проигрывают заново или отбрасывают и получают согласованное состояние. Хранит pending changes и обязательно должен попасть на persistent storage.
- **Cache buffer (buffer cache / page cache):** хранит в RAM копии часто используемых disk blocks. **Цель:** performance — реже обращаться к медленному диску; запись можно отложить (write-back). Хранит копии данных, это volatile память, при сбое её содержимое теряется.
- **Коротко:** journaling buffer = надёжность (durability, consistency); cache buffer = скорость.

### 49. Acronyms

| Acronym | Значение |
|---|---|
| DDoS | Distributed Denial of Service — множество взломанных машин заваливают цель запросами, и она становится недоступной |
| MitM | Man-in-the-Middle — атакующий незаметно перехватывает и/или изменяет связь между двумя сторонами |
| SSO | Single Sign-On — один login даёт доступ к нескольким системам |
| VMs | Virtual Machines — программная эмуляция целого компьютера со своей ОС, работающая на hypervisor |
| EPT | Extended Page Tables — аппаратный nested paging у Intel (GPA → HPA) |
| NPT | Nested Page Tables — аналог EPT у AMD (ещё называется RVI) |
| IPC | Inter-Process Communication — механизмы обмена данными между процессами (pipes, shared memory, message queues, sockets) |
| Mutex | Mutual Exclusion — lock, который пускает в critical section только один thread |
| CRUD | Create, Read, Update, Delete — базовые операции с данными |
| VFS | Virtual File System — abstraction layer в kernel поверх разных file systems |
| FAT | File Allocation Table — простая file system (FAT12/16/32, exFAT), где таблица связывает clusters файла в цепочку |
| NTFS | New Technology File System — journaling file system Windows с ACLs и MFT |
| APFS | Apple File System — file system macOS/iOS с copy-on-write, snapshots, encryption |
| HDFS | Hadoop Distributed File System — распределённая FS: большие файлы хранятся блоками с репликами по всему кластеру |
| RAID | Redundant Array of Independent (Inexpensive) Disks — объединение дисков ради надёжности и/или скорости (RAID 0, 1, 5, 6, 10) |

### 50. Surprise question

Заранее неизвестен — повторите все темы выше.
