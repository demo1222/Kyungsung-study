# FINAL STUDY GUIDE

**Computer Security** · Weeks 1–11 + 6 team presentations

`Security basics → Accounts and malware → Networks and defense → Security testing labs → Team tools`

> **Что вошло (scope note)**
>
> Этот guide идёт по *Final Exam Guide* профессора (Q1–Q101) **тема за темой и в том же порядке** и объясняет каждую тему по слайдам лекций, labs и team presentations. Заголовок каждого раздела показывает, к каким вопросам guide он готовит. Краткие ответы профессора выделены **жирным** и оставлены на английском, чтобы вы выучили ожидаемую формулировку; перевод дан в скобках.

> **Важно: как учить**
>
> 1. Прочитайте раздел и поймите объяснение. 2. Ответьте по памяти на соответствующие вопросы guide (номера Q в заголовке). 3. Проверьте себя по guide. 4. Для тем команд в конце пройдите `final/prep/team-presentations-practice-ru.pdf`.

## Весь курс как одна история

| Part | Weeks | Guide Q | Главный вопрос |
|---|---|---|---|
| Foundations | 1–2 | Q1–11 | Что мы защищаем и насколько серьёзен risk? |
| People and accounts | 3–4 | Q12–23 | Как атакующие обманывают людей и проникают в аккаунты? |
| Devices | 5 | Q24–29 | Как работает malware и как восстановиться? |
| Networks | 6–7 | Q30–39 | Как движется трафик и как им управлять? |
| Security testing | 9–11 | Q40–74 | Как этично найти слабости и доказать, что fix работает? |
| Team tools | Presentations | Q75–101 | Wireshark, Aircrack-ng, CyberChef, Ghidra, Dependency-Check, deepfakes |

> **Ключевая идея: нить через все labs**
>
> Каждый инструмент курса **собирает evidence об одной части системы**. У хорошего теста всегда одна форма: **увидеть проблему → объяснить причину → применить исправление → повторить тот же тест для проверки**. Ни один инструмент не доказывает, что вся система безопасна.

## 1. Security Basics (Q1–5)

**Computer security** защищает **information, systems and services** от **unauthorized access, improper change and disruption**. Этим трём опасностям соответствуют три цели **CIA triad**:

| Goal | Определение профессора | Key question | Пример сбоя | Примеры controls |
|---|---|---|---|---|
| **Confidentiality** | **Keeping information accessible only to authorized people** (информация доступна только авторизованным) | Кто может это видеть? | Оценки выложены публично; кто-то читает вашу почту | Passwords, MFA, permissions, encryption |
| **Integrity** | **Protecting information against improper change and destruction** (защита от неправомерного изменения и уничтожения) | Верно ли и полно ли? | Сданное задание изменено; база удалена | Access control, logs, version history, hashes, backups |
| **Availability** | **Keeping information and services usable by authorized people when needed** (доступны авторизованным, когда нужно) | Можно пользоваться, когда нужно? | LMS лежит перед дедлайном; ransomware | Backups, redundancy, monitoring, recovery plans |

- Integrity и availability могут нарушиться **случайно** (баг, отключение света, удалили не ту строку), без атакующего.
- Один инцидент может ударить по всем трём целям. Пример с занятия: **украденный университетский аккаунт Mina**: прочитали личную почту (C), подменили задание и разослали фальшивые сообщения (I), не смогла войти перед дедлайном (A).

### Defense in depth (Q5)

**Several protection layers reduce the harm when one control fails** (несколько слоёв защиты уменьшают вред, когда один control отказывает). Слои: внимательные пользователи, strong authentication, обновлённые устройства, network controls, monitoring и backups. Любой control может отказать, поэтому другой слой ловит пропущенное.

`People (make choices) → Process (says what to do) → Technology (blocks, detects, records, recovers)`

## 2. Assets, Threats and Risk (Q6–11)

### Пять слов

| Term | Определение профессора | Пример с аккаунтом Mina |
|---|---|---|
| **Asset** | **Something valuable that needs protection** (нечто ценное, что нужно защищать) | Аккаунт, почта, оценки, файлы |
| **Threat** | **A possible cause of harm to an asset** (возможная причина вреда asset-у) | Атакующий (угрозы бывают и случайными, и физическими) |
| **Vulnerability** | **A weakness that a threat can exploit** (слабость, которую threat может использовать) | Повторно используемый или выманенный фишингом пароль |
| **Control** | **A safeguard that reduces risk** (защитная мера, снижающая risk) | MFA, уникальный пароль, backups |
| **Risk** | **The likelihood and impact of harm to an asset** (вероятность и impact вреда asset-у) | Потерять приватность и оценки перед дедлайном |

> **Не путай**
>
> **Threat** — это причина вреда (атакующий). **Vulnerability** — слабость (незакрытая дыра). **Exploit** — сам акт использования слабости. Пример: **Equifax 2017**: атакующие (threat) использовали незакрытую дыру в software (vulnerability); не хватило control — **проверенного patch**.

**Asset value** определяется тем, что asset **делает**, а не ценой. Два одинаковых компьютера могут иметь очень разную ценность, если один показывает доску объявлений, а другой обслуживает лечение в больнице.

**Три вида threat:** malicious (ransomware WannaCry ударил по NHS, 2017), accidental (GitLab по ошибке удалил данные базы, 2017), physical (пожар в data center Kakao, 2022).

### Controls: prevent, detect, recover

`PREVENT: patch a known flaw → DETECT: watch logs for unusual access → RECOVER: restore from a tested backup`

- Patch должен быть **установлен и проверен**, а не просто объявлен (урок Equifax).
- Backup доказан только тогда, когда **проверено restore** (урок GitLab).

### Risk matrix (Q11)

**Risk score = likelihood × impact**, каждое оценивается 1–3.

| Likelihood ↓ / Impact → | 1 Minor | 2 Serious | 3 Severe |
|---|---|---|---|
| **3 Likely** | 3 Medium | 6 High | **9 High** |
| **2 Possible** | 2 Low | 4 Medium | 6 High |
| **1 Unlikely** | 1 Low | 2 Low | 3 Medium |

**1–2 = Low, 3–4 = Medium, 6–9 = High.** Ответ из guide: **likelihood 3 и impact 3 дают 9: High**. Всегда показывайте расчёт, например «L 2 × I 3 = 6 → High».

| Control | Что снижает |
|---|---|
| Проверенный **patch** | **Likelihood** (закрывает путь внутрь) |
| Проверенный **restore** | **Impact** (теряется меньше) |

## 3. Social Engineering and Phishing (Q12–17)

**Social engineering** = **using deception to influence a person into taking an unsafe action** (обманом склонить человека к небезопасному действию). Атакуют **человека**, а не код: доверие, эмоции, привычки и занятость.

- **Pretext** = выдуманная история («ваша стипендия не прошла»). **Requested action** = чего хочет атакующий (пароль, код, деньги, установка приложения). История может быть правдоподобной, поэтому **оценивайте действие**.
- **Pressure levers (рычаги давления):** authority («я из суда»), fear, urgency («десять минут»), familiarity («это я, новый номер»), reward, curiosity и secrecy («никому не говори»).

### Phishing labels

| Label | Определение профессора | Что описывает |
|---|---|---|
| **Phishing** | **A deceptive message that seeks information or an unsafe action** (обманное сообщение, выманивающее информацию или действие) | Общая категория |
| **Spear phishing** | **Phishing tailored to a specific person, role or group** (под конкретного человека, роль или группу) | **Targeting** |
| **Smishing** | **Phishing through SMS or text messages** | Канал **SMS/текст** |
| **Vishing** | **Phishing through voice contact** | Канал **голос** |

У одной атаки может быть несколько меток: SMS с названием вашего проекта, выдающее себя за tutor, — это **smishing + spear phishing + impersonation**.

**Кейсы с занятия:** атака **MFA fatigue на Uber 2022** (после множества запросов уставший подрядчик одобрил один); **Twilio 2022** (SMS от имени IT привели сотрудников на фальшивые страницы входа); **deepfake-встреча в Гонконге** (около HK$200 миллионов переведено после фальшивого видеозвонка с «CFO»).

### Warning signs и правильная реакция (Q17)

`Unexpected (new contact, unusual login) → Pressure (deadline, threat, secrecy) → Sensitive action (password, code, money, device access)`

Правильная реакция: **Pause. Verify the exact request through a separate, trusted contact route. Report it through the official channel.** (Остановиться. Проверить именно этот запрос по отдельному доверенному каналу. Сообщить по официальному каналу.)

- **Читайте hostname справа:** `campus.example.verify-now.test` принадлежит `verify-now.test`, а не campus.example.
- Логотипы, display names и даже **HTTPS** легко подделать. Открывайте официальный сайт сами, а не по ссылке из сообщения.
- **Recognition is not authorization:** «похоже на моего начальника» — это не проверка.
- **Куда сообщать в Корее:** **112** и ваш банк при денежном или voice phishing (просите приостановить платёж), **118 (KISA)** при подозрительных SMS или приложениях, **university IT** для аккаунтов кампуса.

## 4. Identity and Access Control (Q18–23)

### Три отдельные проверки

| Check | Определение профессора | Пример в кампусе |
|---|---|---|
| **Identification** | **Claiming an identity, such as entering a username** (заявить личность, например ввести username) | «Я mina.student.» |
| **Authentication** | **Checking the proof supplied for a claimed identity** (проверить доказательство заявленной личности) | Пароль совпал |
| **Authorization** | **Checking permission to perform an action on a resource** (проверить право на действие с ресурсом) | Может ли Mina редактировать оценки? Нет. |

> **Важно**
>
> Принятый пароль может принадлежать **не тому человеку**. Успешная authentication **не** означает, что любой следующий запрос разрешён: каждый запрос всё равно требует проверки authorization.

### Как атакующие попадают в аккаунты

| Route | Что использует атакующий | Defense |
|---|---|---|
| Password guessing | Вероятные варианты паролей | Ограничение попыток, сильные пароли |
| **Credential stuffing** | **Username and password pairs leaked from another service** (пары, утёкшие с другого сервиса) | **Уникальный пароль на каждый сервис** |
| Phishing | Обманный запрос доказательства | Phishing-resistant authentication (passkeys, FIDO keys) |
| Recovery/session abuse | Слабое восстановление или украденная session | Безопасные recovery и session controls |

- **Online guessing** идёт на login server, поэтому лимиты попыток и monitoring его тормозят. **Offline guessing** проверяет **украденный hash** на компьютере атакующего, поэтому rate limits и MFA при входе **не помогают**; помогает только медленная схема password hashing (например **Argon2id**) с **unique salt**.
- **CyberChef hash activity:** хэшируя каждый вариант SHA-256 и сравнивая, нашли, что `campus123` совпал с целевым. **Hash не расшифровывали**: догадка дала тот же hash.
- Цена подбора: PIN из 4 цифр = 10 000 вариантов; из 6 цифр = 1 000 000.

### Passwords и MFA (Q21)

- NIST SP 800-63B-4: минимум **15 символов** для входа только по паролю (8, если с MFA). Длинный, случайный, **уникальный**, лучше хранить в **password manager**.
- **MFA** сочетает **разные типы факторов**: то, что вы **знаете** (password, PIN), **имеете** (телефон, authenticator app, security key), **чем являетесь** (отпечаток, лицо).
- Ответ из guide: **password + authenticator code is MFA because it combines something you know with something you have** (это MFA, так как сочетает «знаешь» и «имеешь»). Password + security question — это **know + know**, то есть **не** MFA.
- MFA должна принудительно проверяться на **сервере**: в lab PortSwigger "2FA simple bypass" страница аккаунта открывалась прямым запросом, пока MFA ещё не пройдена.

### Roles, scope и least privilege (Q23)

**Least privilege** = **giving an account only the access needed for its assigned work** (давать аккаунту только доступ, нужный для его работы). **Roles дают действия** (читать или менять оценки); **scope ограничивает ресурсы** (своя запись, закреплённая секция, закреплённый курс).

| Failure | Пример | Какой границы не хватает |
|---|---|---|
| **Horizontal** | Mina читает запись Joon | Ресурс **другого пользователя** |
| **Vertical** | Студент меняет оценки курса | Действие с **большими привилегиями** |

Доступ должен меняться вместе с работой: **join** (создать личный аккаунт), **change** (заменить старый scope), **leave** (убрать доступ, отозвать sessions). Общие логины уничтожают персональную подотчётность.

## 5. Malware and Endpoint Security (Q24–29)

**Malware** = **software intended to cause harm** (software, созданное причинять вред). Называйте его по тому, **что он делает**, а не по имени или симптому.

| Type | Поведение | Пример с занятия | Основная защита |
|---|---|---|---|
| **Virus** | **Infects other files**; запускается при выполнении заражённого файла | Sality | Не запускать и не распространять ненадёжные файлы |
| **Worm** | **Spreads between systems without each user opening an infected file** (распространяется сам, без открытия файла каждым пользователем) | Conficker; WannaCry (через SMB) | Быстрые patches, segmentation |
| **Trojan** | **Malicious software disguised as a useful program** (вредонос под видом полезной программы) | Фальшивое обновление браузера SocGholish | Только доверенные источники |
| **Ransomware** | **Encrypts data or blocks access** (может и красть данные) | WannaCry | **Защищённые, проверенные backups**; оплата не гарантирует восстановление |
| **Spyware / keylogger** | Собирает информацию; **keylogger records keystrokes, including sensitive information** | Spyware.KeyLogger | Endpoint protection, monitoring |
| **Bot** | Даёт удалённому оператору пользоваться устройством | Neutrino Bot | Monitoring |

> **Не путай**
>
> **Virus требует действия пользователя** (запустить заражённый файл). **Worm распространяется сам** на достижимые незакрытые системы. WannaCry был **ransomware, распространявшимся как worm**.

**История заражения:** `Initial contact → Execution → Privilege → Persistence → Impact → Recovery`. Частые пути: вредоносные сообщения, ненадёжные загрузки, незакрытый software, лишние привилегии, USB-носители, слабая конфигурация, supply chain.

**Endpoint controls:** обновления (включая firmware), endpoint protection, безопасная конфигурация и backups, которые **защищены, отделены и проверены** (подключённый backup тоже могут зашифровать). Для ежедневной работы используйте **standard accounts**.

**Если подозреваете заражение (Q29):** **stop sensitive work, report promptly to IT, and follow their instructions** (прекратить чувствительную работу, быстро сообщить в IT и следовать инструкциям). Не экспериментируйте, чтобы не уничтожить evidence. **Recovery = доверенное состояние:** чистая система → слабость исправлена → credentials сброшены (с другого устройства) → данные восстановлены → под monitoring. Простое восстановление файлов может **восстановить и слабость**.

## 6. Networking Fundamentals (Q30–35)

| Term | Определение профессора | Пример |
|---|---|---|
| **IP address** | **Identifies a network interface used to send and receive packets** (идентифицирует сетевой интерфейс) | 192.168.0.6 (**не** идентифицирует человека) |
| **Port** | **Identifies a service endpoint on a device** (точка сервиса на устройстве) | 22 SSH, 53 DNS, 80 HTTP, 443 HTTPS, 8000 (сайт в нашей lab) |
| **DNS** | **Looks up domain names and returns records such as IP addresses** (по доменному имени возвращает записи, например IP) | lms.example.com → 198.51.100.20 |
| **Switch** | **Connects devices within a LAN** (пересылает frames по MAC address) | Компьютеры лаборатории и принтер |
| **Router** | **Forwards packets between networks** (пересылает packets между сетями) | Шлюз дома/кампуса в Internet |

| | TCP | UDP |
|---|---|---|
| Ответ профессора | **Reliable, ordered delivery** (надёжная, упорядоченная доставка) | **Sends datagrams without a TCP-style connection handshake** (шлёт datagrams без handshake) |
| Установка | Three-way handshake (SYN, SYN-ACK, ACK) | Нет |
| Применение | Web (HTTP/HTTPS), SSH | DNS, DHCP, QUIC, streaming |

### HTTPS (Q35)

**HTTPS = HTTP protected by TLS.** **TLS encrypts web content in transit and supports server identity checks** (шифрует web-контент при передаче и поддерживает проверку личности сервера через certificates).

| HTTPS... | Ответ |
|---|---|
| Скрывает содержимое страницы от наблюдателя рядом? | **Да**, когда TLS работает правильно |
| Доказывает, что сайт честный? | **Нет**: phishing-сайты тоже используют HTTPS |
| Защищает данные на заражённом устройстве? | **Нет**: endpoint security всё равно важна |
| Скрывает IP addresses и тайминг? | **Нет** |

Названные сетевые риски: **evil twin** (фальшивый Wi-Fi с доверенным именем), **DNS spoofing** (ложные DNS-ответы; TLS всё равно требует валидный certificate), **on-path attacker** (перехватывает трафик; HTTP открыт), **too much exposure** (доступны сервисы, которые не должны быть).

## 7. Network Defense and Secure Wi-Fi (Q36–39)

### Firewalls (Q36)

**Firewall allows or blocks network traffic according to rules** (пропускает или блокирует трафик по правилам). Полезное правило называет **source → destination и service → decision** (например, guest network → payroll server, любой service → **deny**). **Outbound** = соединение начинает ваше устройство; **inbound** = другое устройство подключается к вам.

**Week 7 firewall lab:** `curl --head https://google.com` работает (до) → outbound-правило **W7_Block_Curl** блокирует только `curl.exe` → curl не работает, а **браузер работает** (правило нацелено на одну программу) → удаляем правило → curl снова работает (после). *Полный эксперимент показывает: работает, заблокировано, снова работает.*

### IDS vs IPS (Q37)

| | IDS | IPS |
|---|---|---|
| Ответ профессора | **Detects suspicious activity and alerts** (обнаруживает и оповещает) | **Can also block detected traffic** (может ещё и блокировать) |
| Пример | Повторяющиеся необычные соединения → предупреждение | Inline-сенсор отбрасывает трафик, совпавший с известным exploit |

- **False positive** = alert на безобидную активность (одобренный сканер). **False negative** = вредная активность **без alert** (незнакомая атака).
- Реакция на alert: **проверить источник и разрешение, проверить границу, сохранить evidence, сообщить**.

### Segmentation (Q38)

**Network segmentation = separating network groups and controlling traffic between them** (разделить группы сети и контролировать трафик между ними). Guests → Internet: allow. Guests → сервер записей персонала: deny. Это ограничивает лишние пути и распространение инцидента. Одно лишь другое имя Wi-Fi **не** segmentation: нужно принудительное deny-правило.

### Границы encryption

| Protection | Защищает | Не защищает |
|---|---|---|
| WPA2/WPA3 | Устройство ↔ Wi-Fi access point | Остальной путь по Internet |
| HTTPS (TLS) | Браузер ↔ TLS endpoint сайта | Данные на скомпрометированном endpoint |
| VPN | Устройство ↔ VPN gateway (tunnel) | Трафик за gateway |

Активность с **http.cap** в Wireshark показала читаемый HTTP-запрос: **GET**, host **www.ethereal.com**, path **/download.html**, TCP port **80**. С HTTPS это содержимое не читалось бы.

### Secure Wi-Fi (Q39)

| Mode | Когда |
|---|---|
| **WPA3-Personal** | **Preferred when all devices support it** (предпочтителен, если все устройства поддерживают; ответ guide) |
| WPA2/WPA3 transitional | Совместимость: новые устройства на WPA3, старые на WPA2 |
| WPA2-Personal с AES | Когда WPA3 недоступен |
| WEP, WPA/TKIP, Open | **Избегать** |

**Router hardening:** **Wi-Fi password** (для подключения) и **router admin password** (для изменения настроек) разные, и оба должны быть сильными; отключить remote admin, если не нужен; ставить обновления firmware; **отключить WPS**, если не нужен.

## 8. Security Testing: Purpose and Evidence (Q40–44)

**Ethical hacking** = **testing a system with permission to find and help fix security weaknesses** (тестирование системы с разрешения, чтобы найти и помочь исправить слабости).

> **Важно: почему нужно разрешение (Q41)**
>
> **Testing affects other people's systems and data. The owner must approve the test and its scope.** (Тестирование затрагивает чужие системы и данные; владелец должен одобрить тест и его scope.) «Достижимо» не значит «разрешено». Команды могут быть идентичны; тест от преступления отличают **permission, scope и ответственное reporting**.

Письменный scope в week 9 lab: **target** = только ноутбук с Linux Mint 192.168.0.6; **test** = один TCP port (8000) и наш учебный сайт; **data** = только вымышленные студенты; **network** = наш приватный router, без других устройств и без port forwarding.

| Principle | Ответ профессора |
|---|---|
| Назначение security tool (Q42) | **To collect evidence about a particular part of a system's security** (собрать evidence об определённой части безопасности системы) |
| Зачем сравнивать до и после исправления (Q43) | **To check whether the correction changed the behaviour as intended** (проверить, изменило ли исправление поведение как задумано) |
| Может ли один инструмент доказать безопасность всей системы? (Q44) | **No. Each tool examines a particular part of the system** (нет, каждый инструмент проверяет свою часть) |

`Record the problem → Explain the cause → Correct it → Repeat the same test to verify`

## 9. Nmap (Q45–49)

**Nmap (Network Mapper)** шлёт тестовый трафик и сообщает, до чего дотянулся. **Mainly used for discovering network devices and services, and checking which services are reachable** (находить устройства и сервисы и проверять, какие достижимы). Security-команды используют его, **чтобы находить открытые сервисы и решать, должны ли они быть доступны**.

### Lab из двух компьютеров

| Device | Role | Address |
|---|---|---|
| Windows 11 desktop | Tester: Nmap и браузер | 192.168.0.21 |
| Linux Mint laptop | Target: Python web server | 192.168.0.6 |
| Home router | Соединяет их | 192.168.0.1 |

### Команда

`nmap -sT -Pn -p 8000 192.168.0.6`

| Часть | Значение |
|---|---|
| `-sT` | Пробовать обычные **TCP connections** |
| `-Pn` | Пропустить обычную проверку host discovery и тестировать target напрямую |
| `-p 8000` | Проверить только port 8000 |
| `-sV` (опционально) | Определить service (показал **Python HTTP server**) |

| Port state | Значение |
|---|---|
| **open** | Service принимает соединение |
| **closed** | Host отвечает, но на этом port никто не слушает |
| **filtered** | Фильтрация (например firewall) не даёт чёткого ответа |

### Что мы увидели

- **До** запуска web server: port 8000 **closed**. **После** `python3 -m http.server 8000 ...`: port 8000 **open**. Ответ guide (Q47): **Nmap showed that the web service was accepting network connections** (web service принимает сетевые соединения).
- **Nmap не открывал service (Q48).** **The web server opened the service. Nmap tested it and reported the result.** (Service открыл web server; Nmap его проверил и сообщил результат.)
- **Open не значит insecure (Q49).** **It shows that the service accepts connections. Its security still needs assessment.** (Показывает, что service принимает соединения; его безопасность ещё нужно оценить.)
- `ping` лишь показывает, что host отвечает на ICMP; безопасность не доказывает. `http-alt` — только **метка порта**, не доказательство того, какая программа работает.

### Полезные Linux-команды из lab

| Command | Значение |
|---|---|
| `pwd`, `ls`, `cd ~` | Текущая папка, список файлов, домой |
| `mkdir -p ~/ethical-lab/exposed` | Создать папку (и недостающие родительские) |
| `echo 'x' > f` / `>> f` | Записать (заменить) / дописать текст |
| `printf 'a\nb\n'` | Вывести с переносами строк |
| `cat f` | Показать файл |
| `hostname -I`, `ip -4 -br addr` | Показать IP addresses этого компьютера |
| `sudo ufw status verbose` | Показать состояние firewall (UFW) |
| `Ctrl + C` | Остановить запущенный server |

## 10. Website Exposure (Q50–54)

**Проблема (Q50):** **a visitor could read a fictional private file without logging in** (посетитель мог прочитать вымышленный приватный файл без входа).

| Stage | Команда сервера (ключевая часть) | Homepage | `/students.txt` |
|---|---|---|---|
| 1. Открытая папка | `--directory ~/ethical-lab/exposed` | Список всех файлов | **200**: вымышленные записи видны |
| 2. Добавили `index.html` | та же папка | Показывает homepage | **200: всё ещё видно** |
| 3. Раздаём safe-папку | `--directory ~/ethical-lab/safe` | Публичная страница | **404 Not Found** |
| 4. Только локально | `--bind 127.0.0.1` | Работает только на самом Mint | Desktop не подключается; Nmap: **closed** |

- **Почему был открыт (Q51):** **the server included the file in the folder it published** (сервер включил файл в публикуемую папку). Пароля не было вовсе: мы ничего не обходили.
- **Скрытие ссылки не помогло (Q52):** **a visitor could still request the file directly** (файл всё ещё можно запросить напрямую: `http://192.168.0.6:8000/students.txt`). Скрытие ссылки — **не** access control.
- **Исправление (Q53):** **the server published only the public folder, which excluded the private file** (сервер публикует только public-папку без приватного файла).
- **Доказательство (Q54):** **the private file was no longer available (404), while the public homepage still worked (200)** (приватный файл недоступен, homepage работает). Проверено в браузере и через `curl.exe -I` (HEAD request, показывает status).

| Control | Что меняет |
|---|---|
| `--directory` | **Какие файлы** публикуются |
| `--bind` | **Какой address слушает** (127.0.0.1 = только localhost) |
| Firewall rules | **Какой трафик** может дойти до port |

> **Ключевая идея**
>
> Fix доказан только **повторением ровно того же теста** (того же URL файла) после изменения и проверкой, что легитимное использование всё ещё работает.

## 11. Burp Suite (Q55–64)

**Burp Suite** **mainly used for examining and testing the web messages exchanged between a browser and a server** (изучать и тестировать web-сообщения между браузером и сервером). Community Edition (бесплатная) даёт **Proxy + HTTP history, Intercept и Repeater**. Автоматический vulnerability scanner — только в Professional.

| Tool | На какой вопрос отвечает (Q59) |
|---|---|
| Nmap | Достижим ли сетевой service на этом port? |
| Browser | Какую страницу показывает этот URL? |
| **Burp** | **Какой именно запрос уходит и как отвечает сервер?** |

### Где Burp стоит в lab

`Burp's browser (Windows) → Burp Proxy 127.0.0.1:8080 → Target website 192.168.0.6:8000`

**8080 — локальный proxy port Burp; 8000 — port целевого сайта.** Не путайте.

### HTTP messages

| Часть | Пример | Значение |
|---|---|---|
| Request line | `GET /readme.txt HTTP/1.1` | Method, path, version |
| Host header | `Host: 192.168.0.6:8000` | Адрес и port сайта |
| Status | `200 OK` / `404 Not Found` / `304 Not Modified` | Результат запроса |
| Headers | `Content-type: text/plain` | Детали об ответе |
| Body | `Public information only` | Сама страница, файл или ошибка |

`304 Not Modified` появился, потому что браузер послал `If-Modified-Since`: «У меня уже есть этот файл. Он изменился?»

### Функции Burp

| Feature | Что делает | Ответ guide |
|---|---|---|
| **Proxy / HTTP history** | Записывает requests и responses | **Lets the tester inspect requests and the server's responses** (смотреть запросы и ответы) (Q56) |
| **Intercept** | Держит request, пока не нажмёте Forward | **Inspect the request before allowing it to continue to the server** (проверить запрос до отправки на сервер) (Q57) |
| **Repeater** | Изменить один request и переслать вручную | **To change a request and send it again, then compare the response** (изменить, отправить снова и сравнить) (Q58) |
| Target → Add to scope | Ограничивает history разрешённой целью | Держит evidence сфокусированным |

### Расследование

| Request в Repeater | До fix | После fix |
|---|---|---|
| `GET /readme.txt` | 200, публичный текст | — |
| `GET /students.txt` | **200 + вымышленная запись студента, без login** | **404** |
| `GET /missing-demo.txt` | 404 (файла действительно нет) | — |
| `GET /` | 200, публичная homepage | **200** (всё ещё работает) |

- **Что показал тест приватного файла (Q60):** **the server returned fictional student data without requiring a login** (сервер отдал данные без входа).
- **Зачем запрашивать файл без ссылки с homepage (Q61):** **to check whether the server still allowed direct access to it** (разрешает ли сервер прямой доступ).
- **Зачем смотреть содержимое (Q62):** **the content showed exactly which information the server disclosed** (что именно раскрыл сервер). Одного **200 недостаточно**: читайте body.
- **Зачем повторять после fix (Q63):** **to confirm that the server no longer returned the private data** (что сервер больше не отдаёт приватные данные).
- **Burp починил сайт (Q64)?** **No. We corrected the server's published folder and used Burp to verify the result.** (Нет. Мы исправили публикуемую папку, а Burp проверил результат.)

**Структура отчёта о находке:** issue → evidence (`GET /students.txt` возвращает запись) → cause (файл в публикуемой папке) → correction (публиковать `safe`) → verification (приватный URL 404, homepage 200).

> **Не путай**
>
> **404 не значит, что сервер лежит**: сервер ответил HTTP-ответом. **Intercept off не стирает history.** **200 не значит secure.**

## 12. Gophish and Mailpit (Q65–74)

| Tool | Определение профессора | Роль в lab |
|---|---|---|
| **Gophish** | **Creating authorized phishing simulations and recording the resulting campaign events** (создавать разрешённые phishing-симуляции и записывать события кампании) | Делает письмо и landing page, рассылает, фиксирует клики |
| **Mailpit** | **Capturing test email and displaying it for inspection** (перехватывать тестовую почту и показывать) | Локальный тестовый inbox, настоящий ящик не нужен |

**Вместе (Q67):** **Gophish sent the simulation email. Mailpit let us receive and inspect it in the lab.** (Gophish отправил письмо, Mailpit позволил принять и изучить его.)

### Четыре адреса, четыре задачи

| Address | Задача |
|---|---|
| `https://127.0.0.1:3333` | **Admin**-страница Gophish (только desktop) |
| `127.0.0.1:1025` | **SMTP receiver** Mailpit (сюда Gophish шлёт почту) |
| `http://192.168.0.21:8025` | **Web inbox** Mailpit (desktop или Mint) |
| `http://192.168.0.21:8088` | **Landing page** Gophish (ссылка из письма) |

**SMTP** (Simple Mail Transfer Protocol) доставляет email получателю.

### Сборка кампании

`Sending profile (SMTP → Mailpit) → Test email → Group (Alex Student) → Email template → Landing page → Campaign → Launch`

- **Template HTML:** `<p>Hello {{.FirstName}},</p>`, «Please confirm your trip seat before 5 pm», `<a href="{{.URL}}">Open trip details</a>`. `{{.FirstName}}` подставляет имя получателя; `{{.URL}}` — **отслеживаемую ссылку именно этого получателя** (заканчивается `?rid=...`, recipient ID).
- **Landing page:** «This is our classroom simulation». **Capture Submitted Data и Capture Passwords были ВЫКЛЮЧЕНЫ.**
- **Две ошибки, исправленные на занятии:** (1) `501 5.5.4 invalid FROM parameter`: SMTP From должен быть **только email address**; display name («Campus Club») идёт в Envelope Sender шаблона. (2) HTML вставили как экранированный текст (`&lt;p&gt;`), поэтому код показывался как текст; исправлять в режиме **Source**. Уже отправленное письмо **нельзя изменить** правкой шаблона: отправьте новую кампанию.

### Что результаты доказывают и не доказывают

| Event | Значение | Ограничение |
|---|---|---|
| Email Sent | SMTP receiver (Mailpit) принял | **Не доказывает доставку в Gmail** (Q68) |
| Email Opened | Зафиксировано событие открытия | Не доказывает, что кто-то прочитал |
| **Clicked Link** | **A request reached the recipient's tracked campaign link** (запрос дошёл до отслеживаемой ссылки получателя) (Q72) | Не полная оценка чьих-то навыков |
| Submitted Data = 0 | Страница ничего не собрала | **Пароль не украден** (Q73) |

- **Почему вымышленные получатели (Q69):** **to demonstrate phishing without involving real recipients or collecting their credentials** (показать phishing без настоящих получателей и сбора их credentials).
- **Как это показало phishing (Q70):** **a believable email encouraged the recipient to open a linked page** (правдоподобное письмо побудило открыть страницу по ссылке). После клика **the classroom landing page opened, and Gophish recorded a link-click event** (Q71).
- **Безопасная привычка (Q74):** **check unexpected requests and link destinations** (наведите на ссылку), **then verify through a separate trusted route** (и проверьте по отдельному доверенному каналу).

> **Важно**
>
> Тот же инструмент могут использовать преступники. Lab этична, потому что она **разрешена, локальна, с вымышленными получателями и не собирает данных**.

## 13. Team 1: Wireshark (Q75–79)

**Wireshark** — это **free, open-source network protocol analyzer**, **mainly used for capturing and examining network traffic packet by packet** (захватывать и изучать сетевой трафик пакет за пакетом).

`Capture (collect packets) → Filter (find relevant traffic) → Inspect (read packet fields) → Explain (understand the behavior)`

**Применение:** troubleshooting (неудачные соединения, retransmissions, проблемы DNS), изучение протоколов, security analysis (необычные адреса назначения, порты, повторные попытки). *"Wireshark provides visibility. Human analysis provides meaning."*

**Установка:** с wireshark.org на Windows вместе с **Npcap** (компонент захвата пакетов; USBPcap не нужен). Захват на активном Wi-Fi интерфейсе, остановка красным квадратом.

### Чтение packet (Q76)

| Layer | Protocol | Информация |
|---|---|---|
| Link | Ethernet II | **MAC addresses** |
| Network | IPv4 | **Source and destination IP addresses** |
| Transport | TCP / UDP | **Ports**, flags, sequence numbers |
| Application | DNS, TLS, HTTP | Что делает приложение |

Ответ guide: **source and destination addresses, the protocol, and details of the communication** (адреса источника и назначения, protocol и детали обмена).

### Демонстрации (Q77: установка соединения, DNS lookups, ping)

| Demo | Command | Что показал Wireshark |
|---|---|---|
| TCP connection setup | `curl` на HTTPS-сайт (port 443) | Three-way handshake: **SYN → SYN-ACK → ACK** |
| DNS lookup | `nslookup example.com` | Query и response; **A record = IPv4**, **AAAA record = IPv6** |
| UDP traffic | — | DNS, DHCP, QUIC (connectionless, без handshake) |
| Ping | `ping 8.8.8.8` | ICMP **Echo Request** 192.168.200.147 → 8.8.8.8 и **Echo Reply** обратно |

ICMP переносит диагностические сообщения и **не** является transport protocol. DNS обычно использует **UDP port 53** (иногда TCP).

### Filters (Q78)

**Display filters focus on the relevant packets without deleting the rest of the capture** (показывают нужные пакеты, не удаляя остальной capture). Примеры: `tcp`, `udp`, `dns`, `icmp`, `tcp.flags.syn == 1`, `dns.qry.name == "example.com"`.

**Evidence:** сохраняйте как **.pcapng** (File → Save As), потом открывайте и делитесь для дальнейшего анализа. В capture есть только то, что собрано в той session.

### Ограничения и ответственность (Q79)

- **A normal capture cannot show readable HTTPS page content: TLS encrypted the application content.** (Обычный capture не покажет читаемый HTTPS-контент: TLS его зашифровал.)
- Захватывайте только **свой** трафик или сети, которые вам **разрешено** мониторить; captures могут содержать приватные данные.
- Один packet не доказывает атаку: нужны контекст и паттерны.

## 14. Team 2: Aircrack-ng (Q80–84)

**Aircrack-ng** — это **free, open-source suite of command-line tools** для **auditing the security of authorized Wi-Fi (802.11) networks** (аудит безопасности разрешённых Wi-Fi сетей). Выпущен в 2006, написан на C, GPL v2, последняя стабильная версия 1.7 (2022), работает на Linux, BSD и macOS. Четыре задачи: **monitoring, attacking (симуляция), testing (card/driver), cracking (проверка стойкости key/passphrase)**.

### Wi-Fi protocols

| | WEP (1997) | WPA2 (2004) | WPA3 (2018) |
|---|---|---|---|
| Encryption | RC4, короткие повторяющиеся IVs | AES-CCMP | AES + handshake **SAE ("Dragonfly")** |
| Weakness | Ключи восстанавливаются из трафика за минуты (атака FMS, 2001) | Записанный handshake позволяет **подбирать пароль offline** без rate limit; **KRACK** (2017) закрыт patch | Offline-подбор заблокирован; **transition mode** можно downgrade |
| Вердикт | Сломан: не использовать | Безопасен только с сильным паролем | Текущий стандарт |

### Шесть инструментов

| Tool | Задача |
|---|---|
| **airmon-ng** | Перевести карту в **monitor mode** (видеть все frames вокруг) |
| **airodump-ng** | **Захватывать** frames, перечислять сети (channel, encryption, signal) |
| **aireplay-ng** | **Инжектить** frames (например deauthentication) |
| **aircrack-ng** | **Проверять** keys/passphrases по capture |
| airdecap-ng | Расшифровать capture, когда ключ известен |
| airbase-ng | Притвориться access point для тестирования клиентов |

### Demo (Q81–82)

`ip a → airmon-ng check kill → airmon-ng start wlo1 → airodump-ng scan → lock on BSSID + channel → aireplay-ng --deauth → aircrack-ng -w wordlist → KEY FOUND`

1. Найти адаптер (`wlo1`), остановить мешающие процессы (wpa_supplicant), включить monitor mode (`wlo1mon`).
2. Пассивно просканировать, затем захватывать одну сеть (`-c 6 --bssid <BSSID> -w handshake`) и убедиться, что есть подключённый клиент.
3. **Deauth** клиента, чтобы он переподключился. **The capture records the connection handshake between the Wi-Fi client and the access point** (capture записывает handshake между клиентом и access point) (Q81).
4. **The password test checked candidate passphrases from a wordlist against the captured handshake** (кандидаты из wordlist проверялись по захваченному handshake) (Q82) → **KEY FOUND**, потому что в тестовой сети специально стоял слабый словарный пароль.

### Уроки (Q83–84)

- **Не любой пароль найдётся (Q83):** **the demonstration depended on testing a wordlist that contained the correct passphrase** (демонстрация сработала, потому что в wordlist был правильный passphrase).
- **Главный урок (Q84):** **predictable Wi-Fi passwords are easier to guess. Long, unique passphrases strengthen protection.** (Предсказуемые пароли легче угадать; длинные уникальные passphrases усиливают защиту.)

| Password | Число комбинаций |
|---|---|
| 8 строчных букв | 2.1 × 10¹¹ |
| 8 букв разного регистра + цифры | 2.2 × 10¹⁴ |
| 12 букв разного регистра + цифры | 3.2 × 10²¹ (≈ в 15 миллионов раз больше пространства из 8 символов) |

Словарное слово сводит всё это почти к нулю, потому что атакующие сначала пробуют wordlists.

**Этика:** у профессионального аудита четыре шага: **permission → discovery → assessment → report**. Шаги 1 и 4 отличают аудит от преступления. Названные законы: корейский Information and Communications Network Act, американский CFAA, британский Computer Misuse Act 1990.

**Защитите свой Wi-Fi:** WPA3, **PMF (802.11w)** против принудительных отключений, passphrase от 12 символов, **WPS off**, обновления firmware, отдельная guest/IoT сеть. У Aircrack-ng нет прямой атаки на WPA3-SAE и на длинные случайные пароли.

## 15. Team 3: CyberChef (Q85–86)

**CyberChef** — это **free, open-source, browser-based tool developed by GCHQ** (UK Government Communications Headquarters). **Mainly used for transforming and analyzing data, including decoding encoded text** (преобразовывать и анализировать данные, в том числе декодировать). **600+ operations**, работает в браузере и соединяет операции в **drag-and-drop "recipes"**. Команда решила 12 задач в стиле CTF.

| Challenge | Technique | Что это |
|---|---|---|
| 1 | **Base64** | Кодирует бинарные данные в текст 64 символами (часто заканчивается на `=`) |
| 2 | **Hex** | Основание 16: цифры 0–9 и A–F |
| 3 | **Reverse** | Текст задом наперёд |
| 4 | **ROT13** | Каждая буква сдвинута на **13** позиций |
| 5 | **URL decode** | Percent-коды обратно в символы (`%20` → пробел), например в логе web server |
| 6 | **Binary** | 0 и 1 → текст |
| 7 | **EXIF metadata** | Данные фото: камера (Pixel 7a), дата, **GPS location**; flag `CTF{metadata_outlives_the_photo}` |
| 8 | **Response headers** | Headers сервера раскрывали слишком много |
| 9 | **Caesar shift** | Все буквы сдвинуты на **одно фиксированное** число |
| 10 | **Vigenère** | **Keyword** даёт **разные** сдвиги на букву |
| 11–12 | **Multi-layer** | Данные закодированы **несколько раз**: цепочка операций |

> **Ключевая идея: encoding vs encryption**
>
> **Encoding** (Base64, hex, URL, binary) только меняет представление и **не использует секрет**: прочитает любой, у кого есть декодер, поэтому это **не защита**. **Encryption** (Caesar, Vigenère) использует **key**, хотя Caesar и ROT13 тривиально слабы.

**Что показали демо (Q86):** **encoded messages became readable when we applied the matching decoding operation** (закодированные сообщения читаются после подходящей операции decoding). Уроки security: скрытые данные — не безопасные данные; **убирайте EXIF** перед публикацией фото; серверы не должны раскрывать информацию в headers.

## 16. Team 4: Ghidra (Q87–91)

**Ghidra** — это **software reverse-engineering framework** от **U.S. NSA** (публичный релиз **5 марта 2019**, исходный код 4 апреля 2019). **Mainly used for understanding how a compiled program works when its original source code is unavailable** (понять, как работает скомпилированная программа без исходников).

**Reverse engineering** идёт назад от скомпилированной программы:

`Program file (EXE, DLL, ELF, .so) → Analysis (architecture, functions, strings) → Interpretation (assembly + pseudocode) → Findings (with evidence)`

Применение: **исследование malware и vulnerabilities**, совместимость и legacy software, digital forensics и обучение.

### Основные функции (Q88)

| Feature | Что делает |
|---|---|
| **Disassembler** | Machine code → **assembly** для архитектуры CPU |
| **Decompiler** | Machine code → **C-like pseudocode** |
| Function graph | Control flow и ветвления внутри функции |
| Symbol and string search | Имена, imported APIs, сообщения, константы |
| **Cross-references** | Где используется функция, строка или адрес |
| Scripting and extensions | Автоматизировать анализ, добавлять workflows |

Ответ guide (Q88): **program functions, their calls, and readable pseudocode describing the logic** (функции программы, их вызовы и читаемый pseudocode логики).

### Lab

- **Setup:** поставить 64-bit JDK → скачать с GitHub releases → распаковать → запустить `ghidraRun.bat` → создать **Non-Shared Project** → File → Import File → открыть в **CodeBrowser** → **Auto-Analyze**.
- **Target:** **native ARM64 library из Android APK**, `lib/arm64-v8a/libimage_processing_util_jni.so`.
- **Findings:** **ELF shared library, 64-bit little-endian AArch64**; JNI-функция `Java_androidx_camera_core_ImageProcessingUtil_nativeConvertAndroid420ToABGR`; вызовы API **AndroidBitmap** и **ANativeWindow**. Поток: получить buffers → **lock** окно Surface → вызвать внутренние функции → **unlock/release**.
- Команда **отделяла подтверждённое evidence от предположений** и не меняла исходный файл.

### Ограничения (Q89–91)

- **В security-работе (Q89):** **it helps analysts understand suspicious software and locate weaknesses in program logic** (помогает понять подозрительный software и найти слабости в логике).
- **Pseudocode — не исходный код (Q90):** **it provides an approximation that helps analysts understand the program** (это приближение, помогающее понять программу). Вывод decompiler может быть неточным или вводить в заблуждение.
- **Открыть файл — не вердикт (Q91):** **a malware conclusion requires evidence about the program's behaviour** (вывод о malware требует evidence о поведении). «A tool supports investigation; the analyst still validates conclusions.»
- Другие ограничения: нужна практика, а **obfuscation and packing** усложняют анализ. Аналоги: IDA (мощный, платные функции), Binary Ninja (коммерческий), radare2/Cutter (open source, круче кривая обучения). Ghidra бесплатен, интегрирован и поддерживает много архитектур.

## 17. Team 5: OWASP Dependency-Check (Q92–96)

**OWASP Dependency-Check** — инструмент **Software Composition Analysis (SCA)**, **mainly used for finding known vulnerabilities associated with a project's software dependencies** (искать известные уязвимости в dependencies проекта).

**Почему dependencies важны (Q94):** **a vulnerable third-party library can introduce risk into an application** (уязвимая сторонняя библиотека вносит risk в приложение), даже если ваш код безопасен («inherited exposure»). SCA отвечает **WHAT** (какие компоненты есть), **WHICH** (какие версии известны как уязвимые) и **SO WHAT** (как приоритизировать исправления).

### Как работает

`NVD records (CVE + affected versions) → Dependency-Check updates its local data → Scan matches project components → HTML report`

| Term | Значение |
|---|---|
| **NVD** | National Vulnerability Database, ведёт **NIST** |
| **CVE** | Идентификатор одной публично раскрытой уязвимости |
| **CVSS** | Общая **оценка severity** (0–10) |
| **CPE** | Стандартное описание затронутых продуктов и версий |
| **NVD API key** | Ускоряет загрузку данных; **держать в секрете** (не в отчётах и не в source control) |

### Scan

**Target:** **OWASP WebGoat**, намеренно уязвимое учебное приложение (только локальная папка проекта, **не** penetration test работающего приложения). Инструмент: Dependency-Check **13.0.0** на Windows.

`dependency-check.bat --project "WebGoat" --scan "C:\...\WebGoat-main" --out "C:\reports" --format HTML --noupdate`

`--project` — метка scan · `--scan` = анализируемая папка · `--out` = куда отчёт · `--format HTML` = отчёт для браузера · `--noupdate` = **использовать кэш, не обновлять** (поэтому данные обновляют отдельно заранее).

### Findings (Q93)

| Result | Value |
|---|---|
| Проверено dependencies | 97 (94 уникальных) |
| **Уязвимых dependencies** | **9** |
| Найдено vulnerabilities | **45** |
| Suppressed | 0 |

Среди уязвимых: **Bootstrap 3.1.1**, несколько версий **jQuery** и **jQuery UI** и **Underscore 1.10.2 (High)**. Пример: **CVE-2016-7103**, **XSS** в jQuery UI, CVSS **6.1 = Medium**. Ответ guide: **the project included library versions associated with known security vulnerabilities** (проект включал версии библиотек с известными уязвимостями).

| CVSS severity | Score |
|---|---|
| Critical | 9.0–10.0 |
| High | 7.0–8.9 |
| Medium | 4.0–6.9 |
| Low | 0.1–3.9 |

### Интерпретация находки (Q95–96)

- **Находка — не доказательство атаки (Q95):** **it identifies a vulnerability match that needs investigation** (это совпадение по уязвимости, которое надо расследовать). Проверьте затронутую версию, **достижим** ли уязвимый код, конфигурацию, exploitability и наличие patch; следите за **false positives**.
- **После подтверждения (Q96):** **update the affected dependency to a fixed version, then scan again to check the correction** (обновить до исправленной версии и просканировать снова).
- Хорошая практика: проверить путь scan, записать версию инструмента и параметры, держать данные свежими.

## 18. Team 6: Deepfakes (Q97–101)

**Deepfakes** — это **images, videos or audio generated or manipulated with AI** (изображения, видео или аудио, созданные или изменённые AI), где кто-то будто говорит или делает то, чего не было. AI анализирует лица, голоса или движения; machine-learning models создают или изменяют медиа.

**Частые типы:** face swapping, voice cloning, facial reenactment, AI-generated videos.

### Почему это security threat (Q98)

**They can impersonate a trusted person and make a deceptive request appear convincing.** (Могут выдать себя за доверенного человека и сделать обманный запрос убедительным.)

| Threat | Пример |
|---|---|
| Financial fraud | Фальшивое видео или голос руководителя велит перевести деньги |
| Social engineering | Фальшивый голос или видео вызывает доверие, чтобы получить секреты |
| Misinformation | Расходятся манипулированные видео и ложные заявления |
| Impersonation | Ущерб чьей-то личности или репутации |

Это та же **social engineering** из week 3, только убедительнее (сравните кейс deepfake-встречи в Гонконге).

### Демонстрация (Q97)

**Deep-Live-Cam** — open-source AI-приложение для замены лиц (изображения, видео и **real-time webcam**). Ответ guide: **AI face swapping that placed a source face into the target webcam output** (AI face swapping, поместивший исходное лицо в вывод webcam).

- **Setup:** Python 3.12.10, virtual environment, нужные библиотеки и две модели в папке `models`: **inswapper_128_fp16.onnx** (замена лица) и **gfpgan-1024.onnx** (улучшение лица).
- **Process:** `Source face (features extracted) → Target media → AI processing (map, blend, align movement and lighting) → Realistic output`
- Показанная real-time производительность: около **36 ms latency, 28.7 FPS**.

### Detection (Q99–100)

- Команда загрузила вывод webcam в **F-Secure**, который **классифицировал пример с заменой лица как deepfake** со score **91/100**. Сам Deep-Live-Cam deepfakes **не** обнаруживает.
- **Может ли detector гарантировать подлинность видео (Q100)?** **No. Detector results need review and independent verification.** (Нет, результаты требуют проверки и независимой верификации.) Ограничения: атакующие адаптируются, training datasets могут быть смещены или неполны, **false positives** бьют по доверию, **ни один detector не надёжен на 100%**.

### Prevention и verification (Q101)

Проверять подлинность (многослойное обнаружение + проверка человеком) · защищать приватность · усиливать safeguards (access controls, обучение, надзор) · использовать AI ответственно · **получать согласие**.

**Чувствительный запрос в видеозвонке:** **confirm the exact request through a separate, known contact route before acting** (подтвердить именно этот запрос по отдельному известному каналу, например перезвонить на уже известный номер). *"Seeing is no longer believing. Verify before you trust."*

## Часто путаемые пары

| Pair | Разница |
|---|---|
| Threat vs vulnerability | Threat = причина вреда; vulnerability = слабость, которую она использует |
| Identification / authentication / authorization | Заявление / доказательство / разрешение |
| Virus vs worm | Virus требует запуска заражённого файла; worm распространяется сам |
| Switch vs router | Switch = внутри LAN; router = между сетями |
| TCP vs UDP | Надёжность + handshake против datagrams без handshake |
| IDS vs IPS | Обнаруживает и оповещает против может ещё и блокировать |
| False positive vs false negative | Alert на безобидное против отсутствия alert на вредное |
| Encoding vs encryption | Без секрета, декодирует любой против нужен key |
| Disassembler vs decompiler | Assembly против C-like pseudocode |
| Nmap vs Burp vs Wireshark | Достижим ли port? / что говорят web-сообщения? / какие packets прошли по сети? |
| Open port vs vulnerable service | Принимает соединения против настоящей слабости (нужна оценка) |
| Hidden link vs access control | Скрытие ссылки не останавливает прямой запрос |
| 404 vs server down | 404 — это HTTP-ответ работающего сервера |
| Mailpit received vs delivered | Локальный тестовый inbox, а не доставка в Gmail |
| Clicked link vs stolen password | Клик доказывает запрос, а не кражу credentials |
| CVE match vs exploit | Совпадение требует расследования; это не доказательство атаки |
| Detector verdict vs truth | Нужны проверка и независимая верификация |

## Самое важное для экзамена

1. **CIA:** confidentiality = только авторизованные; integrity = нет неправомерных изменений; availability = работает, когда нужно. **Defense in depth**: несколько слоёв, чтобы один отказ не был фатальным.
2. **Asset / threat / vulnerability / control / risk**; **risk = likelihood × impact** (3 × 3 = 9 = High).
3. **Семейство phishing:** spear (целевой), smishing (SMS), vishing (голос). Реакция: **pause → проверить по отдельному доверенному каналу → report**.
4. **Identification / authentication / authorization**; **MFA = разные типы факторов** (know + have); **credential stuffing** = повторно используемые утёкшие пары; **least privilege**.
5. **Virus vs worm vs Trojan vs ransomware vs keylogger**; проверенные backups против ransomware; при заражении: остановиться, сообщить в IT, следовать инструкциям.
6. **IP = interface, port = service, DNS = name → address**; switch vs router; TCP vs UDP; **HTTPS = TLS encryption + проверка личности сервера**.
7. **Firewall = правила; IDS оповещает, IPS блокирует; segmentation = разделённые группы с контролируемым трафиком; WPA3-Personal предпочтителен.**
8. **Ethical hacking требует permission и scope.** Инструмент собирает evidence об одной части; сравнивайте **до и после**; ни один инструмент не доказывает безопасность системы.
9. **Nmap:** `-sT -Pn -p 8000`; closed → open после запуска сервера; **Nmap проверяет, сервер открывает**; open ≠ insecure.
10. **Website exposure:** приватный файл лежал в публикуемой папке; скрытая ссылка — не защита; fix = публиковать только папку `safe`; доказательство = **404 для приватного файла, 200 для homepage**.
11. **Burp:** Proxy/history смотрит, **Intercept ставит на паузу**, **Repeater правит и пересылает**; Burp проверил fix, но не сделал его.
12. **Gophish + Mailpit:** симуляция + локальный inbox; вымышленные получатели; клик доказывает запрос по отслеживаемой ссылке, а **не** кражу пароля; Mailpit — не Gmail.
13. **Инструменты команд по строчке:** Wireshark = захват и разбор packets (filters скрывают, но не удаляют; HTTPS-контент не читается); Aircrack-ng = аудит разрешённого Wi-Fi (handshake + wordlist; длинные passphrases побеждают); CyberChef = преобразование и decoding данных; Ghidra = понимание скомпилированного кода (pseudocode приблизителен; открыть ≠ malware); Dependency-Check = известные уязвимости в dependencies (match ≠ attack; обновить и пересканировать); deepfakes = убедительная имитация (detectors не гарантия; проверяйте по известному каналу).
