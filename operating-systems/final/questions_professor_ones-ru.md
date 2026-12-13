# OS and SP: Preparation of the Final Exam

<style>body { font-size: 10pt; line-height: 1.35; } li { margin: 0 0 3px; } li p { margin: 0; }</style>

Вопросы профессора: сначала оригинал на английском, под ним перевод.

1. **In File Systems mention the three Access Methods covered during class, and explain their individual advantages.**\
В File Systems назовите три Access Methods, разобранных на занятиях, и объясните преимущества каждого.

2. **In File Systems mention the three Access Methods covered during class, and explain their individual disadvantages.**\
В File Systems назовите три Access Methods, разобранных на занятиях, и объясните недостатки каждого.

3. **Mention and explain three similarities of Tree-Sructure, Acyclic Graph and General Graph**\
Назовите и объясните три сходства Tree-Structure, Acyclic Graph и General Graph.

4. **Mention and explain three differences of Tree-Sructure, Acyclic Graph and General Graph**\
Назовите и объясните три различия Tree-Structure, Acyclic Graph и General Graph.

5. **Starting from single level, explain the contribution of each logical directory structure technique and the issue they solved from the previous technique.**\
Начиная с single level, объясните вклад каждой техники logical directory structure и какую проблему предыдущей она решила.

6. **Why is the mechanism of garbage collector important for General Graph?**\
Почему механизм garbage collector важен для General Graph?

7. **In the implementation of directory structure, explain the contribution of each technique and the issue they solved from the previous technique.**\
В реализации directory structure объясните вклад каждой техники и какую проблему предыдущей она решила.

8. **How is it possible that the O notation of Hash table is (1), but its load factor could also be one?**\
Как возможно, что O notation у Hash table равна (1), но и load factor может быть равен единице?

9. **Is it possible into a Hash table to have the number of items of files to save larger than the number of slots? Explain your answer.**\
Может ли в Hash table число сохраняемых items (файлов) быть больше числа slots? Объясните ответ.

10. **Explain the logic of chaining and open addressing in hash table mechanism.**\
Объясните логику chaining и open addressing в механизме hash table.

11. **What is the difference between load factor and load balancing?**\
В чём разница между load factor и load balancing?

12. **Why is Virtual File System so important for optimal management of file systems?**\
Почему Virtual File System так важна для оптимального управления file systems?

13. **Do you agree that directory structure is the engine and file system is the backend? Explain your answer.**\
Согласны ли вы, что directory structure — это engine, а file system — backend? Объясните ответ.

14. **Explain this statement: “Every parallel execution is concurrent but not every concurrent execution is parallel”**\
Объясните утверждение: «Любое parallel execution является concurrent, но не любое concurrent execution является parallel».

15. **Can we say that one thread on one CPU core is concurrency? Explain your answer.**\
Можно ли сказать, что один thread на одном CPU core — это concurrency? Объясните ответ.

16. **We know that concurrency and parallelism work with multiple task at once. But what makes them different.**\
Мы знаем, что concurrency и parallelism работают с несколькими задачами сразу. Но что делает их разными?

17. **It is said that time-slicing is a preemptive policy executed by the mechanism of context-switching. What means “Preemptive Policy”, why is it important and how time quantum size is a tradeoff for the execution of this policy?**\
Говорят, что time-slicing — это preemptive policy, выполняемая механизмом context-switching. Что значит «Preemptive Policy», почему она важна и почему размер time quantum — это tradeoff при выполнении этой policy?

18. **Can we say that context switching happens on preemption or not? Explain your answer.**\
Можно ли сказать, что context switching происходит при preemption? Объясните ответ.

19. **Why does context switching happen only within the running and ready state of process or threads status?**\
Почему context switching происходит только между состояниями running и ready процесса или thread?

20. **Mention and explain two similarities of concurrency challenges?**\
Назовите и объясните два сходства concurrency challenges.

21. **Provide and explain the 4 conditions leading to a deadlock.**\
Приведите и объясните 4 условия, ведущие к deadlock.

22. **Explain how fairness and aging can be used to solve a starvation problem?**\
Объясните, как fairness и aging помогают решить проблему starvation.

23. **Provide and explain two similarities between Mutex and Semaphore.**\
Приведите и объясните два сходства Mutex и Semaphore.

24. **Provide and explain two differences between Mutex and Semaphore.**\
Приведите и объясните два различия Mutex и Semaphore.

25. **Someone said that “It is possible to observe concurrency and parallelism on the main memory of computer”. Explain your position.**\
Кто-то сказал: «Concurrency и parallelism можно наблюдать в main memory компьютера». Объясните свою позицию.

26. **Is it possible to experience deadlock in CPU scheduling? Explain your answer.**\
Возможен ли deadlock в CPU scheduling? Объясните ответ.

27. **What is the main difference between Virtual Machines and Containers.**\
В чём главное различие между Virtual Machines и Containers?

28. **In hardware virtualization, explain the process of full virtualization**\
В hardware virtualization объясните процесс full virtualization.

29. **In hardware virtualization, explain the process of paravirtualization**\
В hardware virtualization объясните процесс paravirtualization.

30. **In hardware virtualization, explain the process of hardware assisted virtualizatiton.**\
В hardware virtualization объясните процесс hardware assisted virtualization.

31. **What is a shadow page table and explain it importance?**\
Что такое shadow page table? Объясните её важность.

32. **Without a shadow page table, is it possible for a VM to save data on the Host Physical memory? Explain the mechanism.**\
Может ли VM сохранить данные в Host Physical memory без shadow page table? Объясните механизм.

33. **Without EPT, NPT and Shadow table, no possibility to save VMs data on the physical host memory. Explain this statement.**\
Без EPT, NPT и Shadow table нет возможности сохранить данные VM в физической памяти host. Объясните это утверждение.

34. **Can we say that Shadow table and Shadow copy in memory virtualization are the same concepts? Explain your answer.**\
Можно ли сказать, что Shadow table и Shadow copy в memory virtualization — одно и то же? Объясните ответ.

35. **What is the rationale behind talking about cloud computing when discussing the subject of virtualization in the cloud?**\
Зачем говорить о cloud computing при обсуждении темы virtualization in the cloud?

36. **Mention and explain two risks related to live migration.**\
Назовите и объясните два риска, связанных с live migration.

37. **When discussing about security challenges in virtualization, it was said that Microkernels-based Hypervisors could minimize hypervisor’s attacks. Could we say the same about Monolithic-based Hypervisors? Explain your answer.**\
При обсуждении security challenges в virtualization говорилось, что Microkernels-based Hypervisors могут минимизировать атаки на hypervisor. Можно ли сказать то же о Monolithic-based Hypervisors? Объясните ответ.

38. **How does virtualization address the CIA Triad?**\
Как virtualization обеспечивает CIA Triad?

39. **What is the dominant risk in a system having a high confidentiality, but low integrity and, availability. Explain your answer.**\
Какой риск преобладает в системе с высокой confidentiality, но низкими integrity и availability? Объясните ответ.

40. **What is the dominant risk in a system having a high confidentiality, integrity and availability. Explain your answer.**\
Какой риск преобладает в системе с высокими confidentiality, integrity и availability? Объясните ответ.

41. **Is it correct that authorization addresses the pillar of confidentiality in the CIA Triad? Explain your answer.**\
Верно ли, что authorization отвечает за столп confidentiality в CIA Triad? Объясните ответ.

42. **Explain the logic behind salting and hashing in the password-based authentication method.**\
Объясните логику salting и hashing в password-based authentication.

43. **During class, we discussed about three authentication methods. Actually, they provide complementary authentication solutions to each other as they were presented. Explain their complementarity.**\
На занятиях обсуждали три метода authentication. В том виде, как их представили, они дополняют друг друга. Объясните эту взаимодополняемость.

44. **In the access control model (who can do what?), explain the difference between RBAC and ABAC.**\
В модели access control (кто что может делать?) объясните разницу между RBAC и ABAC.

45. **Explain the logic behind the shared security responsibility in the cloud.**\
Объясните логику shared security responsibility в cloud.

46. **Provide three similarities between IaaS, PaaS and FaaS**\
Приведите три сходства IaaS, PaaS и FaaS.

47. **Provide three differences between IaaS, PaaS and FaaS**\
Приведите три различия IaaS, PaaS и FaaS.

48. **What is the difference between the buffer used in journaling and in caching?**\
Чем отличается buffer, используемый в journaling, от buffer в caching?

49. **Explain these acronyms: DDoS, MitM, SSO, VMs, EPT, NPT, IPC, Mutex, CRUD, VFS, FAT, NTFS, APFS, HDFS, RAID.**\
Расшифруйте и объясните эти акронимы: DDoS, MitM, SSO, VMs, EPT, NPT, IPC, Mutex, CRUD, VFS, FAT, NTFS, APFS, HDFS, RAID.

50. **Surprise question????**\
Сюрприз-вопрос????
