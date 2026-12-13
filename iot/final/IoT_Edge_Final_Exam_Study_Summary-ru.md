# Final Examination Study Guide

<style>h2:first-of-type { break-before: avoid; page-break-before: avoid; }</style>

**IoT / Edge Computing** · Topics 1–6

## TOPIC 1 | Introduction to Edge Computing

### 1.1 From cloud-centric IoT to edge computing

**Cloud-centric IoT:** **данные с sensors отправляются в удалённый cloud для обработки и принятия решений.**

**Сильные стороны cloud:**

- большое storage
- высокопроизводительные вычисления
- глобальная analytics
- централизованное management

**Edge computing:** **отдельные computation и preprocessing** выполняются **рядом с местом, где возникают данные**.

**Обработка только в cloud** может добавить:

- network traffic
- задержку связи
- зависимость от internet connectivity
- нагрузку на cloud
- передачу чувствительной сырой информации

Однако **cloud processing** остаётся уместной для таких задач, как **исторические отчёты и крупномасштабная analytics**.

**Центральная идея:** не всегда надо перемещать все данные к вычислениям. Когда это полезно, переносите выбранные вычисления к данным.

### 1.2 Five motivations for edge computing

| **Motivation** | **Почему важно** | **Пример из лекции** |
|---|---|---|
| **Latency** | Сократить время отправки данных и возврата команд. Всё равно нужно время на локальные вычисления | Избежание столкновения робота или реакция на перегрев машины |
| **Bandwidth** | Уменьшить upstream-трафик, отправляя только выбранную информацию | 100 камер по 5 Mb/s = 500 Mb/s сырого трафика |
| **Privacy** | Меньше отправлять чувствительные сырые данные из локальной среды | Обрабатывать видео локально и отправлять только число людей (occupancy count) |
| **Resilience / connectivity** | Критичные локальные функции продолжают работать при обрыве удалённой сети | Локальная тревога работает, когда cloud dashboard недоступен |
| **Communication / energy** | Можно сэкономить ресурсы передачи, учитывая энергию, нужную для локальных вычислений | Локальная фильтрация и передача только alerts |

Edge может снизить latency и внешнюю передачу

→ но это не гарантирует автоматически real-time работу, privacy или reliability.

Локальная обработка может требовать **CPU, memory, power, обслуживания software и надёжного hardware**.

### 1.3 Three ways to reduce transmitted data

**Filtering:** убрать ненужные или недействительные измерения до следующего шага.

**Aggregation:** объединить много наблюдений в сводку (например, шестьдесят показаний в среднее за минуту).

**Event extraction:** создать сообщение, когда происходит значимое событие (например, HIGH TEMPERATURE).

Сгенерированные данные ≠ переданные данные

→ камера всё равно генерирует сырое видео, даже если загружаются только подсчёты.

### 1.4 Computing continuum and terminology

| **Layer / term** | **Типичная роль или значение** |
|---|---|
| **Device** | У физического источника: sensing, простая фильтрация, проверка порогов и прямое управление; обычно ограниченные ресурсы. |
| **Edge** | Близкий gateway, industrial PC, smart camera или server: filtering, event detection, локальная analytics и действия. |
| **Fog** | Промежуточная многоуровневая распределённая обработка/хранение между devices и cloud. |
| **Cloudlet** | Близкий cloud-подобный вычислительный ресурс, обслуживающий ближе к пользователям/devices. |
| **Cloud** | Удалённая централизованная инфраструктура: долгое хранение, training, анализ по всем площадкам и management. |
| **MEC** | Multi-access edge computing; обработка рядом с сотовой access network, например у базовой станции. |

«Edge» описывает роль обработки и близость, а не конкретную форму hardware

→ подключать devices ＋ выполнять edge computation, или и то и другое.

Industrial PC может быть edge node, когда выполняет локальный анализ.

### 1.5 Standard edge-processing pipeline

`DATA GATHERING → PREPROCESSING → COMPUTATION / DECISION → LOCAL STORAGE → OUTPUT / ACTION`

- **Data gathering:** получать показания от sensors, PLCs, камер или сообщения.
- **Preprocessing:** декодировать сообщение, распарсить JSON, очистить неверные значения, нормализовать единицы или агрегировать данные.
- **Computation/decision:** порог, среднее, правило, event detection, anomaly detection или анализ изображения.
- **Local storage:** при необходимости сохранять последние показания, события, buffers, конфигурацию или cache.
- **Output/action:** отправить команду actuator, локальную тревогу, сообщение в cloud, обновление dashboard или несколько сразу.

### 1.6 How to decide where a task belongs

| **Decision factor** | **Question** | **Likely placement** |
|---|---|---|
| **Response time** | Нужен ли результат немедленно? | Device или edge для критичного быстрого управления |
| **Data volume** | Создают ли сырые данные большой непрерывный трафик? | Edge preprocessing/filtering для объёмных сигналов |
| **Privacy** | Должна ли чувствительная информация оставаться локально? | Локальный анализ; загружать производные результаты, если этого достаточно |
| **Connectivity** | Должна ли функция работать без internet? | Device/edge для обязательной автономной работы |
| **Compute and storage** | Справится ли близкое hardware с задачей? | Cloud, если нужные ресурсы превышают локальные |
| **Energy/resources** | Окупают ли локальные вычисления энергию/стоимость? | Баланс CPU, network, storage и energy |

Одна система может использовать **несколько мест**:

- **device** читает вибрацию
- **edge node** обнаруживает опасность и останавливает оборудование
- **cloud** хранит данные за годы и сравнивает площадки

Различайте real-time и non-real-time задачи.

### 1.7 Architecture requirements and limitations

**Практические требования:**

- способность реагировать
- поддержка разнородных devices
- cloud connectivity
- scalability
- device management
- security
- оптимизация ресурсов

**Trade-offs:**

- больше локальной обработки может требовать более мощного hardware
- распределённые nodes усложняют management
- filtering требует аккуратно решать, что выбросить
- локальный software должен оставаться надёжным

## TOPIC 2 | Edge Gateways and Event-Driven Processing

### 2.1 Gateway as a role, not a specific device

**Basic gateway:** соединяет devices/networks и пересылает информацию; может связывать протоколы почти без прикладной логики.

**Edge gateway:** **connectivity + computation**

- подключает и интерпретирует информацию от devices
- выполняет локальную обработку и может порождать локальные действия

**Возможное hardware:**

- industrial gateway
- industrial PC
- embedded Linux computer
- компьютер класса Raspberry Pi

Gateway даёт управляемую границу между разнородными devices (PLCs, wireless sensors, IP-камеры) и приложениями.

**Связь может идти в обе стороны:**

- device → cloud (**uplink**)
- cloud/application → gateway → actuator (**downlink**)

### 2.2 Protocol translation, data translation and normalization

**Protocol translation:** меняет то, **как системы общаются**.

- Пример: чтение регистров Modbus RTU и публикация через MQTT

**Data translation:** меняет то, **как сырая информация представлена или интерпретируется**.

- Пример: значение регистра 237 со scale 0.1 превращается в 23.7°C в JSON

**Normalization:** делает информацию от разных devices согласованной: имена, единицы, масштаб, timestamps или структуры данных.

**Типичный uplink:**

- прочитать industrial device → декодировать регистры → scale/normalize значения → собрать JSON → опубликовать по MQTT/HTTP

**Типичный downlink:**

- получить команду приложения → разобрать JSON/command → преобразовать в протокол device → отправить контроллеру

**Протоколы на стороне devices:** Modbus, BACnet, OPC UA, KNX и DALI.

**Интерфейсы в сторону cloud:** MQTT и HTTP/HTTPS.

На локальных интерфейсах gateway может также использовать Ethernet, Wi-Fi, serial, BLE или Zigbee.

### 2.3 Gateway software functions

- Проверять, фильтровать и агрегировать измерения перед пересылкой, а не слать всё без изменений
- Применять правила событий и локальные действия управления; логировать события и давать статус работы
- Использовать модульные компоненты: device drivers, protocol adapters, data translators, rule engines и device registries
- **Containerization** может упаковывать код приложения, runtime и библиотеки для deployment, обновления и isolation; доступные ресурсы hardware всё равно ограничивают, что может крутить gateway
- Конфигурация — тоже данные: thresholds, topics, mappings и правила управления надо безопасно хранить, проверять и восстанавливать

### 2.4 Measurements, conditions, states and events

| **Concept** | **Значение** | **Example** |
|---|---|---|
| **Measurement** | Наблюдаемое числовое или категориальное значение | temperature = 31.8°C |
| **Condition** | Результат проверки правила на входе | temperature превышает заданный предел |
| **State** | Текущая интерпретированная ситуация, которую хранит система | machine = OVERHEATED |
| **Event** | Значимое происшествие, переход или изменение | OVERHEAT_STARTED at 14:32:08 |

**Measurements могут поступать непрерывно; events избирательны.**

Event не обязан быть ошибкой — значимы могут быть и:

- открытие двери
- повторное подключение device
- завершение job

### 2.5 Event-processing pipeline

`INPUT → EVALUATE CONDITION → CHECK / UPDATE STATE → DETERMINE EVENT → SELECT RESPONSE / OUTPUT`

- **Input: получить** значение или опубликованное MQTT-сообщение **→ decode → normalize**
- **Evaluate: сравнить** с порогом, правилом или составным условием
- **State:** при необходимости помнить предыдущее состояние, прошедшее время или недавние наблюдения
- **Event:** публиковать значимое изменение состояния, например OVERHEAT_STARTED, а **не** сообщать новое событие на каждый HIGH sample
- **Response: записать** INFO, **уведомить** при WARNING или **принять быстрое локальное действие** плюс уведомление при CRITICAL, когда это оправдано

### 2.6 Stateless and stateful event processing

**Stateless processing:** использует **только текущий вход**.

Пример: T > 35°C → HIGH

**Просто,** но шумные значения около порога могут **вызывать многократное переключение**.

**Stateful processing:** использует текущий вход **плюс запомненную информацию** — предыдущее условие, прошлое состояние, длительность или недавние samples.

| **Mechanism** | **Main principle** | **Правило/пример из лекции** |
|---|---|---|
| **Hysteresis** | Разные пороги ON и OFF; между порогами сохраняется текущее состояние | ON при T ≥ 35°C; OFF при T ≤ 33°C; при 34°C оставить прежнее состояние |
| **Persistence** | Условие должно оставаться true минимальное время | T > 35°C непрерывно 10 секунд до срабатывания |
| **Debouncing** | Принимать переход digital input только после того, как он стабилен | Door OPEN должен оставаться стабильным некоторое время |
| **Missing heartbeat** | Обнаружить событие, потому что ожидаемый отчёт не пришёл | Ожидается каждые 30 s; alert, если нет сообщения 90 s |
| **Rate of change** | Обнаружить необычно быстрое изменение ещё до фиксированного предела | Temperature растёт > 5°C за 30 s |
| **Time window** | Интерпретировать группу недавних наблюдений/событий | Три неудачных запуска за пять минут |
| **Compound condition** | Объединить несколько логических требований | Высокая temperature вместе с другим значимым условием |

**Почему нужно предыдущее состояние:**

- Пример hysteresis: при 34°C новое состояние OFF, если раньше было OFF; остаётся ON, если раньше было ON

### 2.7 From event to action

**State transition:** изменение вроде CLOSED → OPEN может один раз породить DOOR_OPENED.

**Rule engine:** проверяет правила вида WHEN condition THEN action, возможно с учётом состояния, времени и порогов.

**Event detection и event response** разделены:

- обнаружение HIGH temperature само по себе не определяет, логировать, предупреждать или включать actuator
- инженеры выбирают реакцию под приложение

Если много событий относятся к одной проблеме, gateway может использовать hysteresis, persistence, deduplication, cooldown или aggregation, чтобы избежать **event storms**.

### 2.8 Operational considerations

- Если sensor перестал отчитываться, обнаружить missing heartbeat и пометить его данные как unavailable.
- Если пропал internet, продолжать важные локальные решения и буферизовать информацию для более поздней передачи, если настроено.
- Если gateway перезапустился, восстановить важные правила и рабочее состояние, а не только перезапустить software.
- Если actuator не отвечает, проверить его acknowledgement или ожидаемое физическое состояние и поднять alert.

## TOPIC 3 | Local Storage at Edge

### 3.1 Why store data at the edge?

- Edge gateway умеет CONNECT → PROCESS → STORE → ACT
- **Processing** отвечает на вопрос «что это значение значит сейчас?»
- **Storage** сохраняет выбранную информацию для последующего чтения, аудита, истории или восстановления
- Локальное storage помогает при прерывистой или отсутствующей связи с cloud
- Данные можно держать рядом с источником и передать позже при необходимости
- Приложение само должно записать нужную информацию в persistent storage
- Edge storage ограничено CPU, RAM, disk, power и I/O
- Работа со storage конкурирует с нагрузкой связи и обработки событий

### 3.2 Temporary memory versus persistent storage

| **RAM / temporary data** | **Persistent local storage** |
|---|---|
| Для немедленной обработки и переменных | Для записей, которые надо получить позже |
| Обычно volatile; значения приложения могут пропасть после выхода/перезапуска | Сохраняется на SSD, HDD, flash, SD card или в filesystem/database |
| Очень быстрая, обычно меньший объём | Обычно больший объём, с затратами disk I/O |
| Пример: temperature = 9.1 в Python | Пример: строка в edge_data.db |

**Buffer:** временное хранилище для данных, ждущих следующей операции или отложенной передачи.

**Persistent не значит, что данные нельзя потерять:**

- storage hardware может отказать
- файлы можно случайно удалить

### 3.3 File, object and database storage

| **Approach** | **Лучшее применение / свойства** |
|---|---|
| **Text or CSV file** | Простые append-only логи; удобно читать в Excel; структурированный поиск менее удобен |
| **JSON** | Представление данных для структурированных сообщений; JSON-текст можно записать в файл, но JSON сам по себе не database |
| **Object storage** | Хранит data objects (image, video, file) плюс metadata и object key/identifier |
| **Relational database** | Хранит структурированные записи в таблицах; queries, filtering, добавление, обновление и удаление строк |
| **SQLite** | Лёгкая локальная relational database в одном файле .db; без отдельного database server; запросы на SQL |

- Строки и столбцы CSV делают логи читаемыми человеком
- Database предпочтительна, когда нужны повторные запросы
  - Пример: приложение постоянно спрашивает «Show all HIGH records from device CR03»

### 3.4 Tables, rows, columns and metadata

**Table:** набор записей с одинаковой структурой данных (например, readings)

**Row:** одно сохранённое наблюдение или запись

**Column:** одно свойство каждого наблюдения (timestamp, device, temperature или event)

**Metadata:** информация, описывающая измерение: device ID, timestamp, type, unit и status label

- без них сохранённое значение вроде 9.1 трудно интерпретировать
- timestamps позволяют упорядочивать записи и находить показания за период
- идентификатор device позволяет отнести записи к правильному источнику

### 3.5 SQLite and SQL fundamentals

**Типичный поток:**

`MQTT payload (bytes) → decode to text → json.loads() into a Python dictionary → read device and temperature → calculate NORMAL/HIGH event → insert record into SQLite → optionally issue FAN ON/OFF command`

| **SQL operation** | **Purpose / example** |
|---|---|
| **CREATE TABLE** | Создать таблицу и её поля. |
| **INSERT INTO** | Записать новую строку в базу. |
| **SELECT** | Получить сохранённые записи. |
| **WHERE** | Отфильтровать записи по условию. |
| **ORDER BY** | Отсортировать результат (например, сначала новые). |

**Пример schema:**

```sql
readings(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  timestamp TEXT NOT NULL,
  device TEXT NOT NULL,
  temperature REAL NOT NULL,
  event TEXT NOT NULL
)
```

Пример query: `SELECT * FROM readings WHERE event = 'HIGH' ORDER BY timestamp DESC`

### 3.6 Storage capacity and retention

У edge device конечная ёмкость.

Прежде чем решать, как долго хранить информацию, оцените число записей и байты.

**Retention policy:** правило, сколько записи остаются локально и что делать с просроченными: хранить, удалять или архивировать.

| **Storage policy** | **Trade-off** |
|---|---|
| **Store every reading** | Самая полная история, самый быстрый рост storage. |
| **Store events only** | Очень маленький лог, но история нормальных измерений теряется. |
| **Store recent normal readings + important events** | Баланс прослеживаемости и расхода storage. |

**Примеры retention policy:**

- хранить сырые показания 24 часа
- выбранные события — семь дней
- последние 10 000 записей

Выбирайте policy по нуждам мониторинга, аудита и доступной ёмкости.

## TOPIC 4 | Cloud–Edge Collaboration

### 4.1 Collaboration beyond forwarding

**Cloud–edge collaboration:** координация распределённых приложений между edge и cloud, включающая **пересылку сырых данных + data exchange, task execution и management**.

**Типичная архитектура:**

`local devices → local MQTT broker → edge processing → local database / cloud connector → cloud ingestion → cloud processing and storage → dashboard / management`

| **Part** | **Главная ответственность** |
|---|---|
| **Local devices** | Производят измерения и сигналы прямого управления |
| **Edge application** | Обрабатывает данные devices, создаёт события, реагирует локально и сохраняет выбранные записи |
| **Cloud connector** | Готовит и передаёт выбранную информацию в cloud services |
| **Cloud ingestion** | Принимает, идентифицирует и проверяет входящие сообщения; точка входа в дальнейшую cloud-обработку |
| **Cloud analytics / dashboard** | Объединяет информацию с площадок; хранит историю и показывает централизованные представления |

### 4.2 Data exchange patterns

| **Exchange** | **Значение** | **Типичное применение** |
|---|---|---|
| **Push** | Edge сам инициирует отправку в cloud | Плановый отчёт или уведомление о событии |
| **Pull** | Cloud запрашивает конкретный элемент у edge | Получить выбранные сохранённые записи при необходимости |
| **Periodic** | Отправка по расписанию | Статус через фиксированный интервал |
| **Event-based** | Отправка при значимом условии | Событие высокой temperature |
| **On-demand** | Отправка в ответ на конкретный запрос | Cloud просит недавнюю историю |

**Data contract:** согласованные структура и смысл общих сообщений:

- пример: site ID, device ID, timestamp, measurement name, unit и value
- разные площадки могут использовать одно и то же локальное имя device (machine01)
- поэтому центральному сервису нужны site identifier и device identifier, чтобы не смешать данные разных машин

| **Timestamp** | **Что описывает** |
|---|---|
| **Measurement time** | Когда sensor наблюдал значение. |
| **Edge receive time** | Когда edge gateway его получил. |
| **Cloud ingestion time** | Когда cloud service его получил. |

- разница во времени возникает, потому что обработка и сеть занимают время
- вид из cloud может временно отставать от записей edge
- приемлемо ли это — зависит от приложения

### 4.3 Three collaboration forms

**Data collaboration:**

- обмен выбранными записями
- сводки или синхронизированная информация между местами

**Computation collaboration:**

- разделить приложение на локальные и удалённые задачи или offload выбранные задачи

**Management collaboration:**

- координировать развёрнутый software, конфигурации, версии и статусы по edge-площадкам

### 4.4 Task partitioning, dependencies and parallelism

**Task partitioning:** **разделить** приложение на задачи, **выполняемые в разных местах**.

**Task dependency:** задаче B **нужен результат** задачи A, **прежде чем B может начаться**.

**Serial execution:** задачи идут одна за другой, каждый этап **ждёт предыдущий**.

**Parallel execution:** независимые задачи могут перекрываться; ограничения зависимостей всё равно действуют.

**Data reporting против computation offloading:**

- **reporting** отправляет результат, посчитанный локально
- **offloading** отправляет входные данные задачи удалённому процессору, чтобы тот посчитал результат

### 4.5 Offloading delay calculation

**Local time** = local computation time

**Remote time** = upload time + remote queue time + remote computation time + result-return time

Offloading быстрее, когда **общее** remote time меньше local time, а не просто когда быстрее само вычисление в cloud.

**Пример**

| **Данные** | **Local time** | **Remote time** | **Что быстрее** |
|---|---|---|---|
| Input upload 60 ms; queue 15 ms; compute 45 ms; return 25 ms | 220 ms | 60 + 15 + 45 + 25 = 145 ms | **Remote** |
| Input upload 260 ms; остальные времена те же | 220 ms | 260 + 15 + 45 + 25 = 345 ms | **Local** |

**Пример break-even:**

- queue + compute + return = 85 ms, local = 220 ms
- remote быстрее только когда upload time < 135 ms
- при 135 ms оба занимают 220 ms

**Offloading** должен также учитывать:

- network capacity
- privacy
- стоимость связи
- доступность локальных ресурсов
- deadlines приложения
- стоимость cloud

**Full offloading** выполняет задачу удалённо; **partial offloading** делит крупную задачу между местами.

### 4.6 Centralized management and configuration

**Data plane:** поток обычной рабочей информации — измерения, события и обработанные результаты.

**Management plane:** административная информация — конфигурация, инструкции deployment и сообщаемый статус приложений.

**Desired configuration:** настройки, которые cloud management хочет видеть на каждой edge-площадке.

**Reported configuration:** настройки, которые площадка использует сейчас. Они могут временно отличаться, пока обновление не применено.

**Version identifiers** различают ревизии конфигурации.

- Компания может задавать разные thresholds или интервалы отчётности для разных площадок, а не заставлять всех использовать одинаковые настройки

**Data copy:** cloud хранит копию выбранных edge-записей.

**Aggregation:** cloud получает сводки, созданные на edge, — они не идентичны сырым edge-записям.

**Synchronization:** связанная информация на edge и cloud поддерживается согласованной по правилам приложения; из-за задержек возможны кратковременные расхождения.

### 4.7 Industrial applications discussed in the lecture

| **Example** | **Акцент collaboration** |
|---|---|
| **3M manufacturing** | Объединяет локально собранную производственную информацию с cloud analytics и более широкими информационными сервисами |
| **SGS wind turbine monitoring** | Сбор/обработка на edge; мониторинг в cloud; использование cloud storage для разных типов информации |
| **Procter & Gamble (P&G)** | Согласованный deployment приложений и конфигурация на нескольких производственных площадках |
| **CNC equipment research example** | Gateway собирает и интерпретирует промышленные данные, далее cloud ingestion, storage и производственные приложения |
| **KubeEdge** | Framework для cloud-управления edge-приложениями и работы/взаимодействия с devices на стороне edge |

- Централизованное management может управлять тем, где развёрнут software,
- а real-time обработка и взаимодействие с devices продолжаются локально

## TOPIC 5 | Reliable IoT and Edge Systems

### 5.1 Define the required service

**Required service:** **реальная функция, нужная пользователям**, при **заданных условиях и допустимом прерывании**.

**Reliability:** работа сервиса **без отказов** в течение **заданного периода**.

**Availability:** доля времени, когда требуемый сервис можно использовать.

- зависит от времени восстановления

**Пример:**

- availability 99.9% за 30 дней допускает около 43.2 минуты недоступности (0.001 × 30 × 24 × 60)
- разные сервисы требуют разных целей
- критичному контроллеру сортировки может нужна более строгая цель, чем историческому dashboard

### 5.2 Identify risks and dependencies

**Failure mode:** способ, которым компонент или сервис может отказать (например, scanner перестал давать данные).

**Effect:** последствие этого отказа для требуемой работы.

**FMEA:** Failure Mode and Effects Analysis

- перечислить возможные отказы, их эффекты, severity и подходящие действия

**Failure dependency:** компонент или ресурс, нужный другой функции для работы.

**Common-cause failure:** **одна общая неисправность затрагивает несколько компонентов**, например два gateway на одном источнике питания, sensor, сети или с одной ошибочной конфигурацией.

| **Term** | **Главная цель** |
|---|---|
| **Fail-safe** | При неисправности перейти в заданное safe state; какое состояние безопасно, зависит от физической системы и оценки опасностей |
| **Fail-operational** | Продолжать требуемую функцию, несмотря на заданные отказы |

- Два gateway не создают автоматически независимую защиту
- Проверьте общие power, network, sensor, охлаждение, конфигурацию и другие зависимости

### 5.3 Recovery objectives: RTO and RPO

**Recovery Time Objective (RTO):** как быстро требуемый сервис должен вернуться после прерывания.

- Пример: восстановить сортировку за две минуты.

**Recovery Point Objective (RPO):** какая потеря недавно сохранённой информации допустима.

- Пример: можно потерять не более 30 секунд последних записей.

Различие:

- **RTO** измеряет **время восстановления сервиса**
- **RPO** измеряет **допустимую потерю данных**
- это разные вещи, даже если система быстро вернулась к работе

### 5.4 Recovery is more than a restart

`FAILURE → DETECT → RESTART / TAKE RECOVERY ACTION → RESTORE REQUIRED STATE → RECONCILE → VERIFY REQUIRED SERVICE`

**Process supervisor:** следит за software-процессом и может перезапускать его по заданной policy.

- сам по себе не устраняет причину неисправности

**Watchdog timer:** ждёт регулярных сигналов «alive»; если сигналов нет слишком долго,

- может вызвать reset или действие восстановления
- не может починить сломанный физический sensor

**Application-state checkpoint:** сохранённая информация, нужная для правильного продолжения:

- режим работы
- версия конфигурации
- последняя подтверждённая единица работы и другое значимое состояние

**Запущенная программа — ещё не восстановленный сервис.**

После перезапуска проверьте правильный режим работы, состояние device, состояние данных и реальный выход.

### 5.5 Logical operations and reconciliation

- У logical work item должен быть **стабильный identifier**
  - отслеживать, requested он, pending, uncertain или confirmed
- Если нет acknowledgement, **не создавайте вслепую новую операцию**
  - проверить, завершилась ли исходная
  - повторить/разрешить тот же logical item, когда уместно
- **Reconciliation** сравнивает сохранённое состояние с проверенными реальными результатами (authoritative evidence) и решает, какие задачи можно безопасно продолжить
- **Не повторяйте все физические действия после отказа:**
  - уже выполненную сортировку или actuation можно сделать дважды
  - idempotent операции записи в software
  - non-idempotent физические действия требуют других мер защиты

**Пример из лекции:** уже отсортированную и подтверждённую посылку не надо сортировать снова; посылка, чья сортировка не подтверждена, остаётся uncertain, пока не проверены evidence.

### 5.6 Failover, backup readiness and split-brain

**Failover:** **процесс переключения работы** с отказавшего primary-компонента на backup.

**Takeover:** backup принимает на себя нужные рабочие обязанности, когда это разрешено.

**Primary–backup:** обычно приложение выполняет primary; standby готов восстановить требуемый сервис после отказа.

**Standby требует:**

- совместимый software/конфигурацию
- нужные данные и состояние
- доступ к devices/сети
- подходящие ресурсы и надёжное питание

**Automatic failover требует:**

- обнаружения отказа
- согласованной передачи полномочий

**Split-brain:**

- два gateway оба считают себя primary и могут отдавать конфликтующие команды управления
- предотвращают, гарантируя, что действительные полномочия управления есть только у одного gateway
- при необходимости исключают бывший primary

### 5.7 Other reliability mechanisms

**Adaptive data replication:**

- реплицировать выбранную информацию на backup по важности и нуждам восстановления
- критичные события могут обрабатываться иначе, чем рутинные измерения

**Reliability-aware workload management:**

- перед назначением вычислений учитывать загрузку hardware, temperature, deadline задачи и характеристики сети
- большие нагрузки могут повышать нагрев и износ

**Shadow device:** логический интерфейс device, способный переключиться на подходящее проверенное физическое устройство, например резервный temperature sensor.

**Fault-injection testing:**

- намеренно внести контролируемую неисправность
- наблюдать систему и подтвердить ожидаемый результат сервиса evidence

**Примеры тестов:**

- **Внести неисправность:** остановить приложение primary gateway или прервать связь между gateway
- **Проверить:** takeover backup-ом, восстановление сортировки, требуемое время восстановления и отсутствие двух одновременно активных контроллеров

### 5.8 What proves successful recovery?

- Требуемый **end-to-end** сервис снова работает правильно, а не просто запустился backup-процесс.
- Восстановленное состояние соответствует реальной системе, а uncertain работа разрешена без дублирующих действий.
- Recovery objectives выполнены, и нет конфликтующих primary-контроллеров, отдающих команды.

## TOPIC 6 | Edge AI for Analytics and Monitoring

### 6.1 Monitoring, rules and AI inference

**Monitoring:** наблюдает и показывает измерения или состояния.

**Rule-based analytics:** использует заданные условия (например, temperature > 8°C → alert). Само по себе это не AI model inference.

**AI analytics:** учит паттерны из данных и выдаёт классы, предсказания или anomaly scores.

**Decision logic:** интерпретирует AI score или результат правила и решает, какой alert или действие выполнить.

**Edge AI pipeline:**

`SENSE → PREPARE DATA → RUN TRAINED MODEL → INTERPRET OUTPUT → ALERT / ACT`

**Edge inference** означает использование обученной модели рядом с источником данных — на самом device или на ближнем gateway.

**Training:** по историческим данным **выучить параметры модели**; часто на более мощном cloud hardware.

**Inference:** **использовать обученную модель для предсказания** по новому входу; может выполняться на edge.

| **Learning / task** | **Значение** |
|---|---|
| **Supervised learning** | Использует размеченные (labeled) примеры, чтобы учить предсказание/классификацию. |
| **Unsupervised learning** | Находит группы или паттерны без заданных labels. |
| **Semi-supervised learning** | Использует небольшое размеченное подмножество вместе с большим объёмом неразмеченных данных. |
| **Classification** | Предсказывает одну из известных категорий, например NORMAL или FAULT. |
| **Anomaly detection** | Находит необычные паттерны и может выдавать anomaly score. |
| **Forecasting** | Предсказывает будущую величину или состояние. |

### 6.2 Federated learning (FL)

**Centralized learning:** сырые данные собирают в одном месте для training.

**Federated learning:** участники учат локальные модели на своих данных и обмениваются **обновлениями модели**, а не объединяют все сырые данные.

**Типичный раунд FL:**

`Initialize/distribute a global model → clients train on local data → clients send updates and sample counts → coordinator aggregates → new global model is distributed`

**FedAvg:** усреднение моделей с весами по числу samples.

- у клиентов с большим числом обучающих примеров больший вес в среднем

| **FL type** | **Главная идея** |
|---|---|
| **Centralized FL** | Координатор агрегирует локальные обновления. |
| **Decentralized FL** | Сотрудничество без одной центральной точки агрегации. |
| **Horizontal FL** | У участников разные наблюдения с похожими типами признаков. |
| **Vertical FL** | У участников разные типы признаков для связанных наблюдений. |

- FL помогает держать сырые данные локально, но локальное training всё равно стоит энергии и вычислений
- Разные данные клиентов могут давать непоследовательное поведение модели
- Privacy и качество всё равно нужно оценивать

### 6.3 Hardware used for edge AI

| **Hardware** | **Главная роль** |
|---|---|
| **CPU** | Общие вычисления приложения и управления. |
| **GPU** | Параллельные вычисления, часто для training моделей и тяжёлого inference. |
| **TPU** | Специализированные tensor/matrix операции. |
| **NPU** | Специализированное ускорение neural networks, часто для экономного on-device AI. |
| **Microcontroller** | Малый бюджет питания/памяти; подходит для очень маленьких оптимизированных моделей. |
| **Single-board computer** | Больше памяти и гибкости software для лёгкого AI. |
| **Edge AI accelerator** | Выделенное hardware для ускорения поддерживаемых AI inference нагрузок. |

**Чтобы выбрать подходящее Edge AI hardware:**

- проверьте на реальном устройстве RAM, поддерживаемые operators, runtime, response time и energy

### 6.4 TinyML and lightweight model optimization

**TinyML:** подход к запуску очень маленького, оптимизированного machine-learning inference на крошечных устройствах с ограниченными ресурсами.

| **Method** | **Значение / эффект** |
|---|---|
| **Quantization** | Представить веса (иногда и вычисления) меньшим числом бит, чтобы уменьшить размер и возможно ускорить inference. |
| **Pruning** | Удалить менее важные веса или части модели, в идеале сохранив достаточную accuracy. |
| **Knowledge distillation** | Обучить меньшую модель-ученика (student) на информации от большой модели-учителя (teacher). |
| **Post-training quantization (PTQ)** | Сначала обучить модель, потом квантовать; более простой путь deployment. |
| **Quantization-aware training (QAT)** | Имитировать эффекты quantization во время training; часто лучше сохраняет accuracy, но требует больше работы. |

### 6.5 MobileNet and EfficientNet

**MobileNet:** семейство лёгких CNN, использующих **depthwise separable convolutions** (depthwise пространственная фильтрация, затем pointwise 1 × 1 смешивание каналов) для снижения вычислительной стоимости.

**EfficientNet:** семейство CNN, использующее **compound scaling** для баланса depth, width сети и resolution изображения.

Коэффициенты масштабирования EfficientNet: **α** управляет ростом depth, **β** — ростом width, **γ** — ростом resolution, а **φ** — общим уровнем масштабирования.

### 6.6 Choosing a practical model

**Оценивайте модель по:**

- качеству detection/prediction
- inference time
- общему end-to-end отклику
- памяти модели
- памяти промежуточных activations
- energy
- совместимости с device

**Наименьший размер — не обязательно лучший практический выбор.**

**Пример:** системе инспекции нужны accuracy ≥92% и ≤100 ms на изображение

- Model A даёт 97% за 120 ms (слишком медленно)
- Model B даёт 94% за 30 ms (удовлетворяет обоим требованиям)

### 6.7 Edge analytics pipeline and signal features

`SENSOR → TIME WINDOW → PREPARE / EXTRACT FEATURES → INFERENCE → DECISION → ALERT / RECORD`

- **Time window** объединяет несколько последовательных измерений в один вход модели; длинные окна дают больше контекста, но могут добавить задержку обнаружения.
- Частые признаки вибрации: **mean** (типичный уровень), **peak** (наибольшее отклонение), **RMS** (амплитуда сигнала) и **frequency features** (повторяющиеся паттерны).
- Выходом может быть:
  - **classification** (class)
  - **anomaly detection** (score)
  - **forecasting** (future value)

### 6.8 Alert thresholds and evaluation metrics

**Alert threshold:** правило, превращающее выход модели в действие проверки.

Пример: alert, когда score ≥ 0.80

- **Повышение** порога обычно уменьшает число alerts и может пропустить больше настоящих faults
- **Понижение** обычно увеличивает число alerts и false alarms

| **Confusion-matrix label** | **Значение** |
|---|---|
| **True Positive (TP)** | Fault есть, и модель правильно подаёт alert. |
| **False Positive (FP)** | Fault нет, но модель поднимает ложную тревогу. |
| **False Negative (FN)** | Fault есть, но модель его пропускает. |
| **True Negative (TN)** | Fault нет, и модель правильно остаётся в норме. |

**Precision** = TP / (TP + FP)

**Recall** = TP / (TP + FN)

**Accuracy** = (TP + TN) / (TP + FP + FN + TN).

### 6.9 Data drift and model maintenance

**Data drift:** изменения входных паттернов после deployment — например, освещения, угла камеры или вида поверхности.

- Drift может сделать предсказания менее надёжными, но сам по себе не доказывает, что accuracy упала
- Прежде чем переобучать или заменять модель, используйте проверенные результаты и данные мониторинга

**Цикл обновления модели:**

`monitor predictions → gather evidence and verified outcomes → retrain if needed → validate → roll out with version control and a rollback option`

### 6.10 Application areas

- **Healthcare:** носимый мониторинг пациентов и анализ медицинских изображений с помощью AI.
- **Retail:** умные полки, alerts о низком запасе и интеллектуальные камеры.
- **Manufacturing:** condition monitoring, predictive maintenance и визуальное обнаружение дефектов.
- **Agriculture:** мониторинг посевов/скота дронами и обнаружение вредителей/болезней.

## Exam-ready quick reference

### Essential distinctions

| **Не путать** | **Запомнить** |
|---|---|
| **Device / edge / cloud** | Sensing/прямое управление / близкая обработка / централизованные история и management |
| **Gateway / edge gateway** | Мост связи / мост плюс локальная интерпретация и решения |
| **Protocol / data translation** | Способ связи / смысл и представление значений |
| **Measurement / state / event** | Наблюдаемое значение / интерпретированный статус / значимое происшествие |
| **RAM / persistent database** | Временная обработка / запись доступна после перезапуска |
| **Reporting / offloading** | Загрузить локально посчитанный результат / отправить работу на удалённое вычисление |
| **Data plane / management plane** | Рабочие данные / информация о deployment и конфигурации |
| **Reliability / availability** | Работа без отказов / время пригодности сервиса с учётом восстановления |
| **RTO / RPO** | Целевое максимальное время восстановления / допустимая потеря недавних данных |
| **Training / inference** | Выучить веса / использовать обученную модель |
| **Rule / AI prediction** | Явное фиксированное условие / выученные паттерны |
| **Precision / recall** | Правильность alerts / доля обнаруженных настоящих faults |

### Equations and numbers to practice

- **Data volume** = sensor count × readings per sensor per day × bytes per record.
- **Local time** = local computation time; **remote time** = upload + queue + remote compute + return.
- **FedAvg weighted mean** = Σ(number of local samples × local model value) / Σ(local samples).
- **Availability (%)** = usable time / total observed time × 100; **unavailability** = total time × (1 − availability fraction).
- **Precision** = TP/(TP+FP); **Recall** = TP/(TP+FN); **Accuracy** = (TP+TN)/total

### Final self-check: можете ли объяснить?

- Почему edge computing полезен и почему он не отменяет cloud computing.
- Как edge gateway превращает регистр Modbus в нормализованное JSON MQTT-сообщение.
- Почему hysteresis и persistence помогают предотвратить шумные повторные события.
- Почему MQTT payload — не то же самое, что сохранённая запись SQLite.
- Когда cloud offloading становится медленнее, несмотря на более быстрые удалённые вычисления.
- Что надо восстановить и проверить после отказа gateway.
- Чем FL отличается от centralized training и как FedAvg использует число samples.
- Как quantization, выбор модели, thresholds, precision и recall влияют на deployment edge AI.
