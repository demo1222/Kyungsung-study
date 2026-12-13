# IoT & Edge Computing: Final Practice Exam 3

По материалу *IoT_Edge_Final_Exam_Study_Summary.pdf* (Topics 1–6). Ответы — в конце.

### Part A: Multiple choice (20)

1. Какое утверждение об edge computing ВЕРНО?\
a) Он автоматически гарантирует real-time работу b) Он может снизить latency, но требует CPU, memory, power и обслуживания c) Он устраняет все риски privacy d) Он отменяет cloud

2. Создание сообщения "HIGH TEMPERATURE" только при возникновении значимого условия — это:\
a) Filtering b) Aggregation c) Event extraction d) Replication

3. Близкий cloud-подобный вычислительный ресурс, обслуживающий ближе к пользователям, — это:\
a) Cloudlet b) Microcontroller c) Data plane d) Broker

4. Какой этап pipeline включает декодирование сообщения, разбор JSON и очистку неверных значений?\
a) Data gathering b) Preprocessing c) Output/action d) Local storage

5. Типичные интерфейсы gateway в сторону cloud:\
a) KNX и DALI b) MQTT и HTTP/HTTPS c) Modbus RTU и BACnet d) Только OPC UA и Zigbee

6. Containerization на gateway главным образом помогает с:\
a) Неограниченными ресурсами hardware b) Упаковкой кода, runtime и библиотек для deployment, обновления и isolation c) Заменой MQTT d) Повышением точности sensors

7. «Temperature превышает заданный предел» — это:\
a) Measurement b) Condition c) State d) Event

8. Обнаружение роста temperature > 5 °C за 30 s ещё до достижения фиксированного предела — это:\
a) Rate of change b) Hysteresis c) Debouncing d) Heartbeat

9. Какое утверждение о событиях ВЕРНО?\
a) События — всегда ошибки b) Повторное подключение device может быть значимым событием c) Каждый sample — событие d) События нельзя логировать

10. Event detection и event response:\
a) Одно и то же b) Разные вещи: обнаружение HIGH не решает, логировать, предупреждать или включать actuator c) Всегда выполняются в cloud d) Только для AI-систем

11. JSON лучше всего описать как:\
a) Relational database b) Представление данных для структурированных сообщений, а не database c) Устройство хранения d) Протокол обмена сообщениями

12. Без metadata (device ID, timestamp, unit) сохранённое значение вроде 9.1:\
a) Всё равно полностью осмысленно b) Трудно интерпретировать c) Нельзя сохранить d) Становится зашифрованным

13. Что возвращает `json.loads()` в потоке MQTT → SQLite?\
a) Сырые bytes b) Python dictionary c) SQL-таблицу d) MQTT topic

14. «Reporting» отличается от «offloading» тем, что reporting:\
a) Отправляет входные данные задачи для удалённого вычисления b) Отправляет результат, уже посчитанный локально c) Никогда не использует сеть d) Всегда использует GPU

15. Measurement time, edge receive time и cloud ingestion time различаются, потому что:\
a) Часы всегда врут b) Обработка и сеть занимают время c) MQTT меняет timestamps d) SQLite округляет время

16. Пример какой компании делал акцент на согласованном deployment и конфигурации приложений на многих производственных площадках?\
a) 3M b) SGS c) Procter & Gamble d) KubeEdge

17. Переход в заданное безопасное состояние при неисправности — это:\
a) Fail-operational b) Fail-safe c) Failover d) Takeover

18. Логический интерфейс device, способный переключиться на проверенный резервный физический sensor, — это:\
a) Shadow device b) Cloudlet c) Watchdog d) Rule engine

19. Обучение маленькой student-модели по большой teacher-модели — это:\
a) Pruning b) Quantization c) Knowledge distillation d) Compound scaling

20. Data drift после deployment:\
a) Доказывает, что accuracy упала b) Означает, что входные паттерны изменились; проверьте результаты перед переобучением c) Бывает только в cloud d) Исправляется повышением threshold

### Part B: Classical questions (5)

**Q1. Computing continuum (10 pts).** Дайте определения device, edge, fog, cloudlet, cloud и MEC. Объясните, почему «edge» описывает роль, а не форму hardware. Перечислите четыре architecture requirements и три trade-offs edge-систем.

**Q2. Cloud–edge collaboration (10 pts).** Нарисуйте/опишите типичную архитектуру от local devices до dashboard и укажите ответственность каждой части. Объясните обмен push, pull, periodic, event-based и on-demand. Объясните три формы collaboration (data, computation, management) с одним примером каждой.

**Q3. Availability and offloading (10 pts).**

a) Сервис нацелен на availability 99.5 % за 30 дней. Сколько минут downtime допустимо?

b) Задача с изображением занимает 180 ms локально. Remote: upload 90 ms, queue 30 ms, compute 40 ms, return 20 ms. Что быстрее? Что будет, если upload вырастет до 120 ms?

c) Объясните, почему более быстрый cloud CPU не гарантирует более быстрый offloading.

**Q4. Reconciliation (10 pts).** Gateway сортировки посылок упал. Посылка P17 отсортирована и подтверждена; для P18 команда сортировки отправлена, но acknowledgement нет. Объясните, как система должна обработать P17 и P18 после перезапуска. Объясните stable identifiers, idempotent и non-idempotent операции и почему нельзя повторять все физические действия.

**Q5. Choosing an edge AI model (10 pts).** Требования: accuracy ≥ 90 %, latency ≤ 50 ms, RAM ≤ 4 MB.

| **Model** | **Accuracy** | **Latency** | **RAM** |
|---|---|---|---|
| A | 96 % | 85 ms | 12 MB |
| B | 92 % | 35 ms | 3 MB |
| C | 88 % | 10 ms | 1 MB |

a) Какую модель выбрать и почему?

b) Назовите два метода оптимизации, которые могли бы сделать модель A пригодной для deployment, и объясните их.

c) На тестовых данных выбранная модель даёт TP = 90, FP = 30, FN = 10, TN = 870. Посчитайте precision, recall и accuracy.

d) Опишите цикл обновления модели.

## Answer key

**Part A:** 1-b, 2-c, 3-a, 4-b, 5-b, 6-b, 7-b, 8-a, 9-b, 10-b, 11-b, 12-b, 13-b, 14-b, 15-b, 16-c, 17-b, 18-a, 19-c, 20-b

**Q1.** Device: sensing, простая фильтрация и прямое управление при ограниченных ресурсах. Edge: близкий gateway, industrial PC или smart camera, делающие filtering, event detection, локальную analytics и действия. Fog: многоуровневая распределённая обработка и хранение между devices и cloud. Cloudlet: близкий cloud-подобный ресурс. Cloud: централизованные долгое хранение, training, анализ по всем площадкам и management. MEC: обработка рядом с сотовой access network или базовой станцией. «Edge» — это роль, потому что любая коробка (industrial PC, Raspberry Pi, gateway) становится edge node, когда выполняет локальный анализ рядом с данными. Requirements: response capability, поддержка разнородных devices, cloud connectivity, scalability, device management, security, resource optimization. Trade-offs: нужно более мощное hardware, распределёнными nodes труднее управлять, filtering должен аккуратно решать, что выбросить, локальный software должен оставаться надёжным.

**Q2.** Devices → local MQTT broker → edge processing → local DB / cloud connector → cloud ingestion → cloud processing and storage → dashboard/management. Devices производят данные. Edge app обрабатывает их, создаёт события, действует локально и хранит записи. Connector готовит и отправляет выбранные данные. Ingestion принимает, идентифицирует и проверяет сообщения. Analytics/dashboard объединяет площадки и хранит историю. Push: инициирует edge (уведомление о событии). Pull: cloud запрашивает конкретные записи. Periodic: по расписанию. Event-based: при возникновении условия. On-demand: в ответ на запрос. Data collaboration: обмен сводками или записями. Computation collaboration: разделение или offloading задач. Management collaboration: координация deployments, конфигураций и версий (P&G, KubeEdge).

**Q3.** a) 0.005 × 30 × 24 × 60 = **216 min (3.6 h)**. b) Remote = 90+30+40+20 = 180 ms = local 180 ms. Это break-even point, так что ни один вариант не быстрее. При upload 120 ms: 210 ms > 180 ms, значит **local быстрее**. c) Remote time включает upload, queue и return, а не только compute. Медленная или перегруженная сеть и большие входы могут перевесить более быстрое вычисление. Важны также стоимость, privacy и network capacity.

**Q4.** У каждой посылки или work item есть stable ID и статус (requested, pending, uncertain, confirmed), сохранённый в checkpoint. P17 подтверждена: пометить выполненной и **не сортировать снова**. P18 — uncertain: не выдавать вслепую новую сортировку. Сначала проверить authoritative evidence (sensor, состояние actuator, скан дальше по линии), была ли она отсортирована. Если да — пометить confirmed; если нет — повторить тот же логический item. Idempotent операции (запись с тем же ID) можно безопасно повторять. Non-idempotent физические действия (сортировка, actuation) при повторе дают дубли. Повтор всего заново пересортировал бы уже готовые посылки. Reconciliation перед продолжением сравнивает сохранённое состояние с проверенными реальными результатами.

**Q5.** a) **Model B.** Только она удовлетворяет всем трём требованиям. A слишком медленная и большая; C недостаточно точная. Самая маленькая или самая точная модель не становится автоматически лучшим выбором. b) Quantization: меньше бит на вес, модель меньше и, возможно, быстрее (PTQ проще; QAT лучше сохраняет accuracy). Pruning: удалить менее важные веса. Distillation: обучить маленькую student-модель по A. c) Precision = 90/120 = **0.75**. Recall = 90/100 = **0.90**. Accuracy = 960/1000 = **0.96**. d) Monitor predictions → gather evidence and verified outcomes → retrain if needed → validate → roll out with version control and a rollback option.
