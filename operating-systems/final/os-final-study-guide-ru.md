# FINAL STUDY GUIDE

**Operating Systems and System Programming** · Chapters I–VII + labs + 50 вопросов профессора

`File systems (IV) → Concurrency (V) → Virtualization (VI) → Security basics (VII) → Recap of I–III`

> **Что вошло (scope note)**
> Собрано по всем PDF из папки курса: слайды Chapter IV–VII, file-systems lab (week 9), VMware lab (week 11), midterm с ответами и материал Chapter I–III. **Обновлено 12 Dec 2026:** профессор выдал **50 подготовительных вопросов** ("OS and SP: Preparation of the Final Exam"). На каждый из них есть ответ внутри этого guide, в соответствующей главе, в фиолетовых **Q**-блоках. В конце — краткий recap Chapters I–III. PDF в `week13/assignment` — это лекция по **IoT**, поэтому она не включена.

> **Важно: стиль экзамена**
> На midterm было 20 multiple-choice вопросов типа «определение / какое утверждение верно». Вопросы для повторения на самих слайдах (конец Chapter VII) — открытые, на обсуждение. Ожидайте **definitions, comparison tables и вопросы «explain why»**. Большинство слайдов этого курса — это **таблицы**: учите каждую построчно.

## 50 вопросов профессора: где искать ответы

> **Как этим пользоваться**
> Список профессора — лучшая карта будущего экзамена. Каждый вопрос ниже указывает на раздел guide, где есть ответ. Ответы написаны так, чтобы их можно было **произнести на экзамене**: сначала тезис в одну строку, затем 2–4 подтверждающих пункта. Тезисы выучите дословно; пункты можно пересказать своими словами.

| **Вопросы** | **Тема** | **Раздел guide** |
|---|---|---|
| 1–2 | Access methods: advantages / disadvantages | Chapter IV: Files |
| 3–6 | Directory structures (tree vs acyclic vs general graph, evolution, garbage collection) | Chapter IV: Directories |
| 7–11 | Directory implementation, hash table, load factor, chaining vs open addressing | Chapter IV: Directories |
| 12–13, 48 | VFS, "directory = engine?", journaling buffer vs cache | Chapter IV: File Systems |
| 14–26 | Concurrency vs parallelism, preemption, context switch, deadlock, starvation, mutex vs semaphore | Chapter V |
| 27–34 | VM vs container, full / para / hardware-assisted virtualization, shadow page tables, EPT/NPT | Chapter VI: Virtualization |
| 35–37, 46–47 | Cloud, live migration, hypervisor security, IaaS / PaaS / FaaS | Chapter VI: VMs, Containers and the Cloud |
| 38–45 | CIA triad, salting and hashing, authentication methods, RBAC vs ABAC, shared responsibility | Chapter VII |
| 49–50 | Acronyms, surprise question | Acronyms and the Surprise Question |

> **Не путай: где слайды важнее, чем** `os-sp-final-answers.pdf`
> Тот файл с ответами в основном хорош, но по семи вопросам слайды самого профессора говорят другое. На экзамене **отвечайте так, как на слайдах**. Блоки ниже уже это учитывают.

| **Q** | **В файле с ответами** | **На слайдах** |
|---|---|---|
| **7** | Linear list (B-tree как вариант) → hash table | Три шага именно в таком порядке: **linear list → hash table → tree (B-tree / B+ tree)** |
| **13** | "Partly agree" (частично согласен) | Слайд: directory structure — это **user-friendly interface**, а file system — **engine**. Утверждение **перевёрнуто** |
| **20** | Challenges перечислены вольно | Challenges на слайде: **race condition, deadlock, starvation, livelock** (critical section — участок кода, за который они борются) |
| **34** | "No, different concepts" | Chapter VI, слайд 20: hypervisor "builds a **shadow copy** that does the full job". В этом курсе shadow page table **и есть** shadow copy гостевой page table |
| **36** | Только security risks | Live-migration challenges на слайде: **network connectivity, memory-state synchronization, performance degradation** (security risks — дополнительные баллы) |
| **39–40** | Своя формулировка | На слайде 10 Chapter VII есть **таблица из 8 строк**: H/L/L = "secret data, but corrupted and unreachable; **silent failure**"; H/H/H = "balanced resilience; **high cost/complexity**" |
| **43** | Факторы know / have / are | **Три authentication methods** на слайдах — это **Password-based, MFA и SSO** |

## Весь курс как одна система

| **Week** | **Chapter** | **Главный вопрос** | **Core concepts** |
|---|---|---|---|
| 2 | I. Introduction | Что такое OS и system programming? | Roles, kernel/shell/file system, OS types, system calls |
| 3–4 | II. Processes & threads | Что выполняется и как? | Process, states, PCB, threads, Practice 1 |
| 5 | III. Memory | Где живёт процесс? | Paging, segmentation, virtual memory, page replacement |
| 7, 9 | IV. File systems | Как данные хранятся постоянно? | Attributes, access methods, directory structures, allocation, journaling, RAID |
| 10 | V. Concurrency | Как задачам безопасно делить CPU и данные? | Time-slicing, context switch, race, critical section, deadlock, mutex/semaphore, IPC |
| 11 | VI. Virtualization | Как много ОС делят одну машину? | Hypervisors, CPU/memory/I/O virtualization, VMs vs containers, cloud models |
| 12 | VII. Security basics | Как ОС защищает систему? | CIA triad, threats, authentication, access-control models, tools, cloud security |

> **Ключевая идея**
> У ядра ОС три части: **kernel** (общается напрямую с hardware), **shell** (общается напрямую с пользователем) и **file system** (организует и управляет хранением данных). Chapters IV–VII строятся на этих трёх.

## Chapter IV: Files

### Why a file system?

**File system** — это методы и структуры данных, с помощью которых ОС управляет тем, **как данные хранятся и извлекаются**. Без неё диск был бы **одним большим блоком**, и нельзя было бы понять, где кончаются одни данные и начинаются другие.

**File** — это **именованный набор связанной информации, записанный на secondary storage**: программы, документы, изображения, видео или системные данные.

### File attributes (metadata)

| **Attribute** | **Значение** |
|---|---|
| Name | Имя, читаемое человеком |
| Type | Вид данных (.txt, .jpg, .exe) |
| Location | Pointer на место хранения на устройстве |
| Size | Текущий размер файла |
| Protection | Информация о доступе (кто может read/write/execute) |
| Time/Date | Время создания, изменения и доступа |

Metadata хранится отдельно от самих данных: **inodes** (Unix/Linux), **Master File Table (MFT)** (NTFS), File Control Blocks.

### File operations

| **Operation** | **Что делает ОС** |
|---|---|
| Creation | Выделяет место и metadata |
| Writing | Добавляет данные в файл |
| Reading | Извлекает данные из файла |
| Deleting | Удаляет файл и освобождает место |
| Opening / Closing | Готовит файл к доступу / освобождает ресурсы |
| Seeking | Перемещает file pointer в нужное место файла |

### File access methods

| **Method** | **Как** | **Типичное применение** |
|---|---|---|
| **Sequential** | Данные читаются линейно по порядку | Text files |
| **Direct** | Любой блок доступен напрямую | Databases |
| **Indexed** | Index находит блоки | Большие файлы с частым random access |

### Вопросы профессора про access methods

<div class="q">

**Q1 · Advantages of the three access methods**

| **Method** | **Advantages** |
|---|---|
| **Sequential** (записи по порядку, один current-position pointer, как лента) | Самый простой в реализации; **быстрее всего при чтении всего файла** от начала до конца (логи, текст, медиа, компилятор читает исходник); работает на любом устройстве, даже на ленте |
| **Direct** (файл = пронумерованные блоки фиксированного размера; прыжок к блоку *n*) | **Любая запись за один шаг**, без чтения предыдущих; идеально для databases; записи можно **обновлять на месте** |
| **Indexed** (index вида key → block pointer, как предметный указатель книги) | **Быстрый поиск по ключу** даже в огромных файлах; поддерживает **и** sequential, и direct; multi-level indexes масштабируются до очень больших файлов |

**Q2 · Disadvantages of the three access methods**

| **Method** | **Disadvantages** |
|---|---|
| **Sequential** | Долго добираться до записи в середине или конце (надо пройти всё перед ней); вставка/обновление в середине дороги; плохо для databases и интерактивной работы |
| **Direct** | Нужны **fixed-size records** и устройство с random access (диск, не лента); сложнее в управлении; нет выгоды, если всё равно читаешь весь файл |
| **Indexed** | **Index занимает дополнительное место**; каждый insert/delete должен ещё и **обновить index**; поиск может стоить **двух обращений** (index, затем data); самый сложный из трёх |

Как запомнить: каждый метод исправляет слабость предыдущего и платит за это. Direct убирает «идти до записи» у sequential, но требует фиксированных блоков; indexed добавляет «найти по ключу», но платит index-ом.

</div>

## Chapter IV: Directories

**Directory** — это **особый тип файла**, который file system использует для организации и управления другими файлами и directories.

- **Purpose:** организовать файлы в иерархию; дать группировку, поиск и access control.
- **Operations:** create, delete (обычно только если пустая), list files, rename, traverse.

### A. Logical structure (взгляд пользователя)

| **Structure** | **Описание** | **Advantages** | **Disadvantages** |
|---|---|---|---|
| **Single-level** | Все файлы в **одной** directory (самая простая) | Простота | **Name collisions**; медленный поиск в большой directory; нельзя группировать файлы |
| **Two-level** | **Master File Directory (MFD)** указывает на один **User File Directory (UFD)** на пользователя | Одно имя файла можно использовать у разных пользователей; нет доступа к чужим файлам; лёгкий поиск | **Нет sharing** между пользователями; **нет subdirectories**; плохая масштабируемость |
| **Tree-structured** | Иерархия с subdirectories; самая распространённая на PC | Subdirectories, проще поиск, **самая масштабируемая** из первых трёх | Мешает sharing между пользователями; глубокие деревья усложняют поиск; пользователь не может менять root |
| **Acyclic graph** | Файлы/subdirectories **общие через links**; **без cycles** | Sharing; изменения видны всем, кто делит; гибкость | Трудно реализовать; аккуратное редактирование/удаление; чтобы удалить файл, надо **удалить все ссылки** |
| **General graph** | **Cycles разрешены** (пути могут замыкаться) | Самая гибкая | Самая дорогая; нужна **garbage collection** |

> **Не путай**
> **Acyclic graph** = sharing **без** петель, поэтому reference count достаточно, чтобы понять, когда файл можно удалить. **General graph** = петли разрешены, reference counting не работает, и нужна **garbage collection**.

### B. Implementation structure (как хранится)

| **Structure** | **Как** | **Search** | **Ordered?** | **Scales?** |
|---|---|---|---|---|
| **Linear list** | Записи одна за другой; просмотр с начала | **O(n)** (лучший случай O(1), в среднем N/2 проверок) | В порядке вставки | No |
| **Hash table** | Массив slots + **hash function** превращает имя в индекс | **O(1) average** | No | Yes |
| **Balanced tree (B-tree, B+ tree)** | Отсортированное иерархическое дерево | **O(log n)** | Yes (sorted) | Yes |

- **Linear list:** при создании файла сначала нужен поиск (чтобы не было дубликата имени); при удалении — поиск, затем освобождение места и удаление записи.
- **Пример hash со слайдов:** сумма номеров букв, затем `mod 10`. "Alice" = 1+12+9+3+5 = 30 → slot 0; "Bob" = 19 → slot 9; "Dave" = 32 → slot 2.
- **Collision:** два ключа попадают в один slot ("Alice" и "Alicia" → slot 0). Решения: **chaining** (каждый slot хранит маленький список) или **open addressing** (ищем следующий свободный slot).
- **Load factor** = items ÷ slots. Низкий → мало collisions → близко к O(1). Высокий → много collisions → приближается к O(n). Слишком высокий → **resize и rehash**.
- **Big-O** описывает, как время работы **растёт** с размером входа, а не точные секунды: «если удвоить вход, насколько станет медленнее?»

### Pathname resolution

`/home/user/file.txt`: начинаем с root `/` → проходим `home` → `user` → находим `file.txt` среди записей directory. При 1 000 000 записей: **linear list — до 1 000 000 проверок** (O(n)), а **balanced tree — около 20 проверок** (O(log n), так как log₂ 1 000 000 ≈ 20).

### Вопросы профессора про directory structures

<div class="q">

**Q3 · Three similarities of Tree, Acyclic Graph and General Graph**

1. **Hierarchy from a root.** Все три организуют файлы в directories и subdirectories под одним root.
2. **Path names.** Все находят файлы по **absolute или relative paths** и хранят **current working directory**.
3. **Grouping and name freedom.** Все позволяют пользователю группировать связанные файлы в subdirectories, и **одно и то же имя файла может существовать в разных directories**.

(Четвёртое, если понадобится: все три решают проблемы name collision и группировки, характерные для single-level и two-level directories.)

**Q4 · Three differences**

| | **Tree** | **Acyclic graph** | **General graph** |
|---|---|---|---|
| **Sharing** | Нет: у каждого файла **ровно один parent** | Файлы/subdirectories общие через **links** | Sharing через любые links, даже на ancestors |
| **Cycles** | Невозможны | **Запрещены** | **Разрешены** |
| **Deletion and traversal** | Простые | Надо удалить **все ссылки**; reference counting достаточно | Reference counting не работает → нужна **garbage collection**; обход может **зациклиться навсегда** |

**Q5 · From single-level to general graph: what each one solved**

| **Step** | **Что дал** | **Какую проблему предыдущего решил** | **Какая проблема осталась** |
|---|---|---|---|
| **Single-level** | Одна directory для всего; самое простое | — | Name collisions, нет группировки, медленный поиск |
| **Two-level** (MFD → один UFD на пользователя) | У каждого пользователя своя приватная directory | **Name collisions между пользователями**; пользователи изолированы | Нет sharing, нет subdirectories |
| **Tree** | Subdirectories любой глубины, paths, current directory | **Grouping** собственных файлов; масштабируемость | **Нет sharing** между пользователями |
| **Acyclic graph** | Links позволяют нескольким directories указывать на один файл | **Sharing** | Несколько путей к файлу; удаление должно учесть все ссылки (dangling pointers) |
| **General graph** | Любая ссылка, включая cycles | **Полная гибкость** ссылок | Cycles → бесконечный обход и недостижимый мусор → **garbage collection** |

Говорите цепочкой: *collisions → users → grouping → sharing → flexibility*.

**Q6 · Why garbage collection matters in a General Graph**

В acyclic graph **reference count** подсказывает, когда файл можно освободить: когда он стал 0. В general graph directory может указывать сама на себя через cycle. Если убрать её из parent, cycle держит count **выше 0**, поэтому она **никогда не освободится**, хотя из root до неё уже не добраться. **Garbage collector** обходит file system **от root, помечает всё достижимое и освобождает непомеченное**. Без этого диск постепенно заполняется недостижимыми файлами. Это дорого, поэтому слайд называет general graph **самой дорогой** структурой.

</div>

### Вопросы профессора про directory implementation и hash tables

<div class="q">

**Q7 · Directory implementation: what each technique solved**

1. **Linear list**: записи одна за другой; самое простое. Проблема: search, insert и delete — все **O(n)**, и при создании файла сначала нужен поиск (чтобы отклонить дубликат).
2. **Hash table**: hash function превращает имя файла в номер slot. **Решает медленный поиск: в среднем O(1)** для search, insert и delete. Проблемы: **collisions** (решаются chaining или open addressing), **load factor**, за которым надо следить (resize и rehash), и **нет порядка**: нельзя вывести файлы отсортированными.
3. **Tree (B-tree / B+ tree)**: записи в сбалансированном отсортированном дереве. **Решает отсутствие порядка** и избавляет от hash collisions и rehashing, при этом всё ещё **масштабируется: O(log n)** (1 000 000 файлов ≈ 20 проверок). Именно это используют настоящие file systems (ext4, NTFS, APFS).

**Q8 · How can a hash table be O(1) when its load factor is 1?**

Load factor **α = n / m** (items ÷ slots). Средняя стоимость lookup — **O(1 + α)**: один раз посчитать hash, затем проверить items в этом slot. При **α = 1** в среднем **один item на slot**, поэтому lookup стоит примерно 1 + 1 = 2 шага, а **2 — это всё ещё константа: O(1)**. Big-O описывает рост, а не точное число. O(1) ломается только если α **продолжает расти** вместе с n; поэтому таблицы делают **resize и rehash**, когда α переходит порог, удерживая α ограниченным константой.

**Q9 · Can there be more items than slots?**

**Зависит от способа разрешения collisions.** С **chaining: да.** Каждый slot хранит список, поэтому n > m и α > 1 допустимы; производительность падает медленно (O(1 + α)), так что таблицу обычно увеличивают. С **open addressing: нет.** Каждому item нужен свой slot, поэтому n ≤ m (α ≤ 1); когда таблица заполнена, она **обязана** вырасти и сделать rehash.

**Q10 · Logic of chaining and open addressing**

- **Chaining**: каждый slot указывает на **маленький список**. При collision новый item **добавляется в список этого slot** ("Alice" и "Alicia" оба попадают в список slot 0). Поиск = hash → slot, затем проход по списку. Просто, удаление лёгкое, допускает α > 1; тратит память на pointers.
- **Open addressing**: все items лежат **в самом массиве**. При collision делаем **probe** следующего свободного slot в фиксированном порядке: linear (h+1, h+2, …), quadratic (h+1², h+2², …) или double hashing. Поиск идёт в том же порядке. Нет pointers и cache-friendly, но нужно α < 1, страдает от **clustering**, а удаление требует маркеров «deleted», чтобы поиск не останавливался раньше времени.

**Q11 · Load factor vs load balancing**

- **Load factor** — это **число** об одной структуре данных: items ÷ slots в hash table. Говорит, насколько таблица заполнена, предсказывает collisions и определяет, когда делать resize (Chapter IV).
- **Load balancing** — это **действие** всей системы: равномерно распределять работу между несколькими ресурсами (CPUs, servers, hosts), чтобы ни один не был перегружен. В Chapter VI из-за перегруженного host orchestrator делает **live migration** VM на менее занятые hosts.
- Связь между ними: хорошая hash function «балансирует» ключи по slots, из-за чего влияние load factor остаётся малым.

</div>

## Chapter IV: File Systems

File system управляет тем, как данные **хранятся, организуются и извлекаются** на storage devices (HDD, SSD, USB). Это **abstraction layer**: приложения работают с файлами, не зная деталей hardware.

### Five objectives

| **Objective** | **Значение** |
|---|---|
| Storage management | Эффективно выделять/освобождать место; не допускать fragmentation |
| Data organization | Иерархия directories и subdirectories |
| Access control | Permissions: только авторизованные пользователи делают read, write, execute |
| Data integrity | Согласованность, например **journaling** предотвращает порчу |
| Performance optimization | Caching, indexing, эффективное выделение блоков |

### Layered structure

`User application → Logical file system → Virtual File System (VFS) → Physical file system → Partitions`

| **Layer** | **Задача** | **Пример** |
|---|---|---|
| User application | Запрашивает операции с файлами (read, write, delete) | Word, VS Code |
| Logical file system | Metadata, имена, directories, permissions | ext4, NTFS, APFS |
| **VFS** | Мост: **много file systems под одним interface** | Linux, macOS, Android kernels |
| Physical file system | Хранит сами data blocks на диске | — |
| Partitions | Разделы storage device | Partition 1, 2, 3 |

> **Важно**
> Всегда присутствуют: **user application, logical FS, physical FS**. Зависят от ОС: **VFS** (часть kernel, а не каждой file system; в простых embedded systems часто отсутствует) и **partitions** (необязательны; file system может занимать весь диск; multi-boot systems используют partitions).

### File system types

| **Category** | **Examples** |
|---|---|
| Disk-based | **FAT** (простая, старые Windows, file allocation table); **NTFS** (journaling, encryption, большие файлы, **MFT**); **ext4** (default в Linux, journaling, extents); **HFS** и **APFS** (Apple) |
| Network / distributed | **NFS** (удалённый доступ к файлам по сети); **HDFS** (big data по кластерам) |
| Special-purpose | **procfs** (`/proc`, виртуальная FS с информацией о процессах/системе); **tmpfs** (файлы в **RAM**, быстро, volatile) |

### Allocation methods

| **Method** | **Как** | **Advantage** | **Disadvantage** |
|---|---|---|---|
| **Contiguous** | Файл в **идущих подряд** блоках | Быстрый sequential и random access | **External fragmentation**; трудно увеличивать файлы |
| **Linked** | Каждый блок **указывает на следующий** | Нет external fragmentation; файлы растут динамически | **Плохой random access** (идти по цепочке) |
| **Indexed** | **Index block** хранит pointers на все data blocks | Эффективный random access; большие файлы | Overhead на index |

### Free-space management

| **Method** | **Как** | **Замечание** |
|---|---|---|
| **Bit vector (bitmap)** | Один bit на блок: **0 = free, 1 = allocated** | Эффективно для малого/среднего storage |
| Linked list | Свободные блоки связаны в список | Просто, медленно на большом storage (обход) |
| Grouping and counting | Хранит **диапазоны** свободных блоков | Меньше metadata |

### Protection, reliability, performance

- **Access control:** права read / write / execute для **owner, group, others**. Security mechanisms: **encryption, ACLs, RBAC**.
- **Journaling (write-ahead logging):** изменения записываются в **log до** применения, поэтому сбой не портит FS (NTFS, ext3/ext4).
- **Caching and buffering:** **buffer cache** держит часто используемые блоки в RAM; **read-ahead** заранее подгружает данные для последовательного чтения.

| **RAID level** | **Technique** | **Что даёт** |
|---|---|---|
| **RAID 0** | **Striping** по дискам | Скорость, **без redundancy** |
| **RAID 1** | **Mirroring** | Fault tolerance (полная копия) |
| **RAID 5** | **Distributed parity** | Восстановление при ошибках с меньшим overhead, чем mirroring |

### File system vs directory structure

| **Aspect** | **File system** | **Directory structure** |
|---|---|---|
| Definition | Вся система хранения и управления файлами | Иерархическое расположение папок и файлов |
| Scope | Metadata, block allocation, inodes, journaling, access control | Как файлы организованы и находятся по имени |
| Components | Inode table, superblock, data blocks, FAT | Root `/`, subdirectories вроде `/home/christian/docs` |
| User interaction | В основном за кулисами | Видна напрямую, по ней можно ходить |

> **Ключевая идея**
> Directory structure — это **user-friendly interface**; file system — это **engine** под ним. Directory structure — **часть** file system.

### Вопросы профессора про VFS, структуру и buffers

<div class="q">

**Q12 · Why the Virtual File System is so important**

VFS — это слой kernel между system calls (`open`, `read`, `write`) и конкретными file systems. На слайде: это **мост, позволяющий разным file systems работать под единым interface**.

1. **One interface for applications**: программа вызывает один и тот же `read()`, где бы ни лежал файл — ext4, NTFS, FAT, USB-флешка или сетевой диск.
2. **Many file systems at once**: локальные и сетевые (NFS) file systems монтируются в **одно directory tree**.
3. **Extensibility**: новая file system подключается, реализовав операции VFS; приложения не меняются.
4. **Optimization**: общие caches (inode, directory-entry и page caches) обслуживают все file systems, поэтому lookups и reads быстрые.

**Q13 · "Directory structure is the engine and the file system is the backend": agree?**

**Не согласен: всё наоборот.** На слайде: *"The directory structure is the user-friendly interface, and the file system is the engine."*

- **Directory structure** — это видимая логическая схема (root, subdirectories, paths), по которой ходит пользователь. Это **front end**.
- **File system** делает настоящую работу за кулисами: block allocation, inodes/metadata, free-space management, journaling, access control. Это **engine**.
- Кроме того, directory structure — **часть** file system (directories — это особые файлы, которые file system хранит), так что это не два равных отдельных слоя.

**Q48 · Buffer in journaling vs buffer in caching**

| | **Journaling buffer (log)** | **Cache buffer (buffer cache)** |
|---|---|---|
| Purpose | **Reliability**: crash consistency | **Performance**: избегать медленного чтения с диска |
| Что хранит | **Pending changes**, записанные в log **до** применения | **Копии** часто используемых disk blocks |
| Где должен оказаться | **Persistent storage** (log на диске) | **RAM**: volatile, может пропасть при сбое |
| После сбоя | Replay или discard log → согласованная FS | Содержимое потеряно; консистентности не вредит, если write-back сделан правильно |

Одной строкой: **journaling buffer = safety; cache buffer = speed.**

</div>

## Week 9 Lab: Exploring Files with Python

В коде lab использовался `pathlib` для поиска по папке Documents. Знайте, что каждая часть просит у ОС:

| **Code** | **Значение** |
|---|---|
| `Path.home() / "Documents"` | Собрать путь независимо от ОС |
| `.resolve()`, `.parent`, `.suffix` | Absolute path, родительская папка, расширение файла |
| `search_root.rglob("*")` | **Рекурсивный** обход directory tree (traversal) |
| `skip_dirs` (venv, node_modules, .git...) | Пропустить папки, которые завалили бы результаты |
| `name.startswith("~$")` или `"."` | Пропустить **lock files** Office и **hidden** файлы |
| `Counter(p.suffix ...).most_common(10)` | Посчитать типы файлов, показать топ-10 |
| `p.stat()` → `st_size`, `st_mtime` | Прочитать **metadata** (attributes): размер, время последнего изменения |
| `is_file()`, `is_absolute()` | Проверка типа и проверка пути |

Эта lab — Chapter IV на практике: **attributes** (stat), **directory traversal** (rglob), **types** (suffix).

## Chapter V: Concurrency Basics

**Concurrency** = способность системы **продвигать несколько задач в пересекающиеся периоды времени**, **чередуя** их (interleaving). На одном core это делается через **time-slicing и context switching**; на нескольких cores задачи могут к тому же выполняться по-настоящему parallel.

> **Ключевая идея**
> Concurrency — это **иметь дело** со многими задачами сразу; parallelism — это **выполнять** много задач сразу.

| **Term** | **Значение** |
|---|---|
| **Core** | Независимый вычислительный блок CPU со своим pipeline и instruction stream |
| **Single-core CPU** | В каждый момент один instruction stream; concurrency возможна, **настоящий parallelism невозможен** |
| **Multicore CPU** | Несколько cores на одном чипе; настоящее параллельное выполнение |
| **Time-slicing** | **Policy**: каждая задача получает **time quantum** (ms), затем **preempted** по timer interrupt |
| **Context switching** | **Mechanism**: сохранить state уходящей задачи, восстановить state приходящей |

> **Компромисс (trade-off): quantum size**
> Слишком **маленький** → слишком много переключений → большой overhead. Слишком **большой** → плохая responsiveness.

- Context switch имеет **реальную цену** (сохранение/восстановление state, эффекты cache). Происходит при **preemption**, **blocking (I/O)** и **voluntary yields**.
- **Scheduler** решает (policy); **dispatcher** выполняет context switch (mechanism).

### Context switching and states

| **Transition** | **Context switch?** |
|---|---|
| New → Ready (admit) | **No**: ещё ничего не выполнялось |
| Ready → Running (dispatch) | **Yes**: восстановить state приходящей |
| Running → Ready (preempted) | **Yes**: сохранить state уходящей |
| Running → Waiting (блокировка на I/O, lock) | **Yes**: сохранить и переключиться |
| Waiting → Ready (событие произошло) | **No**: только учёт; переключение будет позже, на Ready → Running |
| Running → Terminated (exit) | Последнее сохранение; восстановления не будет. **PCB** процесса **остаётся как zombie**, пока его не заберут |

Процессы используют **PCB**, threads — **TCB**. Завершение thread не завершает процесс, если другие threads живы.

### Why concurrency matters

**Resource sharing** (CPU, memory, I/O делятся через interleaving) · **Responsiveness** (UI работает во время фоновых задач) · **Utilization / latency hiding** (считать, пока другая задача ждёт I/O) · **Modularity, with caveats** (добавляет сложность synchronization: races, deadlocks).

## Chapter V: Threads and Multithreading

**Threads** — это **легковесные единицы выполнения внутри процесса**, разделяющие его память и ресурсы: быстрее context switch, эффективный sharing, идеально для параллельных задач (web servers, GUIs).

| **Feature** | **User-level threads** | **Kernel-level threads** |
|---|---|---|
| Management | Библиотека в user space | OS kernel |
| Scheduling | ОС о них не знает | ОС планирует их напрямую |
| Blocking | **Один блокируется → блокируется весь процесс** | Блокировка одного не влияет на другие |
| Performance | Быстрее переключение | Медленнее (участвует kernel) |

**Multithreading** = **process** с несколькими threads (software) или **CPU core**, выполняющий несколько threads (hardware, **SMT**, Simultaneous Multithreading).

| **Model** | **Mapping** | **Pros** | **Cons** |
|---|---|---|---|
| **Many-to-One** | Много user → 1 kernel | Очень дешёвое создание/переключение; переносимо | Один blocking call блокирует всех; **нет настоящего parallelism** |
| **One-to-One** | 1 user → 1 kernel | **Настоящий parallelism**; блокировка одного не тормозит остальных | Больше overhead; дороже переключения |
| **Many-to-Many** | M user → N kernel | Дешёвое переключение **и** настоящий parallelism | Сложное двухуровневое scheduling |

## Chapter V: Concurrency Challenges

| **Challenge** | **Definition** | **Thread state** | **Duration** | **Root cause** |
|---|---|---|---|---|
| **Race condition** | Shared mutable data без synchronization; результат зависит от **timing** | Не заблокирован | Мгновенно, портит результат | Нет synchronization |
| **Critical section** | Участок кода, трогающий shared resource; **не более одного** thread одновременно | N/A (это код) | N/A | — |
| **Deadlock** | Два и более threads **навсегда заблокированы**, каждый ждёт ресурс другого | **Waiting** вечно | Постоянно | Все 4 условия Coffman |
| **Starvation** | Готовый к работе thread **снова и снова обходят** | **Ready**, никогда не Running | Неопределённо долго (не навсегда) | Несправедливая policy |
| **Livelock** | Threads работают и меняют state, но **не продвигаются** (действия взаимно отменяются) | Между Ready и Running | Может длиться долго | Действия отменяют друг друга |

- **Пример race:** два threads делают `counter++`. На самом деле это **read → modify → write**; оба читают одно значение, оба пишут обратно, **один increment потерян** ("lost update"). Возможно даже на одном core.
- **Пример livelock:** два человека в коридоре одновременно уступают в одну сторону; threads отступают и повторяют синхронно.
- **Лечение starvation: aging** (priority растёт, чем дольше thread ждёт) или fairness (FIFO).

### Requirements for a correct critical-section solution

| **Requirement** | **Значение** |
|---|---|
| **Mutual exclusion** | Не более одного thread в critical section одновременно |
| **Progress** | Если внутри никого нет и кто-то хочет войти, выбор нельзя откладывать бесконечно |
| **Bounded waiting** | Есть предел, сколько раз другие могут войти раньше ожидающего (**no starvation**) |

### The four Coffman conditions (all needed for deadlock)

| **Condition** | **Значение** | **Как нарушить** |
|---|---|---|
| **Mutual exclusion** | Хотя бы один ресурс нельзя разделять | Сделать ресурсы разделяемыми, где можно |
| **Hold and wait** | Держит ≥1 ресурс и ждёт другие | **Захватывать всё сразу** |
| **No preemption** | Ресурсы освобождаются только добровольно | Разрешить принудительное изъятие |
| **Circular wait** | T1 → T2 → … → Tn → T1 | **Resource ordering** (всегда lock в одном порядке) |

> **Ключевое (high-yield)**
> Нарушение **любого одного** условия делает deadlock невозможным. Это основа **deadlock prevention**.

## Chapter V: Synchronization and IPC

**Synchronization mechanisms** обеспечивают управляемый доступ к shared resources: **mutual exclusion, ordering (happens-before) и atomicity**. Они меняют производительность и сложность (и риск deadlock/livelock/starvation) на **correctness**.

| **Mechanism** | **Что это** | **Key features** | **Risk** | **Example** |
|---|---|---|---|---|
| **Mutex (lock)** | Бинарный lock, один владелец одновременно | **Ownership** (разблокирует владелец); blocking; atomic test-and-set | Deadlock, priority inversion | **Один принтер**: печатает только один thread |
| **Semaphore** | **Counter** + wait/signal | **N permits**; **no ownership** (signal может любой); signaling и ordering | Неверное использование, starvation | **Пул из 3 принтеров**: 4-е задание ждёт |
| **Condition variable** | Спать, пока условие не станет true, затем проснуться | Без busy-waiting; **перепроверять условие в цикле** | Lost или spurious wakeups | Print thread спит, пока в очереди не появится задание |

- **Producer** добавляет элементы в shared **buffer**; **consumer** забирает. Buffer позволяет им работать с разной скоростью.
- **Mutex** удовлетворяет требованию **mutual exclusion** и предотвращает races в critical section. **Semaphore** — и инструмент synchronization (threads), и инструмент **IPC** (processes).

### Inter-Process Communication (IPC)

**IPC** = приёмы ОС, позволяющие **процессам с изолированными address spaces** общаться, синхронизироваться и обмениваться данными. Даёт модульный дизайн, data sharing и inter-process synchronization; необходим для client-server, parallel и distributed systems.

Два семейства: **data transfer** (pipes, message queues, shared memory, sockets) и **synchronization** (semaphores, signals).

| **IPC mechanism** | **Key characteristic** | **Замечание** |
|---|---|---|
| **Pipes** | **Однонаправленный** byte stream между **родственными** процессами (parent-child) | Самый простой; нужен общий предок |
| **Shared memory** | Процессы отображают **один и тот же участок памяти** | **Самый быстрый** (без копирования), но нужна отдельная synchronization (semaphore) |
| **Sockets** | **Двунаправленный**, по сети или локально | Работает между машинами; основа client-server; медленнее shared memory |

> **Компромисс (trade-off)**
> Shared memory **самая быстрая, но требует явной synchronization**; message passing **безопаснее, но копирует данные**.

### Concurrency vs parallelism

| | **Concurrency** | **Parallelism** |
|---|---|---|
| Meaning | Задачи продвигаются в **пересекающееся** время через interleaving | Задачи выполняются **в один и тот же момент** на нескольких cores |
| Property | Логическое / структурное | Физическое / hardware (несколько cores или SMT) |
| Example | Multitasking на single-core CPU | Обработка данных на multicore CPU |

**Parallelism** ⊆ **Concurrency**: every parallel execution is concurrent, but not every concurrent execution is parallel.

### Вопросы профессора про concurrency

<div class="q">

**Q14 · "Every parallel execution is concurrent, but not every concurrent execution is parallel"**

**Concurrency** = задачи в процессе в **пересекающиеся периоды времени**. **Parallelism** = задачи выполняются **в один и тот же момент** на разных cores. Если две задачи выполняются в один момент, они точно в процессе одновременно, поэтому **parallel** ⇒ **concurrent**. Но на **одном core** time-slicing чередует задачи: обе в процессе, но в каждый момент работает лишь одна, поэтому **concurrent** ⇏ **parallel**. Parallelism — **подмножество** concurrency.

**Q15 · One thread on one CPU core: concurrency?**

**Нет.** Для concurrency нужны **минимум две задачи** с пересекающимися временами жизни. Один thread на одном core — это один поток инструкций, выполняемый **последовательно**: нечего чередовать, не на что переключаться. Добавьте второй thread на тот же core, и time-slicing сделает это concurrent (всё ещё не parallel).

**Q16 · What makes concurrency and parallelism different**

| | **Concurrency** | **Parallelism** |
|---|---|---|
| Идея | **Dealing with** many tasks: структура, interleaving | **Doing** many tasks в один и тот же момент |
| Что нужно | Возможна на **одном core** (time-slicing + context switching) | **Несколько cores** (или SMT) |
| Природа | Логическая: **иллюзия** одновременности | Физическая: **настоящая** одновременность |
| Цель | Responsiveness, resource sharing | Speed-up, throughput |

**Q17 · Preemptive policy, why it matters, and the quantum trade-off**

- **Preemptive policy**: ОС может **забрать CPU** у работающей задачи без её согласия, когда timer interrupt сообщает, что её **time quantum** израсходован (или пришла задача с более высоким priority). Time-slicing — это **policy**; context switch — **mechanism**, который её выполняет.
- **Почему важно**: ни одна задача не может **монополизировать** CPU (долгий job или бесконечный цикл); каждая получает очередь (fairness); интерактивные программы остаются отзывчивыми.
- **Quantum trade-off**: **слишком маленький** → слишком много context switches → CPU тратит время на сохранение/восстановление state (overhead, низкий throughput). **Слишком большой** → ведёт себя как first-come-first-served → плохая responsiveness. Выбирают quantum намного длиннее переключения, но достаточно короткий, чтобы ощущалась интерактивность.

**Q18 · Does context switching happen on preemption?**

**Да, всегда, но не только тогда.** Preemption убирает работающую задачу, поэтому dispatcher **обязан** переключиться на другую: **preemption** ⇒ **context switch**. Но переключения бывают и **без** preemption: задача **блокируется** на I/O или lock, добровольно делает **yield** или **завершается**. Значит, **context switch** ⇏ **preemption**.

**Q19 · Why context switching only involves Running and Ready**

Context switch передаёт CPU от одной задачи другой. CPU **держит** только задача в **Running**, а **имеет право** взять только задача в **Ready** (она ждёт только CPU). Задача в **Waiting** не может выполняться, пока не случится событие, после чего сначала идёт в Ready (только учёт, **без** переключения). Задачу в **New** надо сначала допустить в Ready; **Terminated** больше не запустится. Поэтому dispatcher всегда берёт следующую задачу из **Ready queue** (Ready → Running). Уходящая может попасть в Ready, Waiting или Terminated, но само переключение — всегда «сохранить Running, восстановить Ready».

**Q20 · Two similarities of the concurrency challenges**

Challenges на слайде: **race condition, deadlock, starvation, livelock** (вокруг **critical section**).

1. **Одна первопричина: shared resources без должной координации.** Все четыре появляются только когда несколько задач конкурируют за shared data, locks или время CPU.
2. **Timing-dependent and non-deterministic.** Зависят от того, как scheduler чередует задачи, поэтому появляются непредсказуемо и плохо воспроизводятся. Все лечатся **synchronization и fair policies** (mutexes, semaphores, lock ordering, aging/fairness).

**Q21 · The four conditions for deadlock (Coffman), all needed at once**

1. **Mutual exclusion**: ресурс может держать только одна задача. *Как нарушить*: сделать разделяемым.
2. **Hold and wait**: задача держит один ресурс и ждёт другой. *Как нарушить*: захватывать всё сразу.
3. **No preemption**: ресурсы освобождаются только добровольно. *Как нарушить*: разрешить принудительное изъятие.
4. **Circular wait**: T1 ждёт T2, …, Tn ждёт T1. *Как нарушить*: **resource ordering** (всегда lock в одном порядке).

Нарушение **любого одного** делает deadlock невозможным (deadlock prevention).

**Q22 · Fairness and aging against starvation**

**Starvation**: готовую задачу (Ready) **обходят снова и снова**, например потому что всё время приходят задачи с более высоким priority. Это неопределённо долго, но не навсегда.

- **Fairness**: policy **гарантирует каждой задаче очередь** за ограниченное время, например **FIFO**-очереди для locks или round-robin scheduling. Никого нельзя пропускать вечно (bounded waiting).
- **Aging**: **чем дольше задача ждёт, тем выше её priority.** Даже самая низкоприоритетная в итоге становится самой приоритетной и выполняется; затем priority сбрасывается.

**Q23 · Two similarities of mutex and semaphore**

1. **Одна цель**: оба — **synchronization mechanisms**, которые контролируют доступ к shared resources, защищают critical sections и предотвращают race conditions.
2. **Один принцип работы**: оба используют **atomic operations** (lock/unlock; wait/signal) и **блокируют** задачу, которая не может войти; оба при неправильном использовании вызывают **deadlock или starvation**.

**Q24 · Two differences of mutex and semaphore**

1. **Сколько одновременно**: mutex **бинарный**: один владелец (**один принтер**). Semaphore — **счётчик с N permits**: до N задач сразу (**пул из 3 принтеров**; 4-я ждёт).
2. **Ownership**: у mutex есть **owner**: разблокировать может только тот thread, что заблокировал. У semaphore **нет owner**: signal может любой thread, поэтому его используют и для **signaling/ordering** между threads, и как инструмент **IPC** между процессами.

**Q25 · "Concurrency and parallelism can be observed in main memory": your position?**

**Согласен.**

- **Concurrency**: много процессов **одновременно находятся в памяти** (multiprogramming), а CPU чередуется между ними; threads одного процесса **разделяют одну память** — именно поэтому случаются races и нужны locks. Shared-memory IPC — это concurrency в RAM.
- **Parallelism**: на multicore CPU **несколько cores читают и пишут RAM в один и тот же момент** (а устройства пишут через DMA, пока CPU работает). Протоколы cache coherence существуют именно потому, что к памяти обращаются по-настоящему параллельно.

**Q26 · Deadlock in CPU scheduling?**

**Не из-за самого CPU.** CPU — **preemptible** ресурс: timer interrupt позволяет ОС забрать его в любой момент, поэтому условие Coffman **"no preemption"** не выполняется, и CPU не может быть частью deadlock-цикла. Плохая policy планирования даёт **starvation**, а не deadlock. Deadlock — проблема **non-preemptible resources** (locks, devices, files): планируемые задачи всё равно могут попасть в deadlock из-за них. (Крайний случай: при **non-preemptive** scheduler задача, крутящаяся в spin в ожидании lock, который держит задача, не получающая CPU, может подвесить систему.)

</div>

## Chapter VI: Virtualization

**Virtualization** = создание **виртуальной версии** чего-либо (hardware platform, OS, storage, network), чтобы **несколько сред работали независимо на одной физической системе**.

| **Benefit** | **Значение** |
|---|---|
| Resource efficiency | Много VM делят один host → меньше затрат на hardware |
| Isolation | Каждая VM независима → security и fault tolerance |
| Portability | VM переезжают между hosts с минимальным downtime |
| Testing and development | Безопасные эксперименты с разными ОС и конфигурациями |

### Types of virtualization

| **Type** | **Описание** | **Example** |
|---|---|---|
| Hardware (full) | Абстрагирует hardware для запуска нескольких экземпляров ОС | Windows + Linux на одном сервере; VMware, KVM |
| Operating-system level | Несколько изолированных **user-space instances на одном kernel** | Containers (на слайде написано "VMWare"; обычный пример — Docker) |
| Application | Запуск приложений в изолированных средах | Виртуальные приложения на enterprise desktops |
| Storage | Объединяет физический storage в логические единицы | **SAN, NAS** |
| Network | Делит физическую сеть на логические сегменты | **VLANs, SDN** |

### Hardware virtualization: vocabulary

| **Term** | **Значение** |
|---|---|
| **Virtual machine (VM)** | Программное представление физического компьютера (свой vCPU, memory, disk, NIC) |
| **Hypervisor (VMM)** | Программный слой, управляющий VM и распределяющий физические ресурсы |
| **Guest OS** | ОС, работающая внутри VM |
| **Host machine** | Физический компьютер, дающий ресурсы |

| **Hypervisor** | **Где работает** | **Examples (добавлены)** |
|---|---|---|
| **Type 1 (bare-metal)** | **Прямо на hardware** | VMware ESXi, Hyper-V, Xen |
| **Type 2 (hosted)** | **Поверх host OS, как приложение** | VMware Workstation (наша lab), VirtualBox |

### CPU virtualization techniques

| **Technique** | **Guest modified?** | **Кто обрабатывает privileged instructions** | **Speed** | **Analogy** |
|---|---|---|---|---|
| **Full virtualization (binary translation)** | **No** (guest не знает) | Hypervisor переписывает их | Медленнее | Персонал молча перехватывает ничего не подозревающего гостя |
| **Paravirtualization** | **Yes** | Guest вызывает hypervisor через **hypercalls** | Быстро | Гость знает и **просит разрешения** |
| **Hardware-assisted** | No | **CPU сам их перехватывает** (host mode / guest mode) | Быстро | В **доме есть датчики и автоматические замки** |
| **CPU scheduling** | — | Не про trapping: **time-slices vCPUs по физическим cores** | Зависит от нагрузки | Гости по очереди пользуются несколькими **плитами** |

### Memory and I/O virtualization

Memory virtualization использует **два уровня отображения**:

`Guest virtual address → (guest OS page table) → Guest physical address → (hypervisor) → Host physical address`

- На уровне hypervisor используются **shadow page tables** (software) или **EPT (Intel) / NPT (AMD)** (hardware-assisted).
- **Shadow page table** хранится hypervisor и отображает **guest virtual → host physical за один шаг**, потому что таблица самого guest доходит только до guest physical.

**I/O virtualization (IOV)** позволяет VM/containers разделять физические устройства (NICs, storage controllers, GPUs). Нужна для **resource sharing, performance, isolation, flexibility** (динамическое назначение устройств).

### Вопросы профессора про hardware и memory virtualization

<div class="q">

**Q28 · Full virtualization: the process**

1. Guest OS работает **unmodified**; она **не знает**, что находится в VM.
2. Guest kernel выполняется с **меньшими привилегиями**, чем думает. Когда он выполняет **privileged/sensitive instruction**, эта инструкция вызывает **trap** в hypervisor.
3. Hypervisor **эмулирует** её от имени guest (trap-and-emulate). Инструкции, не вызывающие trap на x86, находятся и **переписываются на лету** (**binary translation**).
4. Память виртуализируется через **shadow page tables**.

Итог: запускает любую ОС, но медленнее из-за trapping и translation. Аналогия со слайдов: персонал **молча перехватывает** ничего не подозревающего гостя.

**Q29 · Paravirtualization: the process**

1. Guest kernel **modified**, поэтому **знает**, что работает на hypervisor.
2. Вместо выполнения privileged instructions он напрямую обращается к hypervisor через **hypercalls** (как system calls, но к hypervisor) для page tables, I/O и interrupts.
3. Hypervisor выполняет запрос и возвращает управление.

Итог: **быстро** (нет binary translation, мало traps, эффективный I/O), но нужно уметь **менять исходники ОС** (трудно для закрытых ОС вроде Windows). Пример: Xen. Аналогия: гость **просит разрешения**.

**Q30 · Hardware-assisted virtualization: the process**

1. CPU имеет virtualization extensions (**Intel VT-x, AMD-V**) с двумя режимами: **host (root) mode** для hypervisor и **guest (non-root) mode** для VM.
2. Guest работает **unmodified** прямо на CPU, даже его kernel.
3. Когда он выполняет sensitive instruction, **CPU сам делает trap** (**VM exit**) в hypervisor, тот обрабатывает и возобновляет guest (**VM entry**). State guest хранится в управляющей структуре (VMCS у Intel).
4. Для памяти — аппаратный nested paging: **EPT (Intel) / NPT (AMD)**.

Итог: ОС не меняется, нет binary translation, скорость близка к native. Аналогия: в доме есть **датчики и автоматические замки**.

**Q31 · Shadow page table and its importance**

В VM три уровня адресов: **guest virtual (GVA) → guest physical (GPA) → host physical (HPA)**. Page table гостя доходит только до GPA, а настоящему CPU нужно **GVA → HPA за один шаг**. Поэтому hypervisor держит **shadow page table**, отображающую **GVA → HPA напрямую**, и именно она загружается в MMU. Он ставит **write-protect** на page tables гостя, перехватывает каждое изменение и обновляет shadow.

**Importance**: благодаря ей virtual memory работает у unmodified guests **без EPT/NPT hardware**, и она обеспечивает **isolation**: guest никогда не отобразит чужую host memory. Цена: много traps и дополнительная память.

**Q32 · Without a shadow page table, can a VM save data in host physical memory?**

**Да, с аппаратным nested paging: EPT (Intel) / NPT (AMD).** Guest свободно управляет своей таблицей (GVA → GPA); hypervisor держит вторую (GPA → HPA). При TLB miss **MMU аппаратно проходит обе таблицы** ("two-dimensional page walk"), получает GVA → HPA и кэширует в TLB. Без shadow table и без trap при каждом изменении page table гостя. (Paravirtualization — другой способ: guest через **hypercall** просит hypervisor установить отображение.)

**Q33 · "Without EPT, NPT and shadow tables, VM data cannot be saved in host physical memory"**

**По существу верно** для unmodified guest. «Физические» адреса гостя (GPA) — это **иллюзия**, созданная hypervisor; это не настоящие адреса RAM. Что-то должно переводить GPA → HPA: либо **software** (shadow page tables), либо **hardware** (EPT/NPT). Без такого слоя адреса guest указывали бы на **неверную host memory**, портя host и другие VM (нет isolation), или вообще не разрешались бы. (Только paravirtualized guest с hypercalls имеет третий путь.)

**Q34 · Shadow table vs shadow copy: the same concept?**

**В этом курсе — да: shadow page table и есть «shadow copy» у hypervisor.** Chapter VI, слайд 20: таблица гостя идёт только virtual → guest physical, *"so the hypervisor builds a* **shadow copy** *that does the full job"*. Shadow page table — это **скрытая копия page table гостя**, которую hypervisor синхронизирует, но **расширенная** до отображения в host physical memory.

Для полного балла добавьте нюанс: вне memory virtualization «shadow copy» обычно означает **технику резервного копирования данных** (например, Windows Volume Shadow Copy, VM snapshots: копировать перед изменением, сохранить оригинал). Это про **сохранение данных**, а не про трансляцию адресов. Слово то же («скрытый дубликат»), а назначение другое.

</div>

## Chapter VI: VMs, Containers and the Cloud

| **Feature** | **Virtual machines** | **Containers** |
|---|---|---|
| Isolation | **Сильная** (полная ОС) | Лёгкая (**на уровне процессов**) |
| Performance | Больше overhead (hypervisor + guest OS) | **Near-native** |
| Boot time | Секунды — минуты | **Миллисекунды** |
| Resources | Больше CPU, memory, disk | Экономные, лёгкие |
| Use case | Несколько ОС, legacy apps | Microservices, cloud-native apps |
| Portability | Менее переносимы | Очень переносимы |
| Managed by | Hypervisors (VMware) | Container engines (Docker) |

> **Ключевая идея**
> VM виртуализирует **hardware** и несёт свою ОС. Container разделяет **host kernel** и упаковывает только приложение и его зависимости.

- **Docker**: open-source платформа, упаковывающая код, библиотеки и зависимости в переносимые containers; одинаково в dev/test/prod; быстрый deployment, более простой CI/CD, идеально для microservices.
- **Kubernetes (K8s)**: **orchestrates** containers по кластерам. **Pods** (наименьшая единица развёртывания, один или несколько containers), **Nodes** (машины, где крутятся pods), **Services** (открывают доступ к pods), **Controllers** (поддерживают желаемое состояние: ReplicaSets, Deployments). Даёт high availability, auto-scaling, rolling updates и rollback.

### Virtualization in the cloud

Virtualization — это **engine**; cloud — этот engine в огромной автоматизированной **factory**, превращающей его в **self-service, pay-as-you-go** сервисы через интернет.

| **Model** | **Управляет пользователь** | **Управляет provider** | **Example** |
|---|---|---|---|
| **IaaS** | OS, applications, data | Hardware и virtualization | **Amazon EC2** |
| **PaaS** | Логика приложения (и data) | OS, middleware, runtime | **Google App Engine** |
| **Serverless / FaaS** | Только functions | Всё; оплата за выполнение | **AWS Lambda** |

- **Live VM migration** переносит **работающую** VM на другой host с минимальным или нулевым downtime (**VMware vMotion** переносит memory, CPU state и network connections). Используется для обслуживания, перераспределения нагрузки и энергоэффективности. Challenges: сохранить network connectivity, синхронизировать memory state, не замедлить работу.
- **Load balancing** запускает migration: перегружен host → orchestrator переносит VM на менее занятые.
- **Dynamic resource allocation: auto-scaling** (добавить/убрать instances), **overcommitment** (выделить больше виртуальных ресурсов, чем есть физически, считая, что не все используются сразу), **elastic load balancing**.

### Security risks and mitigations

| **Risk** | **Значение** |
|---|---|
| **VM escape** | Код внутри VM **вырывается** на host или в другие VM через уязвимость hypervisor → полная компрометация |
| **Side-channel attacks** | Утечки через **shared hardware** (CPU caches, timing) позволяют выведать данные соседних VM; **Spectre and Meltdown** (speculative execution) |
| **Hypervisor vulnerabilities** | Дыра в hypervisor затрагивает **все** VM → privilege escalation, кража данных, DoS |

| **Mitigation** | **Как помогает** |
|---|---|
| **Hardware-enforced isolation** | Функции CPU защищают память VM; защита от side-channel и privilege escalation |
| **Microkernel hypervisors** | Привилегированно работают только необходимые службы → **меньше attack surface**, сильная изоляция компонентов |
| **Encrypted VMs** | Данные зашифрованы at rest и in transit → конфиденциальны даже при компрометации host; attestation, key management |

### Вопросы профессора про VM, cloud и безопасность virtualization

<div class="q">

**Q27 · Main difference between VMs and containers**

**VM виртуализирует hardware и запускает свою полную ОС (свой kernel) на hypervisor; container виртуализирует ОС и разделяет kernel host-а.** Следствия: VM дают **сильную isolation**, но тяжёлые (гигабайты, загрузка за секунды–минуты); containers **лёгкие и near-native** (мегабайты, старт за миллисекунды), но isolation только на уровне процессов, и они должны совпадать с kernel ОС host-а.

**Q35 · Why talk about cloud computing when discussing virtualization**

Слайд: **virtualization — это engine; cloud — этот engine, работающий на огромной автоматизированной factory** (data center провайдера). Одна virtualization ещё не cloud: cloud-слой превращает «сырые» виртуализированные ресурсы в **self-service, pay-as-you-go услуги через интернет**. Ключевые свойства cloud идут прямо из virtualization: **resource pooling / multi-tenancy** (много клиентов на одном сервере), **elasticity** (VM создаются и меняют размер за секунды), **live migration и load balancing**, **dynamic resource allocation** (auto-scaling, overcommitment). IaaS продаёт VM напрямую; PaaS и FaaS работают поверх них. И именно в cloud **security risks** virtualization (VM escape, side channels) важнее всего.

**Q36 · Two risks of live migration**

Challenges со слайда (начинайте с них):

1. **Losing network connectivity**: VM переезжает на другой host, но должна сохранить IP-адрес и открытые соединения; иначе у пользователей обрываются сессии.
2. **Memory-state synchronization**: память меняется, пока её копируют; dirty pages надо пересылать заново, и если финальная копия рассинхронизирована, VM **падает или теряет данные**. Это также вызывает **performance degradation** во время миграции.

Security risk (дополнительный балл): вся память VM, **включая пароли и ключи**, идёт по сети; без шифрования **man-in-the-middle** может прочитать или изменить её.

**Q37 · Microkernel hypervisors minimize attacks; can we say the same of monolithic ones?**

**Нет.** **Microkernel-based hypervisor** запускает в привилегированном режиме **только необходимые службы** (scheduling, memory, IPC); drivers и management работают в отдельных, менее привилегированных частях. Мало доверенного кода → **малая attack surface**, **strong compartmentalization**, скомпрометированный driver не захватит всё (преимущества со слайда). **Monolithic hypervisor** помещает drivers и многие services **внутрь** привилегированного hypervisor: намного больше привилегированного кода → больше багов → **больше attack surface**, и один скомпрометированный компонент (например, driver) **компрометирует весь hypervisor и все VM**. Monolithic покупает **производительность**, а не уменьшение attack surface. (Та же логика, что microkernel vs monolithic kernel ОС в Chapter I.)

**Q46 · Three similarities of IaaS, PaaS and FaaS**

1. **Все — cloud services на виртуализированной инфраструктуре** в data center провайдера (multi-tenancy).
2. **Все on-demand, elastic и pay-as-you-go**: self-service provisioning, без hardware заранее, оплата по использованию.
3. **Все следуют shared responsibility model**: provider защищает физический уровень; customer всегда отвечает за свои **data и access**.

**Q47 · Three differences of IaaS, PaaS and FaaS**

| | **IaaS** | **PaaS** | **FaaS (serverless)** |
|---|---|---|---|
| **Вы управляете** | OS, runtime, applications, data | Логика приложения и data | **Только functions** |
| **Control vs convenience** | Больше всего control и админ-работы | Средне | Меньше всего control и админ-работы |
| **Scaling and billing** | Scaling настраиваете сами; платите за время работы VM | Платформа масштабирует приложение | Event-driven, scales to zero; **pay per execution** |
| Example | Amazon EC2 | Google App Engine | AWS Lambda |

</div>

## Week 11 Lab: VMware Workstation

| **Task** | **Что показывает** |
|---|---|
| Создать **My-PC** (по умолчанию), **Game-PC** (2 CPUs, 4 GB), **Server-PC** (2 CPUs, 8 GB, диск 100 GB) | «Hardware» виртуальной машины — это просто **настройки**, которые выделяет hypervisor |
| Запустить VM **без ОС** | Она включается, firmware (EFI) пробует disk, CD-ROM и network (PXE) и **не может загрузиться**: hardware без ОС |
| Сделать **snapshot**, изменить RAM, **revert** | Snapshot сохраняет state/configuration VM; revert восстанавливает |
| Установить Windows/Linux + браузер; host и VM рядом | Guest OS ведёт себя как отдельный физический компьютер |

VMware Workstation — это hypervisor **Type 2 (hosted)**: работает поверх Windows/macOS. (Замечание: на слайде default — 2 GB RAM / 1 CPU; новые версии дают Windows 11 VM 4 GB / 2 CPUs.)

## Chapter VII: Security Basics

**Security** = защита **digital assets** (data, software, hardware, networks) от **несанкционированного доступа, повреждения, нарушения работы или кражи**, чтобы системы работали безопасно даже при внутренних ошибках или внешних атаках. *"Security is not just about defense, it is about trust."*

### CIA triad and the OS

| **Pillar** | **Question** | **Значение** | **OS mechanisms** |
|---|---|---|---|
| **Confidentiality** | **Who** | Доступ только у авторизованных людей | File permissions, разделение user/kernel, process isolation (virtual memory), encryption |
| **Integrity** | **What** | Данные остаются точными и меняются только авторизованными источниками | Write protection, **journaling** (ext4, NTFS), checksums |
| **Availability** | **When** | Системы доступны, когда нужны | **Scheduler** (real-time priorities), resource limits, memory management |

ОС — это место, где триада **обеспечивается или подрывается**. Каждый pillar может быть Low или High, что даёт **8 комбинаций** (2³): все low = полная компрометация; все high = balanced resilience ценой высокой стоимости и сложности.

Таблица **8 комбинаций** со слайда (выучите колонку "dominant impact"; из неё Q39 и Q40):

| **C** | **I** | **A** | **Dominant impact** |
|---|---|---|---|
| Low | High | High | **Disclosure** |
| High | Low | High | **Corruption / fraud** |
| High | High | Low | **Disruption** |
| Low | High | Low | Точные данные раскрыты и недоступны; integrity нельзя проверить |
| Low | Low | High | Открытые и изменяемые данные, надёжно раздаются; быстрое распространение порчи и утечки |
| Low | Low | Low | **Total compromise**: читать, менять, нарушать; не восстановить |
| High | Low | Low | Secret data, but corrupted and unreachable; **silent failure** |
| High | High | High | **Balanced resilience; high cost/complexity** |

Правило: dominant impact называется по pillar-ам со значением **low**: low C → disclosure, low I → corruption, low A → disruption.

### Threats

| **Threat** | **Описание** | **Impact** |
|---|---|---|
| **Malware** | Viruses, worms, trojans, ransomware, spyware | Кража (C), порча (I), исчерпание ресурсов (A) |
| **Phishing** | Обманные сообщения, чтобы украсть credentials или запустить код | **Initial access vector** в обход authentication ОС |
| **DoS/DDoS** | Исчерпать ресурсы или bandwidth | Downtime (A) |
| **Man-in-the-Middle** | Перехват связи, чтобы украсть/изменить данные | C и I (например, незашифрованный IPC или трафик) |
| **Insider threats** | Люди с законным доступом злоупотребляют им | Утечки, саботаж изнутри |
| **Privilege escalation** | Использование багов для получения root/admin | **Полная компрометация: все три pillar-а** |

### Authentication and authorization

`Identification (claim) → Authentication: "Who are you?" → Authorization: "What may you do?"`

| **Method** | **Details** |
|---|---|
| **Passwords** | Усиливаются **salting and hashing** (против offline cracking). Brute-force/dictionary attacks → **lockouts, rate limiting, complexity** |
| **MFA** | Два и более **независимых** фактора: то, что вы **знаете** (password), **имеете** (token, smart card), **чем являетесь** (biometrics) |
| **SSO** | Один набор credentials для многих систем. **OpenID Connect (OIDC)** делает **authentication** и построен поверх **OAuth 2.0** — framework для **authorization** (например, "Log in with Google") |

### Access-control models

Применяются **reference monitor** ядра, который проверяет каждый запрос доступа по policy.

| **Model** | **Кто решает** | **Example** |
|---|---|---|
| **DAC** (Discretionary) | **Владелец** | Вы создаёте файл и выбираете, кто может read/write/execute |
| **MAC** (Mandatory) | **Общесистемная policy** (kernel) | Нельзя расшарить файл, если policy запрещает, даже будучи owner |
| **RBAC** (Role-Based) | **Roles** | "HR Manager", "Database Admin": пользователи получают roles, roles получают permissions |
| **ABAC** (Attribute-Based) | **Комбинация attributes** | Отдел + время суток + IP address |

### Tools, cloud, best practices

- **Tools:** firewalls (фильтруют трафик по правилам), antivirus/antimalware, encryption (in transit и at rest), **IDS/IPS** (обнаруживать / также блокировать), **SIEM** (собирать и анализировать логи).
- **Cloud и virtual environments: shared responsibility model** (provider защищает инфраструктуру; пользователи — свои данные и приложения), **VM isolation** (hardening hypervisor против cross-VM атак), **container security** (image scanning, runtime protection).
- **Best practices:** регулярные **updates/patching**, **strong unique passwords** + password managers, **least privilege**, **security awareness training**, **backups с проверенным восстановлением**.

### Вопросы профессора про security

<div class="q">

**Q38 · How virtualization addresses the CIA triad**

- **Confidentiality**: **isolation**. У каждой VM своё address space (shadow tables / EPT) и виртуальные устройства, так что один tenant не читает память или диск другого; **encrypted VMs** сохраняют конфиденциальность даже при компрометации host.
- **Integrity**: hypervisor **контролирует каждую privileged operation**, а **snapshots** позволяют откатиться к known-good state после порчи или malware.
- **Availability**: **live migration** убирает VM с отказывающих или перегруженных hosts, **dynamic resource allocation** и resource limits не дают одной VM забрать всё у других, snapshots/backups дают быстрое восстановление.
- Оговорка: hypervisor становится single point of failure (VM escape, hypervisor vulnerabilities).

**Q39 · High confidentiality, low integrity and availability: dominant risk**

Ответ со слайда: **"secret data, but corrupted and unreachable; silent failure."** Данные остаются секретными, но их можно **незаметно изменить** (низкая integrity), и они могут быть **недоступны, когда нужны** (низкая availability). Худшее — **тишина**: раз ничего не утекает, никто не бьёт тревогу, и владелец продолжает доверять уже испорченным данным. Секретные, но неверные данные бесполезны.

**Q40 · High confidentiality, integrity and availability: dominant risk**

Ответ со слайда: **"balanced resilience; high cost/complexity."** Ни один pillar не слаб, поэтому доминирующий риск — уже не провал CIA, а **цена защиты**: сильные меры по всем трём **дороги и сложны**, а сложность порождает **misconfiguration**. Остаточные риски: **insiders и social engineering** (авторизованный пользователь может обойти технические меры) и самоуспокоенность.

**Q41 · Does authorization address confidentiality?**

**В основном да, но не только.** Authorization решает **"what an authenticated user is allowed to do"** (слайд). Запрет неавторизованного **чтения** защищает **confidentiality**. Но те же permissions управляют **write/modify/delete** (защищая **integrity**) и тем, кто может остановить или использовать сервис (поддерживая **availability**). И authorization зависит сначала от **authentication**: нельзя решать, что кому можно, не зная, кто это.

**Q42 · The logic of salting and hashing**

1. **Hashing**: система никогда не хранит пароль, только **H(password)** от **one-way** функции (лучше медленной: bcrypt, scrypt, Argon2). При login она хэширует введённое и **сравнивает hashes**. При утечке базы атакующий получает hashes, а не пароли.
2. **Оставшаяся проблема**: один и тот же пароль всегда даёт один и тот же hash, поэтому атакующие используют **заранее вычисленные таблицы (rainbow tables)** и словари и взламывают сразу всех с этим паролем.
3. **Salting**: каждый пользователь получает **уникальный случайный salt**, хранящийся рядом с hash, и система хранит **H(salt + password)**. Одинаковые пароли теперь дают **разные hashes**, таблицы бесполезны, и каждый аккаунт надо взламывать **отдельно**.

Слайд: salting и hashing **защищают от offline cracking**; online brute force отражают **lockouts, rate limiting и complexity rules**.

**Q43 · Complementarity of the three authentication methods**

Три метода на слайде: **Password-based → MFA → SSO**, и каждый закрывает слабость предыдущего:

1. **Password-based**: базовый слой; дёшево и привычно. Слабость: можно **угадать, выманить фишингом или «слить»**. (Усиливается salting/hashing, lockouts.)
2. **MFA** добавляет независимые факторы (**know + have + are**), так что **одного украденного пароля уже недостаточно**. Слабость: больше шагов; делать это в каждой системе утомительно.
3. **SSO** централизует authentication: **один сильный login для многих систем** (OIDC поверх OAuth 2.0, например "Log in with Google"). Убирает **password fatigue и reuse** и даёт одно место для применения policy. Слабость: single point of failure, поэтому **защищается MFA**.

Вместе: SSO определяет, **где** вы входите, MFA делает этот вход **сильным**, а пароли остаются **первым фактором**.

**Q44 · RBAC vs ABAC**

- **RBAC (role-based)**: permissions привязаны к **roles** ("HR Manager", "Database Admin"); пользователи получают roles. Задаётся вопрос: *есть ли у роли этого пользователя это permission?* Просто и легко аудировать, но **грубо**: тонкие требования вызывают "role explosion".
- **ABAC (attribute-based)**: доступ решает **policy над комбинацией attributes**: пользователя (department), ресурса (sensitivity), действия и окружения (**time of day, IP address**, device). Пример: «a doctor may read a patient's record only for their own patients, during working hours, from the hospital network». **Тонко и context-aware**, но сложно проектировать и аудировать.
- Одной строкой: **RBAC спрашивает «кто ты (твоя role)?»; ABAC спрашивает «кто, что, когда, где?»**

**Q45 · The logic of shared security responsibility in the cloud**

Безопасность **разделена** между provider и customer: **provider защищает сам cloud** (data centers, hardware, network, hypervisor); **customer защищает то, что кладёт в cloud** (data, identities и access, configuration, applications). **Кто контролирует слой, тот отвечает за его защиту**, поэтому граница сдвигается с service model: в **IaaS** customer ещё и патчит ОС; в **PaaS** provider управляет OS и runtime; в **FaaS/SaaS** provider управляет почти всем. Customer **всегда** отвечает за свои **data и access**; большинство cloud-утечек происходит из-за misconfiguration на стороне клиента.

</div>

### Вопросы для обсуждения из главы

**Q1. Hospital: confidentiality vs availability.** Врачам нужен мгновенный доступ в экстренных случаях, даже offline, но данные очень чувствительны. *Предлагаемый ответ:* не отказываться ни от одного pillar, а **балансировать**. Держать высокую availability для авторизованных врачей (локальный зашифрованный cache или offline-копия, экстренный доступ "break-glass"), защищая confidentiality через **encryption at rest, RBAC, strong authentication и audit logs** каждого экстренного доступа с последующей проверкой. В ситуации жизни и смерти availability может временно получить приоритет, но **accountability** (логирование) заменяет предотвращение, так что confidentiality не просто приносится в жертву.

**Q2. Technical controls vs awareness training.** *Предлагаемый ответ:* строгие меры (MFA, password managers, MAC, RBAC, least privilege) **уменьшают** ущерб от человеческих ошибок, но делают обучение **важнее**, а не менее нужным: phishing — главный initial access vector, и атакуют человека (MFA-fatigue prompts, social engineering, deepfakes). Меры должны по умолчанию защищать пользователей от **предсказуемых** ошибок; обучение готовит к тому, что меры не поймают. **Defense in depth** требует обоих.

## Acronyms and the Surprise Question

<div class="q">

**Q49 · Acronyms**

| **Acronym** | **Stands for** | **Одной строкой** |
|---|---|---|
| **DDoS** | Distributed Denial of Service | Много машин заваливают цель, пока она не станет недоступной (атакует **A**) |
| **MitM** | Man-in-the-Middle | Атакующий перехватывает и может менять связь (атакует **C** и **I**) |
| **SSO** | Single Sign-On | Один набор credentials для многих систем (OIDC на OAuth 2.0) |
| **VMs** | Virtual Machines | Программные компьютеры со своей ОС, которыми управляет hypervisor |
| **EPT** | Extended Page Tables | Аппаратный nested paging Intel: guest physical → host physical |
| **NPT** | Nested Page Tables | Аналог EPT у AMD |
| **IPC** | Inter-Process Communication | Pipes, shared memory, sockets, message queues, semaphores |
| **Mutex** | Mutual Exclusion (lock) | Бинарный lock с owner: один thread в critical section |
| **CRUD** | Create, Read, Update, Delete | Базовые операции с файлами, которые file system даёт приложениям |
| **VFS** | Virtual File System | Слой kernel: много file systems под одним interface |
| **FAT** | File Allocation Table | Простая старая file system Windows/USB; таблица связывает clusters каждого файла в цепочку |
| **NTFS** | New Technology File System | Windows: journaling, encryption, большие файлы, Master File Table (MFT) |
| **APFS** | Apple File System | macOS/iOS: copy-on-write, snapshots, encryption |
| **HDFS** | Hadoop Distributed File System | Big data, разбитые на реплицированные блоки по кластеру |
| **RAID** | Redundant Array of Independent (Inexpensive) Disks | 0 = striping (скорость), 1 = mirroring, 5 = distributed parity |

**Q50 · The surprise question**

Его никто не знает, но по остальным 49 видно, на что он будет похож. Каждый вопрос — одной из пяти форм; потренируйтесь отвечать на каждую:

1. **"Mention and explain"** → список, затем по одному предложению на пункт (Q1, Q21).
2. **"Similarities / differences"** → сравнение из 3 строк (Q3–Q4, Q23–Q24, Q46–Q47).
3. **"Evolution: what each one solved"** → таблица-цепочка (Q5, Q7).
4. **"Explain this statement / do you agree?"** → **займите позицию в первом же предложении**, затем обоснуйте (Q13, Q14, Q25, Q33, Q37).
5. **"Why / is it possible?"** → сначала да/нет, потом механизм (Q8, Q9, Q26, Q32).

Вероятные кандидаты не из списка: allocation methods (contiguous / linked / indexed), RAID 0/1/5, race condition vs livelock, critical-section requirements, IPC mechanisms, Type 1 vs Type 2 hypervisors, DAC vs MAC, обсуждение про больницу. Всё это есть в этом guide.

</div>

## Recap: Chapters I–III (материал midterm)

### Chapter I: OS and system programming

- **OS** = software, управляющее hardware и software ресурсами и предоставляющее общие службы; **посредник между пользователем и hardware**. Не является целью: максимизация прибыли вендора hardware.
- **Пять ролей:** process, memory, file system, device management, user interface.
- **Kernel** управляет ресурсами (CPU, memory). **Monolithic kernel:** все службы в kernel space (быстро, сбой затрагивает всё). **Microkernel:** большинство служб в user space (устойчиво, больше overhead).
- **OS types:** single-user (MS-DOS), multi-user (Linux), batch (IBM OS), real-time (VxWorks, QNX), distributed (Amoeba), embedded, mobile (Android, iOS).
- **System programming** = software, предоставляющее службы другому software или управляющее hardware (kernels, drivers, shells). **System calls:** `fork()`, `exec()`, `open()`.
- **Multiprogramming:** несколько процессов выполняются concurrently за счёт переключения CPU между ними.

### Chapter II: processes and threads

- **Process** = программа в состоянии выполнения. Атрибуты: PID, program counter, state, priority, I/O status.
- **States:** New → Ready → Running → Waiting (I/O) → Terminated. Waiting → Ready, никогда сразу в Running.
- **Zombie:** завершён, но запись остаётся, потому что parent не вызвал `wait()`. **Orphan:** жив, но parent умер.
- **Thread** = наименьшая единица выполнения; "lightweight process", потому что **разделяет memory и открытые файлы** с процессом. Threads делят code, data, heap и files; у каждого **свой stack, registers, PC**.
- Process: изолированный, тяжёлый, медленное переключение, нужен IPC. Thread: общий, лёгкий, быстрое переключение, IPC не нужен.
- Multiprocessing → CPU-bound работа, настоящий parallelism. Threading → I/O-bound работа, responsiveness.

### Chapter III: memory management

- **Goals:** allocation, protection, sharing, optimization. Иерархия: registers → cache → RAM → secondary → tertiary (быстрее = меньше и дороже).
- **Fixed partitioning → internal fragmentation**; **dynamic partitioning → external fragmentation** (решение: compaction). Размещение: first-fit, **best-fit (наименьшая подходящая дыра)**, worst-fit.
- **Paging:** pages (logical) ↔ frames (physical) через **page table**; **решает external fragmentation**; небольшая internal fragmentation. Physical address = frame × page size + offset.
- **Segmentation:** логические единицы переменного размера (function, stack, array); external fragmentation.
- **Virtual memory** с **demand paging**; **page fault** подгружает страницу. Replacement: **FIFO** (самая старая), **LRU** (давно не использованная), **Optimal** (будет использована позже всех, теоретический).
- **Buddy system:** блоки размером степеней 2, деление и слияние (Linux kernel). **Slab:** заранее выделенные caches для объектов kernel.

## Самое важное для экзамена

0. **50 вопросов профессора** (фиолетовые Q-блоки и таблица для тренировки в самом конце). Если мало времени, учите только их.
1. **Directory structures** (single, two-level с MFD/UFD, tree, acyclic graph, general graph), по одному advantage и disadvantage на каждую; acyclic = без cycles, general = cycles → **garbage collection**.
2. **Directory implementation:** linear list **O(n)**, hash table **O(1) average** (collisions → chaining/open addressing, load factor), balanced tree **O(log n)**; 1 000 000 файлов → около 20 проверок.
3. **Allocation methods:** contiguous (быстро, external fragmentation), linked (нет fragmentation, плохой random access), indexed (random access, overhead на index). **Bitmap**: 0 = free, 1 = allocated.
4. **Reliability:** journaling = log **до** применения изменений; RAID 0 striping / 1 mirroring / 5 parity; **VFS** = много file systems под одним interface.
5. **Time-slicing is a policy, context switching is a mechanism**; в Waiting → Ready и New → Ready context switch **нет**.
6. **Race condition vs deadlock vs starvation vs livelock** (сводная таблица: blocked? state? permanent?). `counter++` = read-modify-write → lost update.
7. **Четыре условия Coffman**: нарушь одно → нет deadlock (resource ordering, acquire-all-at-once). Требования к critical section: **mutual exclusion, progress, bounded waiting**.
8. **Mutex (один принтер, ownership) vs semaphore (3 принтера, N permits, no ownership) vs condition variable (спать до готовности)**. IPC: pipes (в одну сторону, родственные процессы), **shared memory (самая быстрая, нужен semaphore)**, sockets (двунаправленные, между машинами).
9. **Parallelism** ⊆ **concurrency**. User-level vs kernel-level threads; Many-to-One / One-to-One / Many-to-Many.
10. **Hypervisor Type 1 (bare-metal) vs Type 2 (hosted)**; full virtualization vs **paravirtualization (hypercalls)** vs hardware-assisted (CPU traps); **shadow page tables / EPT / NPT**.
11. Таблица **VMs vs containers**; Docker vs Kubernetes (pods, nodes, services, controllers); **IaaS (EC2) / PaaS (App Engine) / FaaS (Lambda)**; live migration (vMotion); VM escape, side channels (Spectre/Meltdown).
12. **CIA = who / what / when** с механизмами ОС; **authentication vs authorization**; факторы MFA; SSO с OIDC на OAuth 2.0; **DAC / MAC / RBAC / ABAC** и **reference monitor**; shared responsibility model.

## Тренировка в последнюю ночь: 50 вопросов, 50 ключей

> **Как тренироваться**
> Закройте правую колонку. Прочитайте вопрос, произнесите ответ вслух, затем проверьте ключ. Ключ — это тезис; полный ответ — в Q-блоке соответствующей главы.

| **Q** | **Вопрос (кратко)** | **Что сказать первым** |
|---|---|---|
| 1 | Access methods: advantages | Sequential = просто, быстро весь файл; direct = любая запись за один шаг; indexed = быстрый поиск по ключу |
| 2 | Access methods: disadvantages | Sequential = долго до середины; direct = fixed records, random-access device; indexed = место под index + поддержка |
| 3 | Tree / acyclic / general: сходства | Иерархия от root; path names + current dir; группировка, одно имя в разных dirs |
| 4 | … различия | Sharing (нет / links / любые links); cycles (невозможны / запрещены / разрешены); deletion (простое / ref count / garbage collection) |
| 5 | Эволюция logical structures | Collisions → users (two-level) → grouping (tree) → sharing (acyclic) → flexibility (general) |
| 6 | Garbage collection в general graph | Cycles держат ref counts выше 0 → недостижимые файлы не освобождаются → mark от root, освободить остальное |
| 7 | Эволюция implementation | Linear O(n) → hash O(1) avg (collisions, нет порядка) → B-tree O(log n), sorted |
| 8 | O(1) при load factor 1 | Cost O(1 + α); α = 1 → около 2 шагов → всё ещё константа |
| 9 | More items than slots? | Chaining да (α > 1); open addressing нет (α ≤ 1) |
| 10 | Chaining vs open addressing | Chaining: список на slot. Open addressing: probe следующего свободного slot в массиве |
| 11 | Load factor vs load balancing | Число (items ÷ slots) против действия (распределить работу по ресурсам) |
| 12 | Зачем VFS | Много file systems под одним interface: единые вызовы, mount многих, расширяемость, общие caches |
| 13 | Directory = engine? | Не согласен, наоборот: directory = interface, file system = engine (слайд) |
| 14 | Parallel ⇒ concurrent | Один момент означает пересечение; один core чередует без parallelism; parallelism ⊆ concurrency |
| 15 | Один thread, один core | Нет: нужно ≥ 2 пересекающихся задач |
| 16 | Concurrency vs parallelism | Dealing with (структура, хватает одного core) против doing (одновременно, multicore) |
| 17 | Preemptive policy, quantum | ОС забирает CPU по таймеру; не даёт монополию; малый quantum = overhead, большой = плохой отклик |
| 18 | Context switch при preemption? | Да, всегда; но и при block/yield/exit, так что не только |
| 19 | Почему Running ↔ Ready | Только Running держит CPU, только Ready может его взять |
| 20 | Сходства challenges | Shared resources без координации; timing-dependent, non-deterministic |
| 21 | Coffman conditions | Mutual exclusion, hold and wait, no preemption, circular wait: нарушь одно |
| 22 | Fairness и aging | Fairness = каждый получает очередь (FIFO); aging = priority растёт с ожиданием |
| 23 | Mutex/semaphore: сходства | Оба защищают critical sections; оба atomic + blocking (оба могут дать deadlock) |
| 24 | Mutex/semaphore: различия | 1 владелец vs N permits; owner vs no owner (signaling, IPC) |
| 25 | Concurrency/parallelism в RAM | Согласен: много процессов в памяти и shared memory; cores обращаются к RAM в один момент |
| 26 | Deadlock в CPU scheduling | Нет: CPU preemptible → starvation, а не deadlock |
| 27 | VM vs container | Свой kernel на hypervisor vs общий host kernel |
| 28 | Full virtualization | Unmodified guest, traps + binary translation, shadow tables |
| 29 | Paravirtualization | Modified guest, hypercalls, быстро |
| 30 | Hardware-assisted | VT-x/AMD-V, CPU сам делает trap (VM exit), EPT/NPT |
| 31 | Shadow page table | Таблица hypervisor GVA → HPA в MMU; работает без EPT, даёт isolation |
| 32 | Без shadow table? | Да: EPT/NPT, двумерный walk в hardware |
| 33 | Без EPT/NPT/shadow | Верно: GPA — иллюзия; что-то должно переводить GPA → HPA |
| 34 | Shadow table = shadow copy? | В этом курсе да (слайд 20); вне курса shadow copy = техника backup |
| 35 | Зачем cloud при virtualization | Virtualization = engine, cloud = factory: pooling, elasticity, migration |
| 36 | Риски live migration | Network connectivity; синхронизация memory state (+ performance; MitM по памяти в пути) |
| 37 | Monolithic hypervisor тоже безопасен? | Нет: больше привилегированного кода = больше attack surface, один баг владеет всеми VM |
| 38 | Virtualization и CIA | C = isolation, encrypted VMs; I = контроль hypervisor, snapshots; A = migration, resource limits |
| 39 | H / L / L | Silent failure: секретные данные, испорченные и недоступные |
| 40 | H / H / H | Balanced resilience; высокая стоимость и сложность |
| 41 | Authorization = confidentiality? | В основном, но также integrity (write) и availability; сначала нужна authentication |
| 42 | Salting and hashing | Хранить H(salt + password); hash = нет plaintext; salt = нет rainbow tables, взлом по одному |
| 43 | Три auth methods дополняют | Password (база) → MFA (украденного пароля мало) → SSO (один сильный login под защитой MFA) |
| 44 | RBAC vs ABAC | Решает role vs комбинация attributes (user, resource, time, IP) |
| 45 | Shared responsibility | Provider защищает cloud, customer — содержимое; граница двигается с IaaS/PaaS/FaaS |
| 46 | IaaS/PaaS/FaaS: сходства | Виртуализированный cloud; on-demand pay-as-you-go; shared responsibility |
| 47 | … различия | Чем управляете; control vs convenience; scaling/billing (EC2 / App Engine / Lambda) |
| 48 | Journaling vs cache buffer | Safety (log до применения, на диске) vs speed (копии в RAM) |
| 49 | Acronyms | См. таблицу Q49 |
| 50 | Surprise | Узнать форму вопроса; сначала позиция, потом обоснование |
