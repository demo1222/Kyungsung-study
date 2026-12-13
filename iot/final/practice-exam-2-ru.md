# IoT & Edge Computing: Final Practice Exam 2

По материалу *IoT_Edge_Final_Exam_Study_Summary.pdf* (Topics 1–6). Ответы — в конце.

### Part A: Multiple choice (20)

1. Что из этого — сильная сторона cloud, а не edge?\
a) Локальная тревога во время обрывов b) Глобальная analytics по всем площадкам c) Наименьшая response latency d) Хранение сырого видео на месте

2. «Generated data ≠ transmitted data» означает:\
a) Камеры перестают записывать, когда offline b) Камера всё равно генерирует сырое видео, даже если загружаются только подсчёты c) Все данные удаляются после передачи d) Переданные данные всегда больше

3. Промежуточная многоуровневая распределённая обработка между devices и cloud называется:\
a) Fog b) Device layer c) MEC d) Object storage

4. «Edge» главным образом описывает:\
a) Конкретную железную коробку b) Роль обработки и близость c) Cloud-вендора d) Беспроводной protocol

5. Basic gateway отличается от edge gateway тем, что basic gateway:\
a) Запускает AI-модели b) В основном соединяет и пересылает, почти без прикладной логики c) Не может использовать Ethernet d) Хранит все данные постоянно

6. Что из этого — промышленный протокол на стороне device?\
a) HTTPS b) MQTT c) BACnet d) JSON

7. Приведение имён, единиц, масштаба и timestamps к согласованному виду на всех devices — это:\
a) Normalization b) Hysteresis c) Pruning d) Failover

8. Вход от двери должен некоторое время стабильно оставаться OPEN, прежде чем его примут. Это:\
a) Debouncing b) Persistence of cloud data c) Rate of change d) Compound condition

9. «Три неудачных запуска за пять минут» — это пример:\
a) Time-window rule b) Stateless rule c) Missing heartbeat d) Data contract

10. Какая техника НЕ помогает предотвратить event storms?\
a) Deduplication b) Cooldown c) Hysteresis d) Отправка каждого HIGH sample как нового события

11. После перезапуска gateway правильно:\
a) Только перезапустить software b) Восстановить важные правила и рабочее состояние c) Удалить локальную базу d) Сбросить все thresholds в ноль

12. Хранение изображений или видео вместе с metadata и key/identifier — это:\
a) Relational database b) CSV log c) Object storage d) JSON

13. Retention policy определяет:\
a) Ключи шифрования b) Как долго записи остаются локально и что делать с просроченными: хранить, удалять или архивировать c) MQTT topics d) Веса модели

14. Зачем data contract должен включать site ID?\
a) Разные площадки могут использовать одно и то же локальное имя device, например machine01 b) Чтобы шифровать сообщения c) Чтобы ускорить SQL d) Этого требует MQTT

15. Разделение приложения так, что часть задач выполняется локально, а часть удалённо, — это:\
a) Data collaboration b) Computation collaboration c) Management collaboration d) Replication

16. Desired и reported configuration: что ВЕРНО?\
a) Они всегда одинаковы b) Reported — то, что edge использует сейчас; они могут различаться, пока обновление не применено c) Desired задаёт edge device d) Ни у одной нет версии

17. У двух «резервных» gateway общий блок питания, и он отказывает. Это:\
a) Common-cause failure b) Split-brain c) Fail-operational design d) Shadow device

18. Watchdog timer:\
a) Чинит сломанные sensors b) Запускает reset/recovery, когда прекращаются сигналы "alive" c) Обучает AI-модели d) Шифрует трафик

19. Имитация эффектов quantization во время training — это:\
a) PTQ b) QAT c) Pruning d) Distillation

20. MobileNet снижает вычисления главным образом за счёт:\
a) Compound scaling b) Depthwise separable convolutions c) Federated averaging d) Изображений большего размера

### Part B: Classical questions (5)

**Q1. Placement decision (10 pts).** На заводе на двигателе стоит датчик вибрации. Используя decision factors (response time, data volume, privacy, connectivity, compute/storage, energy), решите, что должно работать на **device**, на **edge** и в **cloud**. Обоснуйте каждый выбор.

**Q2. Gateway uplink and downlink (10 pts).** Опишите полный путь uplink от Modbus-контроллера температуры до cloud MQTT topic с примером получаемого JSON. Затем опишите путь downlink для команды "FAN ON". Перечислите три функции gateway software помимо пересылки.

**Q3. Storage sizing and policy (10 pts).** 50 sensors, каждый шлёт одно показание каждые 10 секунд. Каждая сохранённая запись занимает 64 байта.

a) Сколько записей и байт в день?

b) Сколько storage нужно, чтобы хранить 7 дней сырых показаний?

c) Сравните три storage policy и порекомендуйте одну для склада с холодовой цепью.

d) Напишите оператор CREATE TABLE и запрос всех HIGH-событий device CR03, сначала новые.

**Q4. Failover (10 pts).** Объясните primary–backup failover. Что нужно standby? Что такое split-brain и как его предотвращают? Придумайте fault-injection test и перечислите, что надо проверить.

**Q5. Federated learning (10 pts).** Три больницы обучают модель. У Hospital A 200 samples (local weight 0.4), у B — 300 (0.6), у C — 500 (0.9).

a) Посчитайте FedAvg global weight.

b) Опишите один раунд FL.

c) Сравните horizontal и vertical FL.

d) Назовите два ограничения FL.

## Answer key

**Part A:** 1-b, 2-b, 3-a, 4-b, 5-b, 6-c, 7-a, 8-a, 9-a, 10-d, 11-b, 12-c, 13-b, 14-a, 15-b, 16-b, 17-a, 18-b, 19-b, 20-b

**Q1.** Device: снятие показаний, простая фильтрация, проверка порога, аварийный останов при необходимости (быстро и работает offline). Edge: windowing, feature extraction (RMS, peak, frequency), anomaly detection, остановка оборудования при обнаружении опасности. Причина: сырая вибрация объёмна, а реакция должна быть быстрой и работать без internet. Cloud: история за годы, сравнение площадок, training моделей, dashboards. Это не real-time и требует больших compute и storage. Если задача превышает локальные ресурсы, она уходит в cloud. Energy решает, окупают ли себя локальные вычисления.

**Q2.** Uplink: прочитать регистры (Modbus RTU/TCP) → декодировать → scale (237 × 0.1 = 23.7) и нормализовать имена, единицы и timestamp → собрать JSON `{"site":"S1","device":"CR03","ts":"2026-12-01T10:00:00Z","temperature":23.7,"unit":"C"}` → опубликовать по MQTT/HTTPS. Downlink: получить команду → распарсить JSON → преобразовать в протокол device (записать coil или register) → отправить контроллеру → проверить acknowledgement или фактическое состояние. Другие функции: проверять, фильтровать и агрегировать; применять правила и локальные действия; логировать события и статус; device registry, protocol adapters, containerized deployment; безопасное хранение конфигурации.

**Q3.** a) 86 400 / 10 = 8 640 записей на sensor в день × 50 = **432 000 records/day**. × 64 B = **27 648 000 B ≈ 27.6 MB/day**. b) × 7 ≈ **193.5 MB**. c) Store every reading даёт полную историю, но самый большой рост. Events only мал, но теряет историю нормальных значений. Recent normal readings + important events — баланс. Рекомендация для холодовой цепи: хранить сырые показания от 24 h до 7 дней плюс все HIGH-события дольше, потому что они нужны для аудита. d)

```sql
CREATE TABLE readings(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  timestamp TEXT NOT NULL, device TEXT NOT NULL,
  temperature REAL NOT NULL, event TEXT NOT NULL);
SELECT * FROM readings WHERE device='CR03' AND event='HIGH' ORDER BY timestamp DESC;
```

**Q4.** Primary выполняет приложение, standby готов взять работу на себя. Failover — это обнаружить отказ и переключить ответственность на backup с согласованной передачей полномочий. Standby нужны совместимые software/config, нужные данные и состояние, доступ к devices и сети, достаточные ресурсы и надёжное питание. Split-brain — оба gateway действуют как primary и шлют конфликтующие команды. Предотвращают, разрешая только один действительный control authority и исключая (fencing) бывший primary. Тест: остановить приложение primary или разорвать связь между gateway. Проверить, что backup взял работу на себя, сортировка восстановлена в пределах RTO, потеря данных в пределах RPO, uncertain items согласованы без дублирующих действий и никогда нет двух активных контроллеров.

**Q5.** a) (200·0.4 + 300·0.6 + 500·0.9)/1000 = (80+180+450)/1000 = **0.71**. b) Раздать global model → каждый client учит на локальных данных → clients шлют updates и sample counts → coordinator агрегирует (FedAvg) → раздаётся новая global model. c) Horizontal: разные наблюдения, одинаковые типы признаков (больницы с разными пациентами, те же измерения). Vertical: те же или связанные наблюдения, разные типы признаков (больница и страховая для одних и тех же людей). d) Локальное training стоит энергии и вычислений; неодинаковые (non-identical) данные клиентов могут сделать модель непоследовательной; privacy и качество всё равно надо оценивать (обмен updates не гарантирует privacy).
