# IoT & Edge Computing: Final Practice Exam 1

По материалу *IoT_Edge_Final_Exam_Study_Summary.pdf* (Topics 1–6). Ответы — в конце.

### Part A: Multiple choice (20)

1. В чём центральная идея edge computing?\
a) Как можно быстрее отправлять все сырые данные в cloud b) Переносить выбранные вычисления к данным c) Полностью заменить cloud d) Хранить все данные на sensors

2. 100 камер, каждая со stream 5 Mb/s, дают сколько сырого upstream-трафика?\
a) 50 Mb/s b) 105 Mb/s c) 500 Mb/s d) 5 Gb/s

3. Объединение шестидесяти показаний в среднее за минуту — это пример:\
a) Filtering b) Aggregation c) Event extraction d) Normalization

4. Обработка, размещённая рядом с сотовой базовой станцией, называется:\
a) Cloudlet b) Fog c) MEC d) TinyML

5. Какой порядок стандартного edge-processing pipeline верный?\
a) Gathering → Preprocessing → Computation/Decision → Local storage → Output/Action\
b) Preprocessing → Gathering → Storage → Decision → Action\
c) Gathering → Storage → Preprocessing → Action → Decision\
d) Decision → Gathering → Preprocessing → Storage → Action

6. Чтение регистров Modbus RTU и публикация их через MQTT — это:\
a) Data translation b) Protocol translation c) Normalization d) Aggregation

7. Значение регистра 237 со scale 0.1, превращённое в 23.7 °C в JSON, — это:\
a) Protocol translation b) Data translation c) Debouncing d) Offloading

8. "machine = OVERHEATED" лучше всего описать как:\
a) Measurement b) Condition c) State d) Event

9. ON при T ≥ 35 °C, OFF при T ≤ 33 °C. Система ON, T = 34 °C. Новое состояние:\
a) OFF b) ON c) Не определено d) Переключается туда-сюда

10. Alert из-за того, что device, ожидаемый каждые 30 s, ничего не присылает 90 s, — это:\
a) Persistence b) Rate of change c) Missing heartbeat d) Hysteresis

11. Какое утверждение о RAM и persistent storage ВЕРНО?\
a) Значения в RAM переживают перезапуск b) Persistent storage не может потерять данные c) Строка в edge_data.db — это persistent storage d) RAM обычно больше диска

12. SQLite лучше всего описать как:\
a) Cloud object store b) Лёгкую relational database в одном файле .db без отдельного server c) Формат сообщений JSON d) MQTT broker

13. Какая SQL-клауза сортирует результаты «сначала новые»?\
a) WHERE b) ORDER BY timestamp DESC c) INSERT INTO d) GROUP BY

14. Cloud отправляет edge запрос с просьбой дать недавнюю историю. Это обмен:\
a) Push / periodic b) On-demand / pull c) Event-based push d) Aggregation

15. Конфигурация, инструкции deployment и сообщаемый статус приложений относятся к:\
a) Data plane b) Management plane c) Control loop d) Uplink

16. 99.9 % availability за 30 дней допускает примерно сколько времени недоступности?\
a) 4.32 min b) 43.2 min c) 7.2 h d) 0.72 min

17. RPO измеряет:\
a) Как быстро сервис возвращается b) Какая потеря недавних данных допустима c) Mean time between failures d) Network latency

18. Два gateway оба считают себя primary и отдают конфликтующие команды. Это:\
a) Failover b) Split-brain c) Common-cause failure d) Takeover

19. В FedAvg клиент с бо́льшим числом training samples:\
a) Получает меньший вес b) Получает такой же вес c) Получает больший вес d) Исключается

20. Recall определяется как:\
a) TP/(TP+FP) b) TP/(TP+FN) c) (TP+TN)/total d) TN/(TN+FP)

### Part B: Classical questions (5)

**Q1. Edge vs cloud (10 pts).** Объясните пять motivations для edge computing, каждую с примером. Затем объясните, почему edge computing **не** отменяет необходимость в cloud.

**Q2. Event processing (10 pts).** Gateway холодильного склада получает temperature каждую секунду. Сравните stateless и stateful processing для этой системы. Придумайте правило с **hysteresis** и **persistence**, которое выдаёт `OVERHEAT_STARTED` только один раз, и объясните, зачем нужно предыдущее состояние.

**Q3. Offloading calculation (10 pts).** Локальное вычисление занимает 300 ms. Remote: queue 20 ms, compute 50 ms, result return 30 ms.

a) Если upload занимает 120 ms, какой вариант быстрее? Покажите расчёт.

b) Найдите break-even upload time.

c) Назовите три фактора, кроме задержки, влияющих на решение об offloading.

**Q4. Reliability (10 pts).** Дайте определения RTO и RPO с примером каждого и объясните, чем они различаются. Затем опишите последовательность восстановления после отказа и объясните, почему «процесс снова запущен» не доказывает восстановление.

**Q5. Edge AI metrics (10 pts).** Детектор дефектов на 1000 изображений даёт TP = 40, FP = 10, FN = 20, TN = 930.

a) Посчитайте precision, recall и accuracy.

b) Объясните, что произойдёт, если поднять alert threshold с 0.80 до 0.95.

c) Почему accuracy здесь может вводить в заблуждение?

## Answer key

**Part A:** 1-b, 2-c, 3-b, 4-c, 5-a, 6-b, 7-b, 8-c, 9-b, 10-c, 11-c, 12-b, 13-b, 14-b, 15-b, 16-b, 17-b, 18-b, 19-c, 20-b

**Q1.** Latency (избежание столкновения робота), bandwidth (100 камер = 500 Mb/s, слать только подсчёты), privacy (обрабатывать видео локально, загружать occupancy count), resilience (локальная тревога работает, когда cloud недоступен), communication/energy (фильтровать локально, слать только alerts). Cloud по-прежнему делает долгое хранение, training, analytics по всем площадкам, исторические отчёты и централизованный management. Edge также стоит CPU, memory, power и обслуживания и сам по себе не гарантирует real-time поведения, privacy или reliability.

**Q2.** Stateless: использует только текущий sample (T > 35 → HIGH), поэтому шум около 35 вызывает многократное переключение и event storm. Stateful: использует ещё предыдущее состояние, длительность выполнения условия или недавние samples. Пример правила: переходить в OVERHEATED, когда T ≥ 35 °C непрерывно 10 s (persistence), и возвращаться в NORMAL только при T ≤ 33 °C (hysteresis). `OVERHEAT_STARTED` выдавать только на переходе NORMAL → OVERHEATED. Между 33 и 35 °C выход зависит от предыдущего состояния, поэтому его надо помнить.

**Q3.** a) Remote = 120+20+50+30 = 200 ms < 300 ms, значит remote быстрее. b) Фиксированная удалённая часть = 100 ms, поэтому break-even upload = 300 − 100 = **200 ms**. Remote быстрее только при upload < 200 ms. c) Любые три из: network capacity, privacy, стоимость связи, стоимость cloud, доступность локальных ресурсов, deadlines.

**Q4.** RTO — максимальное время восстановления сервиса (например, сортировка вернулась за 2 min). RPO — допустимая потеря недавних данных (например, ≤ 30 s записей). Система может вернуться быстро (хороший RTO) и всё равно потерять данные (плохой RPO). Последовательность: failure → detect → restart/recovery action → restore required state (mode, config version, checkpoint) → reconcile (сравнить сохранённое состояние с реальными результатами, разрешить uncertain items, не дублировать физические действия) → проверить end-to-end сервис. Process supervisor или watchdog только перезапускает software. Mode, состояние device, данные и выход всё равно надо проверить.

**Q5.** a) Precision = 40/50 = **0.80**. Recall = 40/60 ≈ **0.667**. Accuracy = 970/1000 = **0.97**. b) Меньше alerts и меньше false positives, но больше пропущенных дефектов (FN растёт, recall падает). c) Faults редки. Модель, которая всегда говорит "normal", получила бы accuracy 940/1000 = 94 % и всё равно пропустила бы все faults, поэтому смотрите на recall и precision.
