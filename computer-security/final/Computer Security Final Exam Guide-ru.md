# Computer Security: Final Exam Guide

> **Что вошло (scope note)**
>
> Это перевод *Final Exam Guide* профессора (Q1–Q101). Ответ дан на английском — это ожидаемая формулировка, — под ним русский перевод.

### Final Exam Guide: Security Basics

| Question | Answer |
|---|---|
| **Q1. What does computer security protect?**<br>Что защищает computer security? | It protects information, systems and services against unauthorized access, improper change and disruption.<br>*Защищает информацию, системы и сервисы от несанкционированного доступа, неправомерного изменения и нарушения работы.* |
| **Q2. What is confidentiality?**<br>Что такое confidentiality? | Keeping information accessible only to authorized people.<br>*Информация доступна только авторизованным людям.* |
| **Q3. What is integrity?**<br>Что такое integrity? | Protecting information against improper change and destruction.<br>*Защита информации от неправомерного изменения и уничтожения.* |
| **Q4. What is availability?**<br>Что такое availability? | Keeping information and services usable by authorized people when needed.<br>*Информацией и сервисами могут пользоваться авторизованные люди, когда это нужно.* |
| **Q5. Why use defense in depth?**<br>Зачем нужна defense in depth? | Several protection layers reduce the harm when one control fails.<br>*Несколько слоёв защиты уменьшают вред, когда один control отказывает.* |

### Assets, Threats and Risk

| Question | Answer |
|---|---|
| **Q6. What is an asset?**<br>Что такое asset? | Something valuable that needs protection.<br>*Нечто ценное, что нужно защищать.* |
| **Q7. What is a threat?**<br>Что такое threat? | A possible cause of harm to an asset.<br>*Возможная причина вреда asset-у.* |
| **Q8. What is a vulnerability?**<br>Что такое vulnerability? | A weakness that a threat can exploit.<br>*Слабость, которую threat может использовать.* |
| **Q9. What is a security control?**<br>Что такое security control? | A safeguard that reduces risk.<br>*Защитная мера, снижающая risk.* |
| **Q10. What is risk?**<br>Что такое risk? | The likelihood and impact of harm to an asset.<br>*Вероятность (likelihood) и последствия (impact) вреда asset-у.* |
| **Q11. How did our class matrix calculate risk?**<br>Как наша матрица из класса считала risk? | Likelihood × impact. A likelihood of 3 and impact of 3 give 9: High.<br>*Likelihood × impact. Likelihood 3 и impact 3 дают 9: High.* |

### Social Engineering and Phishing

| Question | Answer |
|---|---|
| **Q12. What is social engineering?**<br>Что такое social engineering? | Using deception to influence a person into taking an unsafe action.<br>*Использование обмана, чтобы подтолкнуть человека к небезопасному действию.* |
| **Q13. What is phishing?**<br>Что такое phishing? | A deceptive message that seeks information or an unsafe action.<br>*Обманное сообщение, добивающееся информации или небезопасного действия.* |
| **Q14. What is spear phishing?**<br>Что такое spear phishing? | Phishing tailored to a specific person, role or group.<br>*Phishing, нацеленный на конкретного человека, роль или группу.* |
| **Q15. What is smishing?**<br>Что такое smishing? | Phishing through SMS or text messages.<br>*Phishing через SMS или текстовые сообщения.* |
| **Q16. What is vishing?**<br>Что такое vishing? | Phishing through voice contact.<br>*Phishing через голосовой контакт.* |
| **Q17. How should you respond to a suspicious request?**<br>Как реагировать на подозрительный запрос? | Pause. Verify the exact request through a separate, trusted contact route. Report it through the official channel.<br>*Остановиться. Проверить именно этот запрос по отдельному доверенному каналу. Сообщить по официальному каналу.* |

### Identity and Access Control

| Question | Answer |
|---|---|
| **Q18. What is identification?**<br>Что такое identification? | Claiming an identity, such as entering a username.<br>*Заявление своей личности, например ввод username.* |
| **Q19. What is authentication?**<br>Что такое authentication? | Checking the proof supplied for a claimed identity.<br>*Проверка доказательства, предъявленного для заявленной личности.* |
| **Q20. What is authorization?**<br>Что такое authorization? | Checking permission to perform an action on a resource.<br>*Проверка разрешения выполнить действие с ресурсом.* |
| **Q21. Why is a password plus an authenticator code MFA?**<br>Почему пароль плюс код из authenticator — это MFA? | It combines something you know with something you have.<br>*Сочетает то, что вы знаете, с тем, что у вас есть.* |
| **Q22. What is credential stuffing?**<br>Что такое credential stuffing? | Trying username and password pairs leaked from another service.<br>*Перебор пар username/password, утёкших из другого сервиса.* |
| **Q23. What is least privilege?**<br>Что такое least privilege? | Giving an account only the access needed for its assigned work.<br>*Аккаунту дают только тот доступ, который нужен для его работы.* |

### Malware and Endpoint Security

| Question | Answer |
|---|---|
| **Q24. What is malware?**<br>Что такое malware? | Software intended to cause harm.<br>*Software, предназначенный причинять вред.* |
| **Q25. How does a virus differ from a worm?**<br>Чем virus отличается от worm? | A virus infects other files. A worm spreads between systems without each user opening an infected file.<br>*Virus заражает другие файлы. Worm распространяется между системами без того, чтобы каждый пользователь открывал заражённый файл.* |
| **Q26. What is a Trojan?**<br>Что такое Trojan? | Malicious software disguised as a useful program.<br>*Вредоносный software, замаскированный под полезную программу.* |
| **Q27. What is ransomware, and what supports recovery?**<br>Что такое ransomware и что помогает восстановиться? | Ransomware encrypts data or blocks access. Protected, tested backups support recovery.<br>*Ransomware шифрует данные или блокирует доступ. Восстановиться помогают защищённые и проверенные backups.* |
| **Q28. What does a keylogger do?**<br>Что делает keylogger? | It records keystrokes, including sensitive information.<br>*Записывает нажатия клавиш, включая чувствительную информацию.* |
| **Q29. What should you do if you suspect infection?**<br>Что делать при подозрении на заражение? | Stop sensitive work, report promptly to IT, and follow their instructions.<br>*Прекратить чувствительную работу, быстро сообщить в IT и следовать их инструкциям.* |

### Networking Fundamentals

| Question | Answer |
|---|---|
| **Q30. What does an IP address identify?**<br>Что идентифицирует IP address? | A network interface used to send and receive packets.<br>*Сетевой interface, через который отправляют и получают packets.* |
| **Q31. What does a port number identify?**<br>Что идентифицирует port number? | A service endpoint on a device.<br>*Конечную точку сервиса на устройстве.* |
| **Q32. What does DNS do?**<br>Что делает DNS? | It looks up domain names and returns records such as IP addresses.<br>*Ищет доменные имена и возвращает записи, например IP addresses.* |
| **Q33. How does a switch differ from a router?**<br>Чем switch отличается от router? | A switch connects devices within a LAN. A router forwards packets between networks.<br>*Switch соединяет устройства внутри LAN. Router пересылает packets между сетями.* |
| **Q34. How does TCP differ from UDP?**<br>Чем TCP отличается от UDP? | TCP supports reliable, ordered delivery. UDP sends datagrams without a TCP-style connection handshake.<br>*TCP обеспечивает надёжную доставку по порядку. UDP шлёт datagrams без handshake, как у TCP.* |
| **Q35. What protection does HTTPS add to HTTP?**<br>Какую защиту HTTPS добавляет к HTTP? | TLS encrypts web content in transit and supports server identity checks.<br>*TLS шифрует web-содержимое при передаче и поддерживает проверку личности сервера.* |

### Network Defense and Secure Wi-Fi

| Question | Answer |
|---|---|
| **Q36. What does a firewall do?**<br>Что делает firewall? | It allows or blocks network traffic according to rules.<br>*Разрешает или блокирует сетевой трафик по правилам.* |
| **Q37. How does an IDS differ from an IPS?**<br>Чем IDS отличается от IPS? | An IDS detects suspicious activity and alerts. An IPS can also block detected traffic.<br>*IDS обнаруживает подозрительную активность и оповещает. IPS может ещё и блокировать обнаруженный трафик.* |
| **Q38. What is network segmentation?**<br>Что такое network segmentation? | Separating network groups and controlling traffic between them.<br>*Разделение сети на группы и контроль трафика между ними.* |
| **Q39. Which Wi-Fi mode was preferred when all devices supported it?**<br>Какой режим Wi-Fi предпочтителен, когда все устройства его поддерживают? | WPA3-Personal. |

### Security Testing: Purpose and Evidence

| Question | Answer |
|---|---|
| **Q40. What is ethical hacking?**<br>Что такое ethical hacking? | Testing a system with permission to find and help fix security weaknesses.<br>*Тестирование системы с разрешения, чтобы найти и помочь исправить слабости.* |
| **Q41. Why must a tester have permission?**<br>Почему тестировщику нужно разрешение? | Testing affects other people's systems and data. The owner must approve the test and its scope.<br>*Тестирование затрагивает чужие системы и данные. Владелец должен одобрить тест и его scope.* |
| **Q42. What is the purpose of a security tool?**<br>Зачем нужен security tool? | To collect evidence about a particular part of a system's security.<br>*Чтобы собрать evidence об определённой части безопасности системы.* |
| **Q43. Why compare a system before and after a correction?**<br>Зачем сравнивать систему до и после исправления? | To check whether the correction changed the behaviour as intended.<br>*Проверить, изменило ли исправление поведение так, как задумано.* |
| **Q44. Can one tool prove that a whole system is secure?**<br>Может ли один инструмент доказать, что вся система безопасна? | No. Each tool examines a particular part of the system.<br>*Нет. Каждый инструмент проверяет свою часть системы.* |

### Nmap: Main Use and Observations

| Question | Answer |
|---|---|
| **Q45. What is Nmap mainly used for?**<br>Для чего в основном нужен Nmap? | Discovering network devices and services, and checking which services are reachable.<br>*Находить сетевые устройства и сервисы и проверять, какие сервисы доступны.* |
| **Q46. Why do security teams use Nmap?**<br>Зачем security-команды используют Nmap? | To identify exposed services and review whether they should be accessible.<br>*Выявить открытые наружу сервисы и проверить, должны ли они быть доступны.* |
| **Q47. What changed when the demo web server started?**<br>Что изменилось, когда запустили demo web server? | Nmap showed that the web service was accepting network connections.<br>*Nmap показал, что web-сервис принимает сетевые соединения.* |
| **Q48. Did Nmap itself open the service?**<br>Открыл ли сервис сам Nmap? | No. The web server opened the service. Nmap tested it and reported the result.<br>*Нет. Сервис открыл web server. Nmap проверил его и сообщил результат.* |
| **Q49. Does a reachable service prove that a system is insecure?**<br>Доказывает ли доступный сервис, что система небезопасна? | No. It shows that the service accepts connections. Its security still needs assessment.<br>*Нет. Это показывает, что сервис принимает соединения. Его безопасность ещё нужно оценить.* |

### Website Exposure: What We Observed

| Question | Answer |
|---|---|
| **Q50. What security problem did the website demonstration show?**<br>Какую проблему показала демонстрация с сайтом? | A visitor could read a fictional private file without logging in.<br>*Посетитель мог прочитать вымышленный приватный файл без входа.* |
| **Q51. Why could a visitor access the private file?**<br>Почему посетитель получил доступ к приватному файлу? | The server included it in the folder it published.<br>*Сервер включил его в опубликованную папку.* |
| **Q52. Did hiding the file's link protect the file?**<br>Защитило ли файл скрытие ссылки на него? | No. A visitor could still request the file directly.<br>*Нет. Посетитель всё равно мог запросить файл напрямую.* |
| **Q53. What correction protected the private file in the demonstration?**<br>Какое исправление защитило приватный файл? | The server published only the public folder, which excluded the private file.<br>*Сервер стал публиковать только public-папку, в которой нет приватного файла.* |
| **Q54. What showed that the correction worked?**<br>Что показало, что исправление сработало? | The private file was no longer available, while the public homepage still worked.<br>*Приватный файл стал недоступен, а публичная главная страница продолжала работать.* |

### Burp Suite: Main Use

| Question | Answer |
|---|---|
| **Q55. What is Burp Suite mainly used for?**<br>Для чего в основном нужен Burp Suite? | Examining and testing the web messages exchanged between a browser and a server.<br>*Изучать и тестировать web-сообщения между браузером и сервером.* |
| **Q56. How does Burp Proxy help an investigation?**<br>Как Burp Proxy помогает расследованию? | It lets the tester inspect requests and the server's responses.<br>*Позволяет тестировщику смотреть requests и responses сервера.* |
| **Q57. What did pausing a request let us do?**<br>Что дала пауза request? | Inspect the request before allowing it to continue to the server.<br>*Изучить request, прежде чем пропустить его на сервер.* |
| **Q58. Why did we use Repeater?**<br>Зачем использовали Repeater? | To change a request and send it again, then compare the response.<br>*Изменить request, отправить снова и сравнить response.* |
| **Q59. How did Burp's role differ from Nmap's?**<br>Чем роль Burp отличалась от роли Nmap? | Nmap checked service reachability. Burp showed how the website handled requests.<br>*Nmap проверял доступность сервиса. Burp показывал, как сайт обрабатывает requests.* |

### Burp Suite: What We Observed

| Question | Answer |
|---|---|
| **Q60. What did the private-file test reveal?**<br>Что выявил тест с приватным файлом? | The server returned fictional student data without requiring a login.<br>*Сервер отдал вымышленные данные студентов без входа.* |
| **Q61. Why did we request a file with no homepage link?**<br>Зачем запрашивали файл, на который нет ссылки с главной? | To check whether the server still allowed direct access to it.<br>*Проверить, разрешает ли сервер всё ещё прямой доступ к нему.* |
| **Q62. Why did we inspect the returned content?**<br>Зачем смотрели возвращённое содержимое? | The content showed exactly which information the server disclosed.<br>*Содержимое показало, какую именно информацию раскрыл сервер.* |
| **Q63. Why did we repeat the test after the correction?**<br>Зачем повторили тест после исправления? | To confirm that the server no longer returned the private data.<br>*Подтвердить, что сервер больше не отдаёт приватные данные.* |
| **Q64. Did Burp itself fix the website?**<br>Исправил ли сайт сам Burp? | No. We corrected the server's published folder and used Burp to verify the result.<br>*Нет. Мы исправили опубликованную папку сервера, а Burp использовали для проверки результата.* |

### Gophish and Mailpit: Main Uses

| Question | Answer |
|---|---|
| **Q65. What is Gophish mainly used for?**<br>Для чего в основном нужен Gophish? | Creating authorized phishing simulations and recording the resulting campaign events.<br>*Создавать разрешённые phishing-симуляции и записывать события кампании.* |
| **Q66. What is Mailpit mainly used for?**<br>Для чего в основном нужен Mailpit? | Capturing test email and displaying it for inspection.<br>*Перехватывать тестовую почту и показывать её для изучения.* |
| **Q67. Why did we use the tools together?**<br>Зачем использовали их вместе? | Gophish sent the simulation email. Mailpit let us receive and inspect it in the lab.<br>*Gophish отправил письмо симуляции. Mailpit позволил получить и изучить его в lab.* |
| **Q68. Did receiving an email in Mailpit prove delivery to Gmail?**<br>Доказывает ли получение письма в Mailpit доставку в Gmail? | No. It proved that the local test inbox received the message.<br>*Нет. Доказывает только, что письмо получил локальный тестовый ящик.* |
| **Q69. Why did this exercise use fictional recipients?**<br>Почему в упражнении были вымышленные получатели? | To demonstrate phishing without involving real recipients or collecting their credentials.<br>*Показать phishing, не вовлекая реальных получателей и не собирая их credentials.* |

### Email Simulation: What We Observed

| Question | Answer |
|---|---|
| **Q70. How did the simulation demonstrate phishing?**<br>Как симуляция показала phishing? | A believable email encouraged the recipient to open a linked page.<br>*Правдоподобное письмо побуждало получателя открыть страницу по ссылке.* |
| **Q71. What happened after the recipient opened the link?**<br>Что произошло, когда получатель открыл ссылку? | The classroom landing page opened, and Gophish recorded a link-click event.<br>*Открылась учебная landing page, а Gophish записал событие клика по ссылке.* |
| **Q72. What did the recorded click prove?**<br>Что доказал записанный клик? | A request reached the recipient's tracked campaign link.<br>*Что request дошёл до отслеживаемой ссылки кампании этого получателя.* |
| **Q73. Did the simulation show that a password was stolen?**<br>Показала ли симуляция кражу пароля? | No. The classroom page collected no form data or passwords.<br>*Нет. Учебная страница не собирала данные форм и пароли.* |
| **Q74. What safer habit did the demonstration teach?**<br>Какой безопасной привычке учила демонстрация? | Check unexpected requests and link destinations, then verify through a separate trusted route.<br>*Проверять неожиданные запросы и адреса ссылок, затем подтверждать по отдельному доверенному каналу.* |

### Wireshark: Main Use and Observations

| Question | Answer |
|---|---|
| **Q75. What is Wireshark mainly used for?**<br>Для чего в основном нужен Wireshark? | Capturing and examining network traffic packet by packet.<br>*Захватывать и изучать сетевой трафик packet за packet.* |
| **Q76. What information could we inspect in the packets?**<br>Какую информацию можно было смотреть в packets? | Source and destination addresses, the protocol, and details of the communication.<br>*Адреса источника и назначения, protocol и детали обмена.* |
| **Q77. What network activity did the team demonstrate?**<br>Какую сетевую активность показала команда? | Connection setup, domain-name lookups and ping requests with their replies.<br>*Установку соединения, поиск доменных имён и ping-запросы с ответами.* |
| **Q78. Why did we filter the traffic?**<br>Зачем фильтровали трафик? | To focus on the relevant packets without deleting the rest of the capture.<br>*Сосредоточиться на нужных packets, не удаляя остальной capture.* |
| **Q79. Could a normal capture show readable HTTPS page content?**<br>Может ли обычный capture показать читаемое содержимое HTTPS-страницы? | No. TLS encrypted the application content.<br>*Нет. TLS зашифровал содержимое приложения.* |

### Aircrack-ng: Main Use and Observations

| Question | Answer |
|---|---|
| **Q80. What is Aircrack-ng mainly used for?**<br>Для чего в основном нужен Aircrack-ng? | Auditing the security of authorized Wi-Fi networks.<br>*Аудит безопасности Wi-Fi сетей, на который есть разрешение.* |
| **Q81. What did the wireless capture record?**<br>Что записал беспроводной capture? | The connection handshake between a Wi-Fi client and the access point.<br>*Handshake соединения между Wi-Fi client и access point.* |
| **Q82. What did the password test do?**<br>Что делал тест пароля? | It checked candidate passphrases from a wordlist against the captured handshake.<br>*Проверял кандидатов passphrase из wordlist по захваченному handshake.* |
| **Q83. Does this method reveal every Wi-Fi password?**<br>Раскрывает ли этот метод любой пароль Wi-Fi? | No. The demonstration depended on testing a wordlist that contained the correct passphrase.<br>*Нет. Демо зависело от того, что в wordlist был правильный passphrase.* |
| **Q84. What main security lesson did the demonstration show?**<br>Какой главный урок security показала демонстрация? | Predictable Wi-Fi passwords are easier to guess. Long, unique passphrases strengthen protection.<br>*Предсказуемые пароли Wi-Fi угадать проще. Длинные уникальные passphrases усиливают защиту.* |

### CyberChef: Main Use and Observations

| Question | Answer |
|---|---|
| **Q85. What is CyberChef mainly used for?**<br>Для чего в основном нужен CyberChef? | Transforming and analyzing data, including decoding encoded text.<br>*Преобразовывать и анализировать данные, включая декодирование encoded-текста.* |
| **Q86. What did the decoding demonstrations show?**<br>Что показали демонстрации decoding? | Encoded messages became readable when we applied the matching decoding operation.<br>*Encoded-сообщения становились читаемыми после подходящей операции decoding.* |

### Ghidra: Main Use and Observations

| Question | Answer |
|---|---|
| **Q87. What is Ghidra mainly used for?**<br>Для чего в основном нужен Ghidra? | Understanding how a compiled program works when its original source code is unavailable.<br>*Понимать, как работает скомпилированная программа, когда исходного кода нет.* |
| **Q88. What did Ghidra let us inspect?**<br>Что Ghidra позволил изучить? | Program functions, their calls, and readable pseudocode describing the logic.<br>*Функции программы, их вызовы и читаемый pseudocode, описывающий логику.* |
| **Q89. How can Ghidra help a security investigation?**<br>Чем Ghidra помогает расследованию? | It helps analysts understand suspicious software and locate weaknesses in program logic.<br>*Помогает аналитикам понять подозрительный software и найти слабости в логике программы.* |
| **Q90. Does the pseudocode reproduce the original source exactly?**<br>Воспроизводит ли pseudocode исходный код точно? | No. It provides an approximation that helps analysts understand the program.<br>*Нет. Это приближение, помогающее понять программу.* |
| **Q91. Does opening a program in Ghidra prove that it is malware?**<br>Доказывает ли открытие программы в Ghidra, что это malware? | No. A malware conclusion requires evidence about the program's behaviour.<br>*Нет. Для вывода о malware нужны evidence о поведении программы.* |

### Dependency-Check: Main Use and Findings

| Question | Answer |
|---|---|
| **Q92. What is OWASP Dependency-Check mainly used for?**<br>Для чего в основном нужен OWASP Dependency-Check? | Finding known vulnerabilities associated with a project's software dependencies.<br>*Находить известные уязвимости, связанные с software dependencies проекта.* |
| **Q93. What did the WebGoat scan reveal?**<br>Что выявил scan WebGoat? | The project included library versions associated with known security vulnerabilities.<br>*В проекте есть версии библиотек с известными уязвимостями.* |
| **Q94. Why is checking dependencies important?**<br>Почему важно проверять dependencies? | A vulnerable third-party library can introduce risk into an application.<br>*Уязвимая сторонняя библиотека может принести risk в приложение.* |
| **Q95. Does a report finding prove that an attack succeeded?**<br>Доказывает ли находка в отчёте, что атака удалась? | No. It identifies a vulnerability match that needs investigation.<br>*Нет. Она указывает на совпадение с уязвимостью, которое надо расследовать.* |
| **Q96. What should developers do after confirming a finding?**<br>Что делать разработчикам после подтверждения находки? | Update the affected dependency to a fixed version, then scan again to check the correction.<br>*Обновить затронутую dependency до исправленной версии и просканировать снова для проверки.* |

### Deepfakes: Creation and Detection

| Question | Answer |
|---|---|
| **Q97. What did Deep-Live-Cam demonstrate?**<br>Что показал Deep-Live-Cam? | AI face swapping that placed a source face into the target webcam output.<br>*AI face swapping: лицо-источник помещалось в выход target webcam.* |
| **Q98. Why are deepfakes a cybersecurity concern?**<br>Почему deepfakes — проблема cybersecurity? | They can impersonate a trusted person and make a deceptive request appear convincing.<br>*Могут выдавать себя за доверенного человека и делать обманный запрос убедительным.* |
| **Q99. What did the team's detector test show?**<br>Что показал тест детектора команды? | F-Secure classified the submitted face-swapped example as a deepfake.<br>*F-Secure классифицировал присланный пример с заменой лица как deepfake.* |
| **Q100. Can a deepfake detector guarantee that a video is genuine?**<br>Может ли детектор гарантировать, что видео настоящее? | No. Detector results need review and independent verification.<br>*Нет. Результаты детектора нужно пересматривать и независимо проверять.* |
| **Q101. How should you verify a sensitive request in a video call?**<br>Как проверить чувствительный запрос в видеозвонке? | Confirm the exact request through a separate, known contact route before acting.<br>*Подтвердить именно этот запрос по отдельному известному каналу связи до действия.* |
