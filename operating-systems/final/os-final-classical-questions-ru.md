# FINAL PRACTICE: ПИСЬМЕННЫЕ ВОПРОСЫ

**Operating Systems and System Programming** · Chapters IV–VII + labs, и краткий повтор I–III

> **Как пользоваться**
>
> Сначала напишите ответ на бумаге, потом читайте образцовый. Образцовые ответы — в **Part 2**, под теми же номерами. Вопросы со ★ требуют рассуждения или расчёта, а не просто определения. Всё взято из слайдов и labs курса; добавленное сверх того помечено *(added)*.

## Part 1: Вопросы

### Chapter IV: Files and directories

**1.** Дайте определение file system. Как выглядело бы storage device без неё?

**2.** Перечислите шесть file attributes и объясните каждый одной строкой. Где ОС хранит эту metadata?

**3.** Перечислите шесть file operations. Чем *opening* файла отличается от *seeking* в нём?

**4.** Сравните sequential, direct и indexed access. Приведите типичное применение каждого.

**5.** Что такое directory? Назовите её назначение и пять операций.

**6.** Опишите пять logical directory structures, по одному advantage и disadvantage каждой.

**7.** ★ Почему two-level directory structure предотвращает name collisions между пользователями и чего она всё ещё не позволяет?

**8.** ★ Почему general-graph directory нужна garbage collection, а acyclic-graph directory — нет?

**9.** ★ С помощью hash function со слайда (сумма номеров букв, mod 10) вычислите slots для "Alice", "Bob" и "Dave". Что произойдёт при добавлении "Alicia" и как это решить?

**10.** Что такое load factor у hash table и как он влияет на производительность?

**11.** ★ Сравните linear list, hash table и balanced tree для directory implementation (стоимость поиска, ordering, scalability). Для 1 000 000 файлов: сколько проверок нужно linear list в худшем случае и сколько balanced tree?

**12.** Объясните pathname resolution для `/home/user/file.txt`.

### Chapter IV: File system internals

**13.** Перечислите пять objectives file system.

**14.** Опишите слои file system. Какие слои есть всегда, а какие зависят от ОС?

**15.** Что такое Virtual File System (VFS) и чем она полезна?

**16.** Классифицируйте и кратко опишите: FAT, NTFS, ext4, APFS, NFS, HDFS, procfs, tmpfs.

**17.** ★ Сравните contiguous, linked и indexed allocation. Что выбрать для файла с частым random access и почему?

**18.** ★ Объясните метод bit-vector (bitmap) для free-space management. Для bitmap `1 1 0 0 1 0 1 1` — какие блоки свободны?

**19.** Что такое journaling и как он защищает file system от сбоев?

**20.** Объясните buffer cache и read-ahead.

**21.** ★ Сравните RAID 0, RAID 1 и RAID 5. Что выбрать, если (a) важна только скорость, (b) данные должны пережить отказ диска за счёт полной копии?

**22.** Объясните разницу между file system и directory structure.

**23.** ★ Что в week 9 lab делает каждое из: `rglob("*")`, `p.stat().st_size`, `p.stat().st_mtime`, `p.suffix`, пропуск имён, начинающихся с `~$`? Как lab связана с Chapter IV?

### Chapter V: Concurrency

**24.** Дайте определение concurrency. Как она достигается на single-core CPU и что меняется на multicore CPU?

**25.** ★ Time-slicing называют *policy*, а context switching — *mechanism*. Объясните разницу.

**26.** ★ В чём trade-off при выборе размера time quantum?

**27.** ★ Для каждого перехода скажите, происходит ли context switch и почему: New → Ready, Ready → Running, Running → Waiting, Waiting → Ready, Running → Terminated.

**28.** Чем scheduler отличается от dispatcher?

**29.** Назовите четыре причины, почему важна concurrency. Почему на слайде сказано, что она не всегда «упрощает» дизайн?

**30.** Что такое thread? Сравните user-level и kernel-level threads.

**31.** ★ Сравните модели Many-to-One, One-to-One и Many-to-Many. Почему Many-to-One не даёт настоящего parallelism?

**32.** ★ Два threads по 1 000 000 раз выполняют `counter++`. Результат меньше 2 000 000 и меняется при каждом запуске. Объясните точно почему, назовите проблему и предложите исправление.

**33.** Что такое critical section? Назовите три требования к правильному решению critical section.

**34.** Дайте определение deadlock и назовите четыре условия Coffman.

**35.** ★ Объясните, как предотвратить deadlock, нарушив hold-and-wait и circular wait. Почему достаточно нарушить одно условие?

**36.** ★ Различите deadlock, starvation и livelock: thread state, длительность и пример или исправление для каждого.

**37.** Сравните mutex, semaphore и condition variable на примерах с принтерами.

**38.** ★ Почему mutex не может выразить «не более 3 заданий одновременно»? Что может?

**39.** Что такое producer-consumer problem? Что такое buffer?

**40.** Дайте определение IPC. Сравните pipes, shared memory и sockets.

**41.** ★ Shared memory — самый быстрый IPC. Почему и в чём его опасность?

**42.** ★ Объясните "Parallelism ⊆ Concurrency" с примером каждого.

### Chapter VI: Virtualization

**43.** Дайте определение virtualization и назовите четыре преимущества.

**44.** Опишите пять types of virtualization с примером каждого.

**45.** Дайте определения VM, hypervisor, guest OS и host machine.

**46.** ★ Сравните hypervisors Type 1 и Type 2. К какому типу относится VMware Workstation из нашей lab?

**47.** ★ Сравните full virtualization (binary translation), paravirtualization и hardware-assisted virtualization: изменён ли guest и как обрабатываются privileged instructions? Используйте аналогии со слайда «гость в доме».

**48.** Что такое vCPU scheduling? Объясните на аналогии с кухней.

**49.** ★ Объясните два уровня отображения в memory virtualization. Что такое shadow page table и чем её заменяют EPT/NPT?

**50.** Что такое I/O virtualization и зачем она нужна?

**51.** ★ Сравните virtual machines и containers по isolation, performance, boot time, использованию ресурсов и use case. Почему containers стартуют быстрее?

**52.** Что делают Docker и Kubernetes? Дайте определения pod, node, service и controller.

**53.** ★ Сравните IaaS, PaaS и serverless/FaaS: кто чем управляет, с примером каждого.

**54.** Что такое live VM migration и как она связана с load balancing? Назовите use cases и challenges.

**55.** Объясните dynamic resource allocation: auto-scaling, overcommitment и elastic load balancing.

**56.** ★ Объясните VM escape, side-channel attacks и hypervisor vulnerabilities. Какая mitigation подходит для каждой?

**57.** ★ Что в VMware lab происходит при запуске VM без ОС? Что делает snapshot?

### Chapter VII: Security basics

**58.** Дайте определение security. Объясните CIA triad, вопрос, на который отвечает каждый pillar, и по одному механизму ОС для каждого.

**59.** ★ Триада допускает 8 комбинаций high/low. Почему 8? Опишите два крайних случая.

**60.** Перечислите шесть угроз, связанных с ОС, и скажите, какому pillar (или pillars) CIA каждая вредит в первую очередь. Почему privilege escalation — худшая?

**61.** ★ Различите authentication и authorization с примером каждого.

**62.** Как усиливают системы паролей? Объясните salting и hashing.

**63.** Что такое MFA? Почему «password + PIN» — не настоящая MFA *(added reasoning)*?

**64.** ★ Объясните SSO. Как связаны OpenID Connect и OAuth 2.0?

**65.** ★ Сравните DAC, MAC, RBAC и ABAC с примером каждого. Что такое reference monitor?

**66.** Назовите пять инструментов security и что каждый делает. Чем IDS отличается от IPS?

**67.** Объясните shared responsibility model, VM isolation и container security.

**68.** Перечислите пять best practices для пользователей и администраторов.

**69.** ★ (Вопрос для обсуждения со слайда) Больнице нужен мгновенный доступ к картам пациентов в экстренных случаях, даже offline, но данные очень чувствительны. Как сбалансировать confidentiality и availability?

**70.** ★ (Вопрос для обсуждения со слайда) Делают ли строгие технические меры (MFA, password managers) обучение security awareness менее или более важным?

### Повторение: Chapters I–III

**71.** Что такое operating system? Назовите пять ролей и три основных компонента.

**72.** Сравните monolithic kernel и microkernel.

**73.** Дайте определения process и thread. Почему thread называют lightweight process?

**74.** Что такое zombie process? Чем он отличается от orphan?

**75.** ★ Сравните internal и external fragmentation. Какую из них решает paging?

**76.** ★ Page size 1024 байта, logical address 2100, page 2 лежит в frame 7. Вычислите physical address.

**77.** ★ Reference string 1, 2, 3, 1, 4, 1, 2 при 3 frames: посчитайте page faults для FIFO и LRU.

## Part 2: Образцовые ответы

### Chapter IV: Files and directories

**1.** **File system** — это методы и структуры данных, с помощью которых ОС **управляет тем, как данные хранятся и извлекаются** на storage. Без неё данные на диске были бы **одним большим блоком**, и нельзя было бы понять, где кончается один кусок и начинается другой: ни имён, ни границ, ни защиты.

**2.** **Name** (имя, читаемое человеком), **Type** (вид данных, например .txt/.jpg/.exe), **Location** (pointer на место хранения), **Size** (текущий размер), **Protection** (информация о доступе), **Time/Date** (время создания, изменения, доступа). ОС хранит их в структурах metadata отдельно от данных: **inodes** (Unix/Linux), **MFT** (NTFS) или file control blocks.

**3.** Creation, writing, reading, deleting, opening/closing, seeking. **Opening** готовит файл к доступу (загружает metadata, выделяет ресурсы); closing освобождает их. **Seeking** перемещает **file pointer** в нужную позицию уже открытого файла, ничего не читая и не записывая.

**4.** **Sequential:** данные читаются по порядку от начала до конца (text files, логи). **Direct:** любой блок доступен сразу по номеру (databases). **Indexed:** index отображает ключи на блоки; ищем в index, потом прыгаем к блоку (большие файлы с частым random access). Sequential самый простой; direct самый быстрый при random access; indexed платит за index, зато ускоряет поиск по ключу.

**5.** **Directory** — это **особый тип файла** для организации и управления другими файлами и directories. Назначение: организовать файлы в **иерархию** и дать **grouping, searching и access control**. Операции: **create, delete** (обычно только пустую), **list**, **rename, traverse**.

**6.**

| Structure | Advantage | Disadvantage |
|---|---|---|
| Single-level (все файлы в одной directory) | Самая простая | Name collisions; медленный поиск; нет группировки |
| Two-level (MFD → один UFD на пользователя) | Одно имя у разных пользователей; приватность | Нет sharing; нет subdirectories |
| Tree (иерархия subdirectories) | Масштабируется; удобные поиск и сортировка | Трудно делиться между пользователями; глубокие деревья усложняют поиск |
| Acyclic graph (sharing через links, без cycles) | Файлы общие; изменения видны всем | Сложность; при удалении надо убрать все ссылки |
| General graph (cycles разрешены) | Самая гибкая | Самая дорогая; нужна garbage collection |

**7.** У каждого пользователя свой **User File Directory (UFD)**, а **Master File Directory (MFD)** указывает на UFD каждого. Имя должно быть уникальным только **внутри одного UFD**, поэтому у двух пользователей может быть `report.txt`. Всё ещё **нельзя** делать **sharing** файлов между пользователями или создавать **subdirectories**, и пользователь не может группировать свои файлы.

**8.** В **acyclic graph** links не образуют петель, поэтому система может вести **reference count** для каждого файла и удалять его, когда счётчик станет 0. В **general graph** directory может ссылаться на предка, образуя cycle. Cycle, до которого уже никто не дотянется, всё равно имеет ненулевые счётчики (члены указывают друг на друга), и подсчёт никогда его не освободит. **Garbage collection** должна обойти от root, пометить достижимое и вернуть остальное. Cycles ещё грозят **бесконечными циклами** при обходе.

**9.** Alice = A1 + l12 + i9 + c3 + e5 = **30** → 30 mod 10 = **slot 0**. Bob = 2 + 15 + 2 = **19** → **slot 9**. Dave = 4 + 1 + 22 + 5 = **32** → **slot 2**. "Alicia" тоже попадает в **slot 0**: это **collision**. Решения: **chaining** (slot 0 держит маленький список с обоими именами) или **open addressing** (искать следующий свободный slot, например slot 1). *(Проверка: Alicia = 1+12+9+3+9+1 = 35 → slot 5 по этой функции; слайд использует её как пример collision. На экзамене следуйте слайду: оба идут в slot 0.)*

**10.** **Load factor = число items ÷ число slots.** Низкий → мало collisions → близко к **O(1)**. Высокий → много collisions → производительность приближается к **O(n)**. Когда слишком высокий, таблица делает **resize** (массив больше) и **rehash** всех записей.

**11.**

| | Linear list | Hash table | Balanced tree |
|---|---|---|---|
| Search | O(n) | O(1) average | O(log n) |
| Ordered? | В порядке вставки | No | Yes (sorted) |
| Scales? | No | Yes | Yes |

Для 1 000 000 файлов: linear list — до **1 000 000 проверок**; balanced tree — около **20 проверок** (2²⁰ ≈ 1 000 000).

**12.** ОС начинает с **root directory `/`**, находит `home` среди записей root, затем `user` внутри `home`, затем **`file.txt`** в записях directory `user`. Каждый шаг — поиск в directory, поэтому directory implementation (list, hash, tree) определяет скорость разрешения пути.

### Chapter IV: File system internals

**13.** **Storage management** (выделять/освобождать место, не допускать fragmentation), **data organization** (иерархия directories), **access control** (permissions), **data integrity** (согласованность, например journaling), **performance optimization** (caching, indexing, эффективное выделение).

**14.** User application (запрашивает операции) → **logical file system** (metadata, имена, directories, permissions; ext4, NTFS, APFS) → **VFS** (один interface поверх многих file systems) → **physical file system** (хранит data blocks) → **partitions** (разделы устройства). **Всегда есть:** user application, logical FS, physical FS. **Зависят от ОС:** VFS (часть kernel; в Linux, macOS, Android; в простых embedded systems часто нет) и partitions (необязательны; FS может занимать весь диск).

**15.** **VFS** — это **middleware-слой в kernel**, позволяющий ОС поддерживать **несколько file systems (ext4, FAT32, NTFS) через один общий interface**. Приложения вызывают одни и те же `open`/`read`/`write`, какая бы file system ни лежала ниже, — например при чтении FAT32-флешки в Linux.

**16.** **Disk-based:** **FAT** (простая, старые Windows, file allocation table отслеживает блоки), **NTFS** (journaling, encryption, большие файлы, Master File Table), **ext4** (default в Linux, journaling, extents), **APFS** (новая FS Apple для Mac и iOS; HFS — старая). **Network/distributed:** **NFS** (удалённый доступ к файлам по сети), **HDFS** (big data по кластерам). **Special-purpose:** **procfs** (`/proc`, виртуальная FS с информацией о процессах и системе), **tmpfs** (файлы в **RAM**: быстро, но volatile).

**17.**

| | Contiguous | Linked | Indexed |
|---|---|---|---|
| Как | Идущие подряд блоки | Каждый блок указывает на следующий | Index block перечисляет все блоки |
| + | Быстрый sequential и random access | Нет external fragmentation; файлы растут | Эффективный random access; большие файлы |
| − | External fragmentation; трудно расти | Плохой random access | Overhead на index |

Для частого random access в файле, который может расти: **indexed**, потому что любой блок находится за одно обращение к index, без обхода цепочки (linked) и без нужды в одной непрерывной свободной области (contiguous). (Contiguous тоже быстр, если файл никогда не растёт.)

**18.** Каждый disk block — один bit: **0 = free, 1 = allocated**. Bitmap `1 1 0 0 1 0 1 1` (блоки 0–7): свободны **2, 3 и 5**. Компактно и эффективно для малого и среднего storage; чтобы найти свободный блок, ищут 0.

**19.** **Journaling (write-ahead logging)** сначала записывает планируемые изменения в **log**, затем применяет их к диску. Если система упадёт посреди обновления, при перезапуске ОС повторит или отбросит записанные изменения, и file system останется **согласованной**, а не наполовину обновлённой. Используется в **NTFS, ext3/ext4**. Защищает **integrity**.

**20.** **Buffer cache:** держит **часто используемые disk blocks в RAM**, чтобы повторные чтения не шли на медленный диск. **Read-ahead:** при последовательном чтении ОС **заранее подгружает следующие блоки** до запроса.

**21.** **RAID 0 (striping):** данные делятся между дисками; самый быстрый, **без redundancy** (один диск отказал → данные потеряны). **RAID 1 (mirroring):** одинаковые копии; переживает отказ диска; стоит вдвое больше места. **RAID 5 (parity):** distributed parity позволяет восстановить потерянные данные; fault tolerance с меньшим overhead, чем mirroring. (a) **RAID 0**; (b) **RAID 1**.

**22.** **File system** — вся система хранения и управления файлами: metadata, block allocation, inodes, journaling, access control (inode table, superblock, data blocks, FAT), в основном за кулисами. **Directory structure** — иерархическая схема папок и файлов (root `/`, `/home/christian/docs`), которую пользователь видит и по которой ходит. Directory structure — **часть** file system: user-friendly interface поверх engine.

**23.** `rglob("*")` **рекурсивно** обходит directory tree (traversal). `stat().st_size` читает атрибут **size**; `st_mtime` — время **последнего изменения**. `p.suffix` даёт расширение, то есть **type**. Имена, начинающиеся с `~$`, — это **lock files** Office, их пропускают, чтобы не считать документами. Lab применяет Chapter IV на практике: **attributes** (size, time, type, location), **directory traversal** и запрос metadata у file system.

### Chapter V: Concurrency

**24.** **Concurrency** — это способность **продвигать несколько задач в пересекающиеся периоды времени**, **чередуя** их (interleaving), так что каждая движется, не дожидаясь окончания других. На **single core** это делается через **time-slicing и context switching**: в каждый момент выполняется только один instruction stream. На **multicore CPU** задачи могут выполняться и **по-настоящему параллельно**, по одной на core.

**25.** **Time-slicing** — это **policy**: правило о том, **сколько** получает каждая задача (quantum) до preemption. **Context switching** — это **mechanism**: **как** происходит замена (сохранить state работающей, восстановить следующей). Policy scheduler-а решает; context switch исполняет.

**26.** **Слишком маленький** quantum → много context switches → большой **overhead** (время уходит на сохранение/восстановление state и эффекты cache вместо полезной работы). **Слишком большой** → каждая задача долго работает, пока другие ждут → плохая **responsiveness**.

**27.** New → Ready: **no** (ничего не выполнялось, state нет). Ready → Running: **yes**, state приходящей задачи **восстанавливается**. Running → Waiting: **yes**, state **сохраняется**, core переключается. Waiting → Ready: **no**, задачу просто переносят в run queue (учёт); переключение будет позже, на Ready → Running. Running → Terminated: **последнее сохранение** без восстановления; core освобождается, и включается другая задача.

**28.** **Scheduler** — компонент ОС, который **решает**, какая готовая задача и когда выполняется на core (policy). **Dispatcher** **выполняет** context switch, реализующий решение (mechanism).

**29.** **Resource sharing** (CPU, memory, I/O делятся через interleaving), **responsiveness** (UI работает, пока идут фоновые задачи), **utilization / latency hiding** (считать, пока другая задача ждёт I/O; настоящий throughput на multicore), **modularity** (concurrent задачи легче структурировать). Не всегда упрощает дизайн, потому что добавляет **сложность synchronization**: race conditions, deadlocks, livelocks.

**30.** **Thread** — это **легковесная единица выполнения внутри процесса**, разделяющая память и ресурсы с другими threads этого процесса.

| | User-level | Kernel-level |
|---|---|---|
| Управляется | Библиотекой в user space | OS kernel |
| Scheduling | ОС не знает | ОС планирует каждый thread |
| Blocking | Один блокируется → **блокируется весь процесс** | Остальные продолжают |
| Speed | Быстрее переключение | Медленнее (участвует kernel) |

**31.** **Many-to-One:** много user threads на **одном** kernel thread. Дёшево и переносимо, но один blocking call блокирует всех, и **нет parallelism**, потому что kernel видит только один планируемый thread, который может занять лишь **один core** за раз. **One-to-One:** у каждого user thread свой kernel thread: настоящий parallelism, но больше overhead на thread. **Many-to-Many (M:N):** runtime мультиплексирует M user threads на пул из N kernel threads: дешёвое переключение **и** настоящий parallelism ценой сложного двухуровневого scheduling.

**32.** `counter++` не atomic: это **read → modify → write**. Возможное чередование: thread A читает 5, thread B читает 5, A пишет 6, B пишет 6 — два increment дали +1, и **одно обновление потеряно**. Сколько обновлений потеряется, зависит от времени планирования, поэтому результат **занижен и разный при каждом запуске**. Это **race condition** (lost update), возможна даже на одном core. **Fix:** сделать increment **critical section** под защитой **mutex** (lock → `counter++` → unlock) или использовать atomic increment *(added)*.

**33.** **Critical section** — часть кода thread, **обращающаяся к shared resource**, которую одновременно может выполнять **не более одного thread**. Требования: **Mutual exclusion** (внутри не более одного); **Progress** (если внутри никого и кто-то хочет войти, кого-то надо выбрать без бесконечной отсрочки); **Bounded waiting** (есть предел, сколько раз другие войдут раньше ожидающего: no starvation).

**34.** **Deadlock:** два и более threads **навсегда заблокированы**, каждый ждёт ресурс другого; никто не может продолжить и не отпустит (state: Waiting). Условия Coffman: **Mutual exclusion** (неразделяемый ресурс), **Hold and wait** (держит и ждёт ещё), **No preemption** (ресурс освобождается только добровольно), **Circular wait** (T1 → T2 → … → Tn → T1). Должны выполняться **все четыре** сразу.

**35.** Для deadlock нужны **все четыре** условия, поэтому устранение **любого одного** делает его невозможным. **Hold and wait:** thread должен **захватывать все ресурсы сразу** (или не держать ни одного, пока просит), тогда он не держит ресурс во время ожидания. **Circular wait:** ввести **глобальный порядок ресурсов** (например, всегда lock A раньше B); все запрашивают по возрастанию, и цикл не может образоваться.

**36.**

| | Deadlock | Starvation | Livelock |
|---|---|---|---|
| State | Заблокирован в **Waiting** | **Ready**, но не получает CPU | Между **Ready и Running**, занят |
| Duration | **Постоянно** | Неопределённо долго, не навсегда | Может длиться долго |
| Cause | Все 4 условия Coffman | Несправедливая policy (низкий priority вечно обходят) | Действия отменяют друг друга |
| Example / fix | Два threads держат по lock и хотят чужой → resource ordering | Низкоприоритетный thread при priority scheduling → **aging**, FIFO fairness | Два человека уступают друг другу в коридоре; threads отступают синхронно → random back-off *(added)* |

**37.**

| | Mutex | Semaphore | Condition variable |
|---|---|---|---|
| Что это | Бинарный lock, один владелец | Счётчик с wait/signal, N permits | Спать, пока условие не станет true |
| Ownership | Да: разблокирует владелец | Нет: signal может любой | Используется вместе с mutex |
| Пример с принтером | **Один принтер**: печатает только один thread | **3 принтера**: не более 3 заданий; 4-е ждёт | Print thread **спит, пока в очереди не появится задание** |
| Risk | Deadlock, priority inversion | Неверное использование, starvation | Lost/spurious wakeups (перепроверять в цикле) |

**38.** Mutex **бинарный**: либо свободен, либо занят одним thread, поэтому выражает «1 одновременно», но не «до 3». **Counting semaphore** с начальным значением **3** может: каждое задание делает `wait` (count − 1), а 4-е видит 0 и блокируется, пока кто-то не сделает `signal` (count + 1).

**39.** Thread-**producer** создаёт элементы и кладёт их в общий **buffer**; **consumer** забирает и обрабатывает. **Buffer** — временное хранилище между производством и потреблением, чтобы сторонам **не нужно было идти строго в ногу**. Synchronization нужна, чтобы consumer ждал при пустом buffer, producer — при полном, и они не портили buffer (semaphores или condition variables плюс mutex).

**40.** **IPC** = приёмы ОС, позволяющие **отдельным процессам с изолированными address spaces** общаться, синхронизироваться и обмениваться данными. **Pipes:** однонаправленный byte stream между родственными (parent-child) процессами; самый простой. **Shared memory:** процессы отображают один участок памяти; самый быстрый, но нужна отдельная synchronization. **Sockets:** двунаправленные, локально или по сети; основа client-server; самые универсальные, но медленнее shared memory.

**41.** Самый быстрый, потому что данные **не копируются**: после настройки процессы читают и пишут одну физическую память напрямую, без вызова kernel на каждое сообщение. Опасность: одновременный доступ к общей области создаёт **race conditions**, поэтому нужен явный механизм synchronization, например **semaphore**. Message passing безопаснее, но копирует данные.

**42.** **Concurrency** = задачи в процессе в пересекающиеся периоды времени (структурное свойство; возможно на одном core через interleaving), например multitasking на single-core CPU с time-slicing. **Parallelism** = задачи выполняются **в один и тот же момент** на нескольких cores (физическое), например обработка данных, разделённая по multicore CPU. Всякое параллельное выполнение — тоже concurrent, а чередование на одном core concurrent, но не parallel, поэтому **parallelism — подмножество** с более строгим требованием одновременности.

### Chapter VI: Virtualization

**43.** **Virtualization** создаёт **виртуальную версию** чего-либо (hardware platform, OS, storage, network), чтобы **несколько сред независимо работали на одной физической системе**. Преимущества: **resource efficiency** (много VM на host → меньше затрат на hardware), **isolation** (security и fault tolerance), **portability** (переносить VM между hosts с минимальным downtime), **testing and development** (безопасные эксперименты).

**44.** **Hardware (full):** абстрагирует hardware для нескольких ОС (Windows + Linux на одном сервере; VMware, KVM). **OS-level:** несколько изолированных user-space instances на **одном kernel** (containers). **Application:** приложения работают изолированно (виртуальные приложения на enterprise desktops). **Storage:** объединяет физический storage в логические единицы (SAN, NAS). **Network:** делит физическую сеть на логические сегменты (VLANs, SDN).

**45.** **VM:** программное представление физического компьютера со своими виртуальными CPU, memory, storage и network. **Hypervisor (VMM):** программный слой, управляющий VM и выделяющий им физические ресурсы. **Guest OS:** ОС внутри VM. **Host machine:** физический компьютер, дающий ресурсы.

**46.** **Type 1 (bare-metal)** работает **прямо на hardware**, guest OS — над ним: меньше overhead, используется в data centers *(examples added: VMware ESXi, Hyper-V, Xen)*. **Type 2 (hosted)** работает **как приложение поверх host OS**: удобнее для desktop, больше overhead. **VMware Workstation — это Type 2**: он запускался на нашей Windows/macOS.

**47.**

| | Guest modified? | Privileged instructions | Speed | Analogy |
|---|---|---|---|---|
| Full (binary translation) | **No**, guest не знает | **Hypervisor переписывает/перехватывает** | Медленнее | Гость ничего не подозревает; персонал молча пресекает всё запрещённое |
| Paravirtualization | **Yes**, guest знает | Guest просит через **hypercalls** | Быстро | Гость знает, что он гость, и просит разрешения |
| Hardware-assisted | No | **CPU сам перехватывает** (host mode / guest mode) | Быстро | Гость не в курсе, но в доме **датчики и автоматические замки** |

**48.** Когда **vCPUs больше, чем физических cores**, hypervisor **time-slices** их: каждый vCPU получает короткую очередь на физическом core, затем следующий, так что все VM продвигаются без выделенного core на каждую. Аналогия с кухней: несколько гостей делят несколько **плит**; **управляющий кухней (hypervisor scheduler)** решает, кто готовит следующим и сколько; очереди такие быстрые, что каждому кажется, будто плита своя.

**49.** Уровень 1 (**guest OS**): guest virtual → **guest physical** (обычный paging). Уровень 2 (**hypervisor**): guest physical → **host physical**. CPU нужно guest virtual → host physical, а таблица гостя доходит только до guest physical. **Shadow page table** — программная таблица у hypervisor, отображающая **guest virtual сразу в host physical за один шаг**. **EPT (Intel) / NPT (AMD)** делают второй уровень трансляции **в hardware**, и shadow tables не нужны.

**50.** **I/O virtualization** позволяет нескольким VM или containers **разделять физические I/O-устройства** (network cards, storage controllers, GPUs), сохраняя производительность, isolation и security. Нужна для **resource sharing** (много VM, мало устройств), **performance** (без узких мест), **isolation** (одна VM не мешает I/O другой), **flexibility** (динамически назначать и переназначать устройства).

**51.**

| | VMs | Containers |
|---|---|---|
| Isolation | Сильная (полная ОС) | Лёгкая (на уровне процессов) |
| Performance | Больше overhead | Near-native |
| Boot time | Секунды — минуты | Миллисекунды |
| Resources | Больше CPU, memory, disk | Лёгкие |
| Use case | Несколько ОС, legacy apps | Microservices, cloud-native |

Containers стартуют быстрее, потому что **разделяют kernel host-а**: запуск — это старт изолированного процесса, а не загрузка целой guest OS на виртуальном hardware.

**52.** **Docker** — open-source **платформа containerization**: упаковывает код, библиотеки и зависимости в переносимые containers, давая одинаковость на development, testing и production (быстрый deployment, более простой CI/CD, microservices). **Kubernetes** **orchestrates** containers по кластерам: deployment, scaling, управление. **Pod** = наименьшая единица развёртывания (один или несколько containers). **Node** = машина (VM или физическая), где работают pods. **Service** = открывает pods для трафика. **Controller** = поддерживает желаемое состояние (ReplicaSets, Deployments). Итог: high availability, auto-scaling, rolling updates и rollback.

**53.**

| | Управляет пользователь | Управляет provider | Example | Кому подходит |
|---|---|---|---|---|
| **IaaS** | OS, applications, data | Hardware + virtualization | Amazon EC2 | Sysadmins, DevOps (полный контроль) |
| **PaaS** | Логика приложения | OS, middleware, runtime | Google App Engine | Developers |
| **Serverless/FaaS** | Только functions | Всё; сам масштабирует; оплата за выполнение | AWS Lambda | Event-driven приложения |

От IaaS к FaaS пользователь управляет всё меньше, а provider — всё больше.

**54.** **Live migration** переносит **работающую VM** с одного физического host на другой с **минимальным или нулевым downtime** (например, **VMware vMotion** переносит memory, CPU state и network connections, пока VM работает). **Load balancing запускает migration:** при перегрузке host orchestrator переносит VM на менее занятые. Use cases: обслуживание hardware без прерывания, перераспределение нагрузки, энергоэффективные data centers. Challenges: сохранить network connectivity, синхронизировать memory state, избежать падения производительности.

**55.** Подстраивает CPU, memory и I/O для VM под спрос в реальном времени. **Auto-scaling** добавляет или убирает instances вслед за трафиком. **Overcommitment** выделяет **больше виртуальных ресурсов, чем есть физически**, считая, что не все VM используют свои одновременно. **Elastic load balancing** распределяет входящий трафик по instances. Итог: выше utilization, лучше отклик, ниже стоимость.

**56.** **VM escape:** вредоносный код в VM вырывается из изоляции на host или в другие VM через дыру в hypervisor → полная компрометация. **Side-channel attacks:** выведывают секреты соседних VM через общее hardware (CPU caches, timing), например **Spectre и Meltdown**. **Hypervisor vulnerabilities:** одна дыра затрагивает **все** VM → privilege escalation, кража данных, DoS. Mitigations: **hardware-enforced isolation** (защищает память VM, против side channels и escalation), **microkernel hypervisors** (минимум привилегированного кода → меньше attack surface против escape и багов hypervisor), **encrypted VMs** (данные конфиденциальны даже при компрометации host).

**57.** Без ОС VM **включается, и firmware пытается загрузиться** (EFI пробует disk, CD-ROM и network/PXE) — и **не может**: виртуальное hardware есть, а ОС для загрузки нет. Её можно просто выключить. **Snapshot** фиксирует state и настройки VM в определённый момент. После изменения RAM и **revert** возвращаются исходные настройки.

### Chapter VII: Security basics

**58.** **Security** = защита digital assets (data, software, hardware, networks) от **несанкционированного доступа, повреждения, нарушения работы или кражи**. **Confidentiality ("who")**: доступ только у авторизованных. ОС: file permissions, разделение user/kernel, process isolation, encryption. **Integrity ("what")**: данные точны и меняются только авторизованными источниками. ОС: write protection, journaling, checksums. **Availability ("when")**: системы доступны, когда нужны. ОС: scheduler priorities, resource limits, memory management.

**59.** Три pillar-а, каждый **high или low**: 2 × 2 × 2 = **8** комбинаций. Все low = **total compromise** (данные читают, меняют, нарушают, не восстановить). Все high = **balanced resilience** ценой высокой стоимости и сложности. Между ними один pillar приносят в жертву другому, например данные секретны, но испорчены и недоступны.

**60.** **Malware** (C, I и A: кража, порча, исчерпание ресурсов); **phishing** (initial access vector в обход authentication, в основном C); **DoS/DDoS** (A); **Man-in-the-Middle** (C и I); **insider threats** (все, изнутри доверенной границы); **privilege escalation** (все три). Privilege escalation — худшая, потому что доступ root/admin обходит все средства контроля ОС: **полная компрометация системы**.

**61.** **Authentication ("who")** проверяет личность пользователя или системы, например password + authenticator app при login. **Authorization ("what")** решает, что аутентифицированному пользователю можно делать, например ACL разрешает читать файл, но не удалять. Сначала authentication, затем authorization.

**62.** Пароли хранят **hashed** (one-way function, сам пароль не хранится) и **salted** (случайное значение для каждого пользователя добавляется перед hashing, поэтому одинаковые пароли дают разные hashes, а заранее вычисленные таблицы не работают). Это защищает от **offline cracking**. Против online **brute-force и dictionary attacks**: **account lockouts, rate limiting, complexity rules**.

**63.** **MFA** требует **двух или более независимых факторов** разных категорий: то, что вы **знаете** (password), **имеете** (token, smart card), **чем являетесь** (biometrics). Password + PIN — оба **"know"**, один фактор дважды; один раз украв знание, получают оба *(added reasoning)*.

**64.** **Single Sign-On** централизует authentication: **один набор credentials даёт доступ ко многим системам** (например, "Log in with Google"). **OAuth 2.0** — framework для **authorization** (выдача доступа). **OpenID Connect** построен **поверх OAuth 2.0** и добавляет **authentication** (проверку личности).

**65.**

| Model | Кто решает | Example |
|---|---|---|
| DAC | **Владелец** | Вы создаёте файл и выбираете, кто может read/write/execute |
| MAC | **Общесистемная policy** (kernel) | Даже owner не может расшарить файл, если policy запрещает |
| RBAC | **Roles** | Permissions выданы "HR Manager"; пользователи назначены в roles |
| ABAC | Комбинация **attributes** | Отдел + время суток + IP address |

**Reference monitor** — компонент kernel, проверяющий **каждый** запрос доступа по policy, каждый раз, когда процесс пытается использовать ресурс.

**66.** **Firewall** (пропускает/блокирует трафик по правилам), **antivirus/antimalware** (находит и удаляет malware), **encryption** (защищает данные in transit и at rest), **IDS/IPS** (следят за подозрительной активностью), **SIEM** (собирает и анализирует логи для обнаружения угроз). **IDS обнаруживает и оповещает**; **IPS ещё и может блокировать** обнаруженный трафик.

**67.** **Shared responsibility:** cloud provider защищает **инфраструктуру**; пользователи — свои **данные и приложения**. **VM isolation:** предотвращает cross-VM атаки через **hardening hypervisor**. **Container security:** **image scanning** (известные уязвимости в images), **runtime protection** и т. д.

**68.** **Регулярные updates/patching**; **strong, unique passwords** (password managers); **least privilege** (только доступ, нужный для задачи); **security awareness training** (phishing, social engineering, безопасный браузинг); **backups с проверенным восстановлением**.

**69.** Ни один pillar нельзя просто принести в жертву; дизайн должен их **балансировать**. Availability: экстренный доступ **"break-glass"** и **зашифрованная локальная/offline-копия**, чтобы карты были доступны при отказе сети. Confidentiality: **encryption at rest, strong authentication (MFA), RBAC** (только врачи) и **audit logs** каждого экстренного доступа с проверкой постфактум. В настоящей ситуации жизни и смерти availability может на время получить приоритет, но **accountability** сохраняет контроль confidentiality после факта. (Открытый вопрос: важен хорошо аргументированный trade-off.)

**70.** **Более важным.** Технические меры уменьшают ущерб от предсказуемых ошибок (слабые или повторные пароли, украденные credentials), но атакующие переходят на человеческий слой: phishing остаётся **initial access vector**, наряду с MFA-fatigue prompts, social engineering и deepfake-звонками. Меры должны **по умолчанию** защищать пользователя от него самого; обучение готовит к тому, что меры не поймают (распознать, проверить, сообщить). Принцип: никогда не полагаться на пользователя там, где можно принудить технически, но и не считать, что технология отменяет здравый смысл. **Defense in depth** требует обоих.

### Повторение: Chapters I–III

**71.** ОС — это software, которое **управляет hardware и software ресурсами** и предоставляет программам общие службы; это **посредник между пользователем и hardware**. Роли: **process, memory, file system, device management, user interface**. Компоненты: **kernel** (общается с hardware), **shell** (общается с пользователем), **file system** (организует хранение).

**72.** **Monolithic:** все службы ОС (drivers, file systems) работают в **kernel space**: быстро, но один сбой может обрушить всё (Linux). **Microkernel:** минимальное ядро; большинство служб работают в **user space** как отдельные процессы: надёжнее и модульнее, но больше overhead на общение (QNX).

**73.** **Process** — это **программа в состоянии выполнения** со своим address space и ресурсами. **Thread** — наименьшая единица выполнения внутри процесса. Он "lightweight", потому что **разделяет память и открытые файлы процесса** с другими threads, поэтому создавать и переключать threads дешевле. У каждого thread всё же свой stack, registers и program counter.

**74.** **Zombie** уже **завершён**, но его запись остаётся в process table, потому что **parent не прочитал exit status** (`wait()`). **Orphan** всё ещё **работает**, но его **parent умер**; ОС даёт ему нового родителя. Слишком много zombies может заполнить process table.

**75.** **Internal fragmentation:** пустое место **внутри** выделенного блока (fixed partitions; последняя page процесса). **External fragmentation:** свободной памяти в сумме хватает, но она разбита на **дыры между** блоками, и ни одна не достаточна (dynamic partitioning, segmentation). **Paging решает external fragmentation**, потому что любая page помещается в любой frame, но оставляет немного internal fragmentation в последней page.

**76.** Page = 2100 ÷ 1024 = **2**; offset = 2100 − 2048 = **52**; page 2 → frame **7**; physical = 7 × 1024 + 52 = **7220**.

**77.** **FIFO:** 1F, 2F, 3F, 1 hit, 4F (вытесняем 1, самую старую), 1F (вытесняем 2), 2F (вытесняем 3) → **6 faults**. **LRU:** 1F, 2F, 3F, 1 hit, 4F (вытесняем 2, давно не использованную), 1 hit, 2F (вытесняем 3) → **5 faults**. (Optimal дал бы 4.)
