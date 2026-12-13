# Team Presentations: вопросы для практики

<style>body { font-size: 10pt; line-height: 1.38; }</style>

Computer Security · Final Exam · 6 team presentations

> **Что вошло (scope note)**
>
> *Final Exam Guide* профессора уже покрывает все 6 команд: Wireshark (Q75–79), Aircrack-ng (Q80–84), CyberChef (Q85–86), Ghidra (Q87–91), OWASP Dependency-Check (Q92–96) и Deepfakes (Q97–101). Сначала выучите эти 27 ответов: это формулировки самого профессора. Этот набор идёт дальше. Каждый вопрос взят из слайдов и speaker notes команд, чтобы вы были готовы, если экзамен спросит о деталях, которых нет в guide.

Как пользоваться: решите Part A (multiple choice) и Part B (письменные вопросы), не подглядывая. Ответы — в Part C (multiple choice) и Part D (образцовые ответы на письменные).

## Part A: Multiple-Choice Questions

### Team 1: Wireshark

**A1.** Что за инструмент Wireshark?  
a) Free, open-source network protocol analyzer &nbsp;&nbsp; b) Reverse-engineering framework &nbsp;&nbsp; c) Пакет для взлома паролей &nbsp;&nbsp; d) Vulnerability scanner

**A2.** Команда описала workflow Wireshark четырьмя шагами. Какой порядок верный?  
a) Capture → Filter → Inspect → Explain &nbsp;&nbsp; b) Filter → Capture → Explain → Inspect &nbsp;&nbsp; c) Capture → Inspect → Encrypt → Report &nbsp;&nbsp; d) Inspect → Capture → Filter → Explain

**A3.** Какой компонент позволяет Wireshark захватывать packets на Windows?  
a) OpenSSL &nbsp;&nbsp; b) WinRAR &nbsp;&nbsp; c) USBPcap &nbsp;&nbsp; d) Npcap

**A4.** Что делает display filter?  
a) Шифрует capture file &nbsp;&nbsp; b) Удаляет несовпавшие packets &nbsp;&nbsp; c) Сужает показанное, не удаляя захваченные packets &nbsp;&nbsp; d) Блокирует трафик в сети

**A5.** Какой порядок у TCP three-way handshake?  
a) SYN → SYN-ACK → ACK &nbsp;&nbsp; b) SYN-ACK → SYN → ACK &nbsp;&nbsp; c) ACK → SYN → SYN-ACK &nbsp;&nbsp; d) SYN → ACK → SYN-ACK

**A6.** В DNS-демо (`nslookup example.com`) что вернула запись **AAAA**?  
a) IPv6 address &nbsp;&nbsp; b) MAC address &nbsp;&nbsp; c) Mail server &nbsp;&nbsp; d) IPv4 address

**A7.** Какой protocol использовало демо `ping 8.8.8.8` с сообщениями Echo Request и Echo Reply?  
a) UDP &nbsp;&nbsp; b) ICMP &nbsp;&nbsp; c) TCP &nbsp;&nbsp; d) DNS

**A8.** Какой port обычно использует HTTPS?  
a) 22 &nbsp;&nbsp; b) 443 &nbsp;&nbsp; c) 53 &nbsp;&nbsp; d) 80

**A9.** В каком формате команда сохранила capture, чтобы открыть позже?  
a) .pcapng &nbsp;&nbsp; b) .json &nbsp;&nbsp; c) .cap &nbsp;&nbsp; d) .pptx

**A10.** Какое утверждение о HTTPS-трафике в обычном capture Wireshark верно?  
a) TLS шифрует application data, поэтому содержимое не читается &nbsp;&nbsp; b) HTTPS использует UDP port 53 &nbsp;&nbsp; c) HTTPS вообще нельзя захватить &nbsp;&nbsp; d) Wireshark показывает читаемое содержимое страницы

### Team 2: Aircrack-ng

**A11.** Aircrack-ng лучше всего описать как:  
a) Network protocol analyzer для проводного Ethernet &nbsp;&nbsp; b) Коммерческий antivirus &nbsp;&nbsp; c) Одна GUI-программа для Windows &nbsp;&nbsp; d) Free, open-source suite of command-line tools для оценки безопасности 802.11 (Wi-Fi)

**A12.** Какой инструмент переводит Wi-Fi карту в **monitor mode**?  
a) airodump-ng &nbsp;&nbsp; b) aireplay-ng &nbsp;&nbsp; c) airdecap-ng &nbsp;&nbsp; d) airmon-ng

**A13.** Какой инструмент **захватывает 802.11 frames** и перечисляет соседние сети?  
a) airbase-ng &nbsp;&nbsp; b) airodump-ng &nbsp;&nbsp; c) airmon-ng &nbsp;&nbsp; d) aircrack-ng

**A14.** Зачем в демо команда слала **deauthentication** frames через aireplay-ng?  
a) Расшифровать трафик &nbsp;&nbsp; b) Заставить клиента переподключиться, чтобы захватить WPA handshake &nbsp;&nbsp; c) Перевести карту в monitor mode &nbsp;&nbsp; d) Уронить router

**A15.** Что aircrack-ng сравнивал с захваченным handshake?  
a) Wordlist кандидатов passphrase &nbsp;&nbsp; b) MAC address клиента &nbsp;&nbsp; c) Firmware router-а &nbsp;&nbsp; d) Список Wi-Fi каналов

**A16.** Какой Wi-Fi protocol использует RC4 с короткими повторяющимися initialization vectors и «сломан: не использовать»?  
a) WPA2-Enterprise &nbsp;&nbsp; b) WPA3 &nbsp;&nbsp; c) WPA2 &nbsp;&nbsp; d) WEP

**A17.** Какая главная слабость WPA2 по словам команды?  
a) Его шифр AES взломан &nbsp;&nbsp; b) Его нельзя использовать с router &nbsp;&nbsp; c) Любой, кто записал вход, может подбирать пароль offline &nbsp;&nbsp; d) В нём нет шифрования

**A18.** Что блокирует handshake **SAE ("Dragonfly")** в WPA3?  
a) Monitor mode &nbsp;&nbsp; b) Обновления firmware &nbsp;&nbsp; c) Offline-подбор пароля &nbsp;&nbsp; d) Весь Wi-Fi трафик

**A19.** Какую уязвимость handshake WPA2 2017 года закрыли вендоры?  
a) Heartbleed &nbsp;&nbsp; b) Spectre &nbsp;&nbsp; c) FMS &nbsp;&nbsp; d) KRACK

**A20.** Какая защита останавливает принудительные отключения (deauth attacks)?  
a) Включить WPS &nbsp;&nbsp; b) Использовать WEP &nbsp;&nbsp; c) Скрыть имя сети &nbsp;&nbsp; d) Требовать PMF (Protected Management Frames)

### Team 3: CyberChef

**A21.** Кто разработал CyberChef?  
a) GCHQ (UK Government Communications Headquarters) &nbsp;&nbsp; b) OWASP &nbsp;&nbsp; c) NSA &nbsp;&nbsp; d) NIST

**A22.** Примерно сколько встроенных операций в CyberChef?  
a) 60+ &nbsp;&nbsp; b) 6,000+ &nbsp;&nbsp; c) 600+ &nbsp;&nbsp; d) 12

**A23.** Что такое **Base64**?  
a) Алгоритм encryption с секретным key &nbsp;&nbsp; b) Hash function &nbsp;&nbsp; c) Система счисления с основанием 16 &nbsp;&nbsp; d) Способ кодировать бинарные данные в текст 64 символами

**A24.** **Hexadecimal** — это:  
a) Система с основанием 2 &nbsp;&nbsp; b) Base-64 encoding &nbsp;&nbsp; c) Система с основанием 16 (0–9 и A–F) &nbsp;&nbsp; d) Шифр подстановки

**A25.** ROT13 сдвигает каждую букву на:  
a) 26 позиций &nbsp;&nbsp; b) разное число для каждой буквы &nbsp;&nbsp; c) 3 позиции &nbsp;&nbsp; d) 13 позиций

**A26.** Во что URL (percent) decoding превращает `%20`?  
a) Перевод строки &nbsp;&nbsp; b) Знак процента &nbsp;&nbsp; c) Слэш &nbsp;&nbsp; d) Пробел

**A27.** Чем **Vigenère cipher** отличается от Caesar shift?  
a) Работает только с числами &nbsp;&nbsp; b) Всегда сдвигает на 13 &nbsp;&nbsp; c) Не использует key &nbsp;&nbsp; d) Использует секретный keyword, поэтому буквы сдвигаются на разное число

**A28.** В задаче с EXIF какая metadata создавала риск приватности?  
a) Размер файла &nbsp;&nbsp; b) Colour space &nbsp;&nbsp; c) Значение ISO &nbsp;&nbsp; d) GPS latitude и longitude

**A29.** Какое утверждение о encoding (Base64, Hex) против encryption (Vigenère) верно?  
a) Encoding обратит любой с подходящей операцией decoding; encryption требует key &nbsp;&nbsp; b) Ни то, ни другое не обратимо &nbsp;&nbsp; c) Обоим нужен секретный key &nbsp;&nbsp; d) Encoding сильнее encryption

### Team 4: Ghidra

**A30.** Кто и когда выпустил Ghidra публично?  
a) U.S. NSA, 5 марта 2019 &nbsp;&nbsp; b) GCHQ, 2016 &nbsp;&nbsp; c) OWASP, 2021 &nbsp;&nbsp; d) Microsoft, 2010

**A31.** Что делает **disassembler**?  
a) Компилирует исходный код &nbsp;&nbsp; b) Выдаёт C-like pseudocode &nbsp;&nbsp; c) Шифрует binaries &nbsp;&nbsp; d) Переводит machine instructions в assembly

**A32.** Что делает **decompiler**?  
a) Запускает программу в sandbox &nbsp;&nbsp; b) Сам обнаруживает вирусы &nbsp;&nbsp; c) Удаляет неиспользуемые функции &nbsp;&nbsp; d) Показывает логику программы в C-like виде

**A33.** Какая функция Ghidra показывает, где используется функция, строка или адрес?  
a) Cross-references &nbsp;&nbsp; b) Scripting &nbsp;&nbsp; c) Symbol tree &nbsp;&nbsp; d) Function graph

**A34.** Какой файл команда анализировала в lab?  
a) Java-файл .jar &nbsp;&nbsp; b) Образ Linux kernel &nbsp;&nbsp; c) Native ARM64 library (`libimage_processing_util_jni.so`) из Android APK &nbsp;&nbsp; d) Игра Windows .exe

**A35.** Какой формат и архитектуру Ghidra сообщил для этой library?  
a) Mach-O, PowerPC &nbsp;&nbsp; b) ELF shared library, 64-bit little-endian AArch64 (ARM64) &nbsp;&nbsp; c) ELF, 16-bit MIPS &nbsp;&nbsp; d) PE file, 32-bit x86

**A36.** Что является **ограничением** Ghidra по словам команды?  
a) Он дорогой &nbsp;&nbsp; b) Не открывает EXE &nbsp;&nbsp; c) Obfuscation и packing усложняют анализ &nbsp;&nbsp; d) Поддерживает только один процессор

**A37.** Какой похожий инструмент «мощный, но продвинутые возможности могут требовать платной лицензии»?  
a) IDA &nbsp;&nbsp; b) Ghidra &nbsp;&nbsp; c) radare2 &nbsp;&nbsp; d) Cutter

### Team 5: OWASP Dependency-Check

**A38.** Dependency-Check — это инструмент для:  
a) Penetration testing работающего web server &nbsp;&nbsp; b) Захвата packets &nbsp;&nbsp; c) Software Composition Analysis (SCA): поиска известных уязвимостей в dependencies проекта &nbsp;&nbsp; d) Аудита Wi-Fi

**A39.** Что такое **OWASP WebGoat**?  
a) База уязвимостей &nbsp;&nbsp; b) Firewall &nbsp;&nbsp; c) Намеренно уязвимое учебное приложение для изучения web security &nbsp;&nbsp; d) Дистрибутив Linux

**A40.** Какая организация ведёт **NVD** (National Vulnerability Database)?  
a) GCHQ &nbsp;&nbsp; b) NSA &nbsp;&nbsp; c) OWASP &nbsp;&nbsp; d) NIST

**A41.** Сопоставьте термины: CVE, CVSS, CPE.  
a) CVE = vendor, CVSS = patch, CPE = exploit &nbsp;&nbsp; b) CVE = severity score, CVSS = имя продукта, CPE = ID уязвимости &nbsp;&nbsp; c) CVE = запись об отдельной уязвимости, CVSS = оценка severity, CPE = описание затронутого продукта/версии &nbsp;&nbsp; d) Все три — сканеры

**A42.** Что делает опция `--noupdate`?  
a) Удаляет cache &nbsp;&nbsp; b) Пропускает обновление базы и использует локальные кэшированные данные &nbsp;&nbsp; c) Только обновляет данные NVD &nbsp;&nbsp; d) Не даёт записать отчёт

**A43.** Сколько уязвимых dependencies показал отчёт по WebGoat?  
a) 9 &nbsp;&nbsp; b) 97 &nbsp;&nbsp; c) 0 &nbsp;&nbsp; d) 45

**A44.** Какой диапазон CVSS — **HIGH**?  
a) 7.0–8.9 &nbsp;&nbsp; b) 9.0–10.0 &nbsp;&nbsp; c) 0.1–3.9 &nbsp;&nbsp; d) 4.0–6.9

**A45.** CVE-2016-7103 (jQuery UI XSS) имел CVSS v3 score 6.1. Какая это severity?  
a) Medium &nbsp;&nbsp; b) Low &nbsp;&nbsp; c) Critical &nbsp;&nbsp; d) High

**A46.** Почему NVD API key надо держать в секрете?  
a) Это пароль админа WebGoat &nbsp;&nbsp; b) Он не секретный &nbsp;&nbsp; c) Он расшифровывает отчёт &nbsp;&nbsp; d) Он авторизует API-запросы к NVD; ему не место в публичных отчётах и source control

### Team 6: Deepfakes

**A47.** Какой инструмент демонстрировала команда deepfake?  
a) Deep-Live-Cam &nbsp;&nbsp; b) DeepFaceLab &nbsp;&nbsp; c) Photoshop &nbsp;&nbsp; d) FaceApp

**A48.** Какие две AI-модели команда скачала для Deep-Live-Cam?  
a) VGG16 и MobileNet &nbsp;&nbsp; b) GPT и BERT &nbsp;&nbsp; c) inswapper_128_fp16.onnx и gfpgan-1024.onnx &nbsp;&nbsp; d) yolo и resnet

**A49.** Какой score F-Secure дал выводу webcam команды?  
a) 100/100 &nbsp;&nbsp; b) 50/100 &nbsp;&nbsp; c) 9/100 &nbsp;&nbsp; d) 91/100

**A50.** Что из этого **не** входит в частые типы deepfake, перечисленные командой?  
a) Voice cloning &nbsp;&nbsp; b) SQL injection &nbsp;&nbsp; c) Face swapping &nbsp;&nbsp; d) Facial reenactment

**A51.** Какое утверждение об обнаружении deepfake верно по словам команды?  
a) Detectors никогда не дают false positives &nbsp;&nbsp; b) Ни один detector не надёжен на 100% &nbsp;&nbsp; c) Datasets всегда полные &nbsp;&nbsp; d) Deep-Live-Cam умеет обнаруживать deepfakes

## Part B: Письменные вопросы

### Team 1: Wireshark

**B1.** Что такое Wireshark и каковы три главные причины им пользоваться?

**B2.** Назовите четыре слоя, которые Wireshark показывает при разборе packet, и какую информацию несёт каждый.

**B3.** Объясните TCP three-way handshake. Чем UDP отличается от TCP?

**B4.** В чём разница между capture и display filter? Приведите два примера filters из презентации.

**B5.** Почему для использования Wireshark нужно разрешение и какие у него ограничения для зашифрованного трафика?

### Team 2: Aircrack-ng

**B6.** Назовите шесть программ пакета Aircrack-ng и что делает каждая.

**B7.** Опишите шаги live demo: от поиска адаптера до "KEY FOUND".

**B8.** Сравните WEP, WPA2 и WPA3: encryption, слабое место и вердикт.

**B9.** «Encryption is only as strong as the password behind it.» Объясните это на числах команды.

**B10.** Какие четыре фазы у профессионального Wi-Fi аудита и какие две отличают аудит от преступления?

**B11.** Перечислите шесть настроек, рекомендованных командой для защиты своего Wi-Fi.

### Team 3: CyberChef

**B12.** Что такое CyberChef и чем он особенный?

**B13.** Объясните разницу между encoding (Base64, Hex, URL encoding, binary) и encryption (Caesar, Vigenère).

**B14.** Что такое EXIF metadata и почему задача с EXIF была уроком security?

**B15.** Заключительный вопрос команды: «Если вы получили закодированные или скрытые данные, как узнать, что внутри?» Ответьте.

### Team 4: Ghidra

**B16.** Что такое reverse engineering? Дайте workflow из четырёх шагов и три применения.

**B17.** Объясните разницу между disassembling и decompiling. Восстанавливает ли Ghidra исходный код?

**B18.** Опишите lab команды: что анализировали, по какому workflow и что нашли.

**B19.** Назовите главные сильные стороны и ограничения Ghidra и сравните с одним похожим инструментом.

### Team 5: OWASP Dependency-Check

**B20.** Почему software dependencies важны для security? На какие три вопроса отвечает SCA?

**B21.** Объясните, как работает Dependency-Check: от данных NVD до отчёта.

**B22.** Объясните каждую часть команды: `dependency-check.bat --project "WebGoat" --scan "C:\...\WebGoat-main" --out "C:\reports" --format HTML --noupdate`

**B23.** Подытожьте находки по WebGoat и объясните, почему совпадение по CVE не доказывает, что систему можно взломать.

### Team 6: Deepfakes

**B24.** Что такое deepfakes, как их делают и какие четыре частых типа?

**B25.** Почему deepfakes — cybersecurity threat? Дайте четыре категории угроз с примерами.

**B26.** Объясните четырёхшаговый процесс face swapping в Deep-Live-Cam и тест обнаружения команды.

**B27.** Какие меры prevention и этики рекомендовала команда? Как проверить подозрительный запрос в видеозвонке?

## Part C: Ответы на Multiple Choice

| Q | Ans | Почему |
|---|---|---|
| A1 | a | "A free and open-source network protocol analyzer" |
| A2 | a | Capture → Filter → Inspect → Explain (итоговый слайд команды) |
| A3 | d | Npcap поддерживает захват packets на Windows; USBPcap был опционален и не нужен |
| A4 | c | Filters сужают вид; захваченные packets остаются |
| A5 | a | Client SYN → server SYN-ACK → client ACK |
| A6 | a | A = IPv4, AAAA = IPv6 |
| A7 | b | ICMP переносит диагностические сообщения; это не transport protocol |
| A8 | b | TCP 443 (команда генерировала HTTPS-трафик через `curl`) |
| A9 | a | Сохранено как `Wireshark_Practical_Demo.pcapng` |
| A10 | a | TLS шифрует application data |
| A11 | d | Command-line suite для 802.11; первый релиз 2006, написан на C, GPL v2 |
| A12 | d | `airmon-ng start wlo1` → interface `wlo1mon` |
| A13 | b | `airodump-ng wlo1mon` перечисляет сети, channel, encryption, signal |
| A14 | b | Клиент переподключается и заново делает WPA handshake, который захватывается |
| A15 | a | `aircrack-ng -w wordlist.txt -b <BSSID> handshake-09.cap` |
| A16 | d | WEP (1997): ключи восстанавливаются из трафика за минуты |
| A17 | c | AES-CCMP силён; пароль можно подбирать offline без rate limit |
| A18 | c | SAE блокирует offline-подбор; «transition mode» всё ещё можно downgrade |
| A19 | d | KRACK (2017) |
| A20 | d | PMF (802.11w) блокирует принудительные отключения |
| A21 | a | GCHQ |
| A22 | c | 600+ операций, работает в браузере, drag and drop |
| A23 | d | Binary data → текст 64 символами |
| A24 | c | Основание 16 |
| A25 | d | 13 позиций |
| A26 | d | `%20` → пробел |
| A27 | d | Keyword даёт разные сдвиги; Caesar — один фиксированный |
| A28 | d | GPS location (51°30'N, 0°7'W) отпускного фото «do not publish» |
| A29 | a | Encoding — не защита; декодирует любой |
| A30 | a | NSA, 5 марта 2019; полный исходный код 4 апреля 2019 |
| A31 | d | Machine code → assembly |
| A32 | d | C-like pseudocode |
| A33 | a | Cross-references |
| A34 | c | `lib/arm64-v8a/libimage_processing_util_jni.so` |
| A35 | b | ELF shared library, 64-bit, little-endian, AArch64 |
| A36 | c | Также: нужна практика, вывод decompiler может вводить в заблуждение, не доказывает ни безопасность, ни вредоносность |
| A37 | a | IDA / IDA Free |
| A38 | c | SCA |
| A39 | c | Намеренно уязвимое учебное приложение OWASP |
| A40 | d | NIST |
| A41 | c | CVE = запись, CVSS = оценка, CPE = продукт/версия |
| A42 | b | Использует локальный cache, поэтому обновляйте данные отдельно |
| A43 | a | 97 проверено (94 уникальных), **9 уязвимых**, 45 vulnerabilities, 0 suppressed |
| A44 | a | 7.0–8.9 |
| A45 | a | 4.0–6.9 = Medium |
| A46 | d | Не допускать в отчёты и source control |
| A47 | a | Deep-Live-Cam (open source, замена лица на webcam в реальном времени) |
| A48 | c | inswapper_128_fp16.onnx + gfpgan-1024.onnx, лежат в папке models |
| A49 | d | 91/100, классифицировано как deepfake |
| A50 | b | Четыре типа: face swapping, voice cloning, facial reenactment, AI-generated videos |
| A51 | b | Также: атакующие адаптируются, datasets бывают смещены, false positives бьют по доверию |

## Part D: Образцовые ответы на письменные вопросы

### Team 1: Wireshark

**B1.** Wireshark — это **free, open-source network protocol analyzer**: захватывает packets и показывает их детали в читаемом виде, пакет за пакетом. Им пользуются для (1) **troubleshooting**: неудачные соединения, задержки, retransmissions, проблемы DNS; (2) **learning**: смотреть, как работают TCP, UDP, DNS и ICMP; (3) **security analysis**: расследовать необычные адреса назначения, порты или повторные попытки соединения. Девиз команды: *"Wireshark provides visibility. Human analysis provides meaning."*

**B2.**

| Layer | Пример protocol | Информация |
|---|---|---|
| Link | Ethernet II | **MAC addresses** источника и назначения (локальная сеть) |
| Network | IPv4 | **IP addresses** источника и назначения |
| Transport | TCP или UDP | **Ports**, sequence numbers, flags |
| Application | DNS, TLS, HTTP | Что делает приложение (query, зашифрованные данные, ...) |

В примере ICMP слой Ethernet II показал MACs, IPv4 — IPs, а ICMP — тип echo, sequence number и checksum.

**B3.** TCP — **connection-oriented и надёжный**: до отправки данных клиент шлёт **SYN** (запрос соединения), сервер отвечает **SYN-ACK**, клиент подтверждает **ACK**. Acknowledgements и retransmission дают надёжность; sequence numbers — порядок. **UDP — connectionless**: шлёт datagrams без handshake, меньше overhead и подходит для чувствительного ко времени трафика. UDP могут использовать DNS, DHCP и QUIC. DNS обычно использует UDP port 53, в некоторых случаях TCP.

**B4.** **Capture** собирает каждый packet на выбранном interface за время session. **Display filter** меняет только то, что **показано**: остальной capture не удаляется. Примеры: `tcp`, `udp`, `dns`, `icmp`, `tcp.flags.syn == 1` (SYN packets) и `dns.qry.name == "example.com"`.

**B5.** В captures могут быть **личные или конфиденциальные данные**, поэтому захватывайте только свой трафик или сети, которые вам **разрешено** мониторить, аккуратно храните и передавайте captures и делитесь только нужным evidence. Ограничения: Wireshark видит только трафик, дошедший до выбранного interface, а не все packets всех сетей, и **HTTPS/TLS шифрует application data**, так что защищённое содержимое страниц не показать. Один packet тоже не доказывает атаку: нужны контекст и паттерны.

### Team 2: Aircrack-ng

**B6.**

| Program | Задача |
|---|---|
| airmon-ng | Переводит Wi-Fi карту в **monitor mode** |
| airodump-ng | **Захватывает** 802.11 frames и перечисляет соседние сети |
| aireplay-ng | **Инжектит** frames (например deauth), чтобы проверить реакцию сети |
| aircrack-ng | **Проверяет** стойкость WEP keys и WPA/WPA2 passphrases |
| airdecap-ng | **Расшифровывает** captures, когда ключ уже известен |
| airbase-ng | **Эмулирует access point** для тестирования клиентских устройств |

**B7.**

`ip a → airmon-ng check kill → airmon-ng start → airodump-ng scan → lock on target → confirm client → aireplay-ng deauth → aircrack-ng + wordlist → KEY FOUND → ls`

1. `ip a`: найти беспроводной адаптер (wlo1). 2. `sudo airmon-ng check kill`: остановить мешающие процессы вроде wpa_supplicant. 3. `sudo airmon-ng start wlo1`: monitor mode (новый interface wlo1mon). 4. `sudo airodump-ng wlo1mon`: пассивное сканирование сетей (channel, encryption, signal). 5. `airodump-ng -c 6 --bssid <BSSID> -w ./handshake wlo1mon`: закрепиться на одной сети и писать packets в файл. 6. Убедиться, что в списке stations есть подключённый клиент. 7. `aireplay-ng --deauth 3 -a <BSSID> -c <client>`: отключить клиента, чтобы он переподключился и захватился **WPA handshake**. 8. `aircrack-ng -w wordlist.txt -b <BSSID> handshake-09.cap`: проверить wordlist по handshake. 9. **KEY FOUND**: слабый словарный тестовый пароль был в списке. 10. `ls`: файл .cap, логи и wordlist. Всё это — просто чтение и запись файлов.

**B8.**

| | WEP (1997) | WPA2 (2004) | WPA3 (2018) |
|---|---|---|---|
| Encryption | RC4 с короткими повторяющимися IVs | AES-CCMP | AES + handshake SAE ("Dragonfly") |
| Слабое место | Ключи утекают из захваченного трафика, ломаются за минуты | Записавший вход может подбирать пароль **offline** | Offline-подбор заблокирован; «transition mode» можно downgrade |
| Вердикт | **Сломан: не использовать** | Безопасен только с сильным паролем | Текущий стандарт |

**B9.** В WPA2 шифр AES силён. Слабое звено — **пароль, выбранный человеком**. Пространство поиска: 8 строчных букв ≈ **2.1 × 10¹¹**; 8 букв разного регистра и цифры ≈ **2.2 × 10¹⁴**; 12 букв разного регистра и цифры ≈ **3.2 × 10²¹**, примерно в **15 миллионов раз** больше пространства из 8 символов. Каждый лишний символ умножает работу. Но словарное слово или частый пароль сводят всё почти к нулю, потому что атакующие сначала пробуют wordlists. Именно поэтому демо нашло ключ.

**B10.** (1) **Permission**: письменное разрешение и согласованный scope (какие сети, когда и как). (2) **Discovery**: составить карту сетей и устройств в scope. (3) **Assessment**: проверить конфигурацию и стойкость паролей против известных слабостей. (4) **Report**: объяснить находки простым языком и рекомендовать исправления. **Шаги 1 и 4** отличают аудит от преступления: средние шаги технически то же, что делает атакующий. Названные законы: южнокорейский Information and Communications Network Act, американский Computer Fraud and Abuse Act, британский Computer Misuse Act 1990 и статья 272 УК России.

**B11.** (1) Перейти на **WPA3** (WPA3-only, когда все устройства поддерживают). (2) Требовать **PMF** (802.11w), чтобы блокировать принудительные отключения. (3) Использовать **длинный passphrase**: 12+ случайных символов или несколько несвязанных слов. (4) Отключить **WPS**: его PIN — давно известное слабое место. (5) **Обновлять firmware**, чтобы закрывать дыры вроде KRACK. (6) Держать **гостей и IoT** в отдельной сети.

### Team 3: CyberChef

**B12.** CyberChef — это **free, open-source, web-based tool developed by GCHQ** для анализа, encoding, decoding, encrypting, decrypting и преобразования данных. Особенность: **600+ встроенных операций**, обработка **прямо в браузере** и простые **drag-and-drop** «recipes» (цепочки операций, как в multi-layer задаче 11).

**B13.** **Encoding** меняет представление данных для хранения или передачи: Base64 (binary в текст 64 символами), Hex (основание 16, 0–9 и A–F), URL/percent encoding (`%20` = пробел), binary (0 и 1). **Секрета нет**: прочитает любой, применив соответствующий decode, поэтому **confidentiality не даёт**. **Encryption** скрывает смысл с помощью **key**: Caesar shift сдвигает все буквы на одно число (ROT13 — частный случай со сдвигом 13); Vigenère использует **keyword**, поэтому разные буквы сдвигаются на разное число. Учтите: Caesar и ROT13 ломаются тривиально, потому что всего 25 возможных сдвигов.

**B14.** **EXIF** — metadata внутри изображений: модель камеры, дата, время, местоположение и настройки камеры. Фото из задачи (Google Pixel 7a) содержало **GPS-координаты** и скрытый flag в user comment (`CTF{metadata_outlives_the_photo}`), хотя в описании было «do not publish». Урок: опубликованное фото может раскрыть, **где и когда** его сняли. Удаляйте metadata перед публикацией. Задача 8 показала то же про **response headers**, раскрывающие слишком много.

**B15.** Распознать формат по символам: Base64 использует A–Z, a–z, 0–9, + и / с padding `=`; hex — только 0–9 и A–F; binary — только 0 и 1; коды `%xx` значат URL encoding; читаемые, но перемешанные буквы намекают на ROT13, Caesar или Vigenère. Применить **соответствующую операцию decode** в CyberChef, проверить, читается ли результат, и если нет — добавить следующую операцию (данные могут быть закодированы **несколько раз**). Для изображений и web-ответов посмотреть **metadata (EXIF) или headers**. Операция "Magic" в CyberChef может сама предложить вероятный decoding (added: этого не было на слайдах команды).

### Team 4: Ghidra

**B16.** **Reverse engineering** идёт **назад от скомпилированной программы**, чтобы понять её структуру и поведение. Workflow:

`Program file (EXE, DLL, ELF, .so) → Analysis (architecture, functions, strings) → Interpretation (assembly + pseudocode) → Findings (documented with evidence)`

Применение: **исследование malware и vulnerabilities**, **анализ совместимости и legacy software**, **digital forensics и техническое обучение**.

**B17.** **Disassembler** переводит machine instructions в **assembly** для выбранной архитектуры CPU. **Decompiler** делает из machine code читаемый **C-like pseudocode**. **Нет**: Ghidra **не** восстанавливает исходный код в точности. Pseudocode — **приближение**, помогающее рассуждать о программе, и оно может быть неточным или вводить в заблуждение.

**B18.** Target: из Android APK извлекли **native ARM64 library** `lib/arm64-v8a/libimage_processing_util_jni.so` и импортировали. Workflow: **Extract** (открыть APK, достать library) → **Import** (в non-shared Ghidra project) → **Analyze** (Auto-Analyze; посмотреть архитектуру и symbols) → **Inspect** (открыть JNI-функцию в Decompiler). Находки: **ELF shared library, 64-bit little-endian AArch64**; JNI-функция `Java_androidx_camera_core_ImageProcessingUtil_nativeConvertAndroid420ToABGR`; вызовы API **AndroidBitmap и ANativeWindow**; control flow: получить buffers → lock окно Surface → вызвать внутренние функции → unlock/release. **Подтверждённое evidence отделили от предположений**.

**B19.** **Strengths:** free и open source; много форматов файлов и процессорных архитектур; встроенные disassembler, decompiler и средства анализа; расширяется скриптами и plugins; хорошая документация и сообщество. **Limitations:** нужна практика чтения низкоуровневого кода; вывод decompiler может вводить в заблуждение; obfuscation и packing усложняют анализ; он **не** доказывает автоматически, безопасен software или вредоносен. *"A tool supports investigation; the analyst still validates conclusions."* **Сравнение:** IDA мощный, но продвинутые функции могут требовать платной лицензии; Binary Ninja коммерческий; radare2/Cutter — open source, но кривая обучения круче.

### Team 5: OWASP Dependency-Check

**B20.** Современные приложения **переиспользуют libraries, frameworks и packages**. Уязвимый сторонний компонент приносит risk, **даже если ваш код безопасен** (inherited exposure), поэтому командам нужен инвентарь компонентов, версий и advisories. SCA отвечает: **WHAT?** какие компоненты есть; **WHICH?** какие версии попадают в известные уязвимые диапазоны; **SO WHAT?** как приоритизировать исправления.

**B21.**

`NVD records (CVE + affected versions) → Dependency-Check downloads/updates local data → Scan compares detected components → HTML report lists matches`

Dependency-Check анализирует файлы проекта и evidence о dependencies (package metadata, file fingerprints), определяет продукты и версии и сопоставляет их с записями об уязвимостях (**CVEs**) по данным **NVD** от NIST и другим источникам. **NVD API key** ускоряет загрузку данных (`--updateonly --nvdApiKey KEY`). Результат — отчёт (HTML, JSON или XML) с совпадениями **для расследования**.

**B22.** `--project "WebGoat"`: метка scan. `--scan "<path>"`: анализируемая папка или файл (должен быть правильный путь распакованного проекта). `--out "C:\reports"`: куда писать отчёт (`dependency-check-report.html`). `--format HTML`: отчёт для браузера. `--noupdate`: **пропустить обновление базы** и использовать локальный cache, поэтому данные NVD обновляйте отдельно, когда нужны свежие записи.

**B23.** Dependency-Check 13.0.0 просканировал **97 dependencies (94 уникальных)** и нашёл **9 уязвимых dependencies** с **45 vulnerabilities** (0 suppressed). Примеры: Bootstrap 3.1.1 (Medium, 8 CVE), несколько версий **jQuery** и **jQuery UI** (Medium; звёздочка отмечает известную эксплуатируемую уязвимость) и **Underscore 1.10.2 (High)**. Пример CVE-2016-7103: **XSS** в jQuery UI, CVSS 6.1 = Medium. Совпадение **не доказывает exploitability**: надо проверить затронутую версию, достижим ли уязвимый **code path**, конфигурацию, exploitability и есть ли patch. Находки могут быть **false positives**, и scan не был penetration test работающего WebGoat. После подтверждения находки: **обновить до исправленной версии и просканировать снова**.

### Team 6: Deepfakes

**B24.** Deepfakes — это **images, videos or audio generated or manipulated with AI**. AI анализирует черты лица, голоса или движения; затем machine-learning models создают или изменяют медиа так, будто человек говорит или делает то, чего не было. Четыре типа: **face swapping, voice cloning, facial reenactment, AI-generated videos**.

**B25.** (1) **Financial fraud**: выдать себя за руководителя фальшивым видео или голосом и велеть перевести деньги. (2) **Social engineering**: фальшивыми голосами или видео вызвать доверие и выманить у сотрудников конфиденциальную информацию. (3) **Misinformation**: распространять манипулированные видео и ложные заявления. (4) **Impersonation**: выдавать себя за другого online и вредить личности или репутации. Deepfakes делают обманный запрос **убедительным**, потому что он будто исходит от доверенного человека.

**B26.**

`Source face (features extracted) → Target media → AI processing (map, blend, align movement and lighting) → Output (realistic face swap)`

Setup: Python 3.12.10, virtual environment, нужные библиотеки и две модели (`inswapper_128_fp16.onnx`, `gfpgan-1024.onnx`) в папке models. Live demo: около 36 ms latency при примерно 28.7 FPS (real-time). Detection: вывод webcam загрузили в **F-Secure**, и он классифицировал его как **deepfake со score 91/100**. Сам Deep-Live-Cam deepfakes **не** обнаруживает. Ограничения detectors: атакующие адаптируются, datasets бывают смещены или неполны, false positives бьют по доверию, и **ни один detector не надёжен на 100%**.

**B27.** **Verify authenticity** (многослойное обнаружение плюс проверка человеком); **protect privacy** (собирать минимум личных данных); **strengthen safeguards** (access controls, обучение сотрудников, надзор); **use responsibly** (создавать synthetic media только этично); **obtain consent**. Для видеозвонка: *"Seeing is no longer believing, verify before you trust."* Подтвердите именно этот запрос по **отдельному известному каналу связи** (перезвоните на известный номер) до действия.
