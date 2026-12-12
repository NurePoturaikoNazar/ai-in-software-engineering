# 07 Prototype P1 — протокол проходження v1.1

Проєкт: Mini Issue Tracker. Бригада ПЗПІ-23-8: Потурайко Назар, Невмовенко Всеволод.

|Поле|Значення|
|---|---|
|Хто налаштовував connections і flows|Невмовенко Всеволод (Figma, вкладка Prototype, вручну [M §17])|
|Хто проходив і перевіряв у Present|Потурайко Назар (з AI-асистентом Claude, вбудований браузер — 09, AI-13)|
|Дата налаштування / проходження|12.12.2026 / 12.12.2026|
|Робоча версія макета|Wireframes_v2 (після F2) + секція «P1 states» (node 2009:171)|
|Figma file|https://www.figma.com/design/SleuYFDJYmePCCur8SAl2H/Mini-Issue-Tracker-%E2%80%94-UX-UI--Copy-?node-id=0-1|
|Prototype (Present)|https://www.figma.com/proto/SleuYFDJYmePCCur8SAl2H/Mini-Issue-Tracker-%E2%80%94-UX-UI--Copy-?node-id=2002-4&starting-point-node-id=2002%3A4&show-proto-sidebar=1|
|Доступ|Anyone with the link → can view. Перевірено 12.12.2026: прототип відкривається без входу в обліковий запис Figma [M §22]|

> Тестові дані фіктивні (baseline M §20). Прототип симулює підготовлені стани, без backend і без довільного введення тексту.

## Flows (фактично налаштовані)

|Flow|Стартовий frame|Node|Connections|Кінцевий стан|
|---|---|---|---|---|
|Flow 1 — Create і перегляд списку|S-02-A|2002:4|P-01…P-13|P1 / S-02-A after-create (гілка Create); S-02-A / S-02-B (гілка перегляду)|
|Flow 2 — Status і comments (Member A, assignee ISS-003)|P1 / S-03 ISS-003 Member A|2009:417|P-14…P-18|P1 / S-02-B after-close; P1 / S-03 comment-failure|
|Flow 3 — Порожній список|S-02-C|2002:12|P-19, P-19a, P-19b|P1 / S-02-A one-issue|

Сценарій створення закінчується на `P1 / S-02-A after-create`: його таби і рядки навмисно не з'єднано. Інакше ISS-009 «зникла» б при переході на базові S-02-A/S-02-B, і дані між кадрами стали б неузгодженими [M §20]. Перегляд списку (P-08…P-13) — окрема гілка від базового S-02-A, 8 рядків.

Для Flow 3 Невмовенко В. вручну зробив 2 копії до 13 frames секції «P1 states»: `P1 / M-01 filled (from Empty)` і `P1 / S-03 ISS-009 new (from Empty)`. Без них Return після створення з порожнього списку вів би на список з 9 рядками замість одного.

## Протокол connections

Trigger — On click для всіх. **PASS** означає, що click-test у Present пройдено і результат відповідає очікуванню. Підтвердження: «Н.» — Невмовенко В. після налаштування; «П.» — Потурайко Н. у Present 12.12.2026.

|P-ID|From → елемент|Action|Destination|Очікування|Status|Хто підтвердив|
|---|---|---|---|---|---|---|
|P-01|S-02-A → Create Issue (C-03)|Open overlay|M-01 (2002:16)|Модальне вікно поверх списку|PASS|Н., П.|
|P-02|M-01 → Cancel|Close overlay|— (S-02-A)|Повернення до списку, issue не створено|PASS (після виправлення DEF-P01)|Н., П.|
|P-03|M-01 → Create|Swap overlay|P1 / M-01 missing-Title (2009:186)|«Title is required»; Description заповнений|PASS|Н., П.|
|P-04|missing-Title → Create|Swap overlay|P1 / M-01 missing-Description (2009:204)|«Description is required»; Title «Report totals mismatch»|PASS|Н., П.|
|P-05|missing-Description → Create|Swap overlay|P1 / M-01 filled (2009:172)|Обидва поля заповнено|PASS|Н., П.|
|P-06|M-01 filled → Create|Navigate to|P1 / S-03 ISS-009 new (2009:222)|ISS-009 Open / Not Set / Unassigned, Author Member A, 12 Dec 2026, 11:05; без comments|PASS|Н., П.|
|P-07|ISS-009 new → Return to Issues List|Navigate to|P1 / S-02-A after-create (2009:276)|9 рядків, ISS-009 Open / Not Set / Unassigned|PASS|Н., П.|
|P-08|S-02-A → Important Issues (C-02)|Navigate to|S-02-B (2002:8)|Лише ISS-001, 002, 003, 007|PASS|Н., П.|
|P-09|S-02-B → All Issues (C-01)|Navigate to|S-02-A|8 рядків|PASS|Н., П.|
|P-10|S-02-A → рядок ISS-003|Navigate to|S-03 (2002:18)|ISS-003, Lead view: Assignee/Priority enabled, Status disabled|PASS — клік по Title (після виправлення DEF-P02)|Н., П.|
|P-11|S-03 → Return to Issues List|Navigate to|S-02-A|Повернення на All (D-07)|PASS|Н., П.|
|P-12|S-02-B → рядок ISS-003|Navigate to|P1 / S-03 ISS-003 from-Important (2009:378)|Те саме ISS-003|PASS — за перевіркою бригади клік по Title (DEF-P02, див. примітку нижче)|Н., П.|
|P-13|from-Important → Return|Navigate to|S-02-B|Повернення на Important (D-07)|PASS|Н., П.|
|P-14|ISS-003 Member A → Apply (Status, обрано Closed)|Navigate to|P1 / S-03 ISS-003 Closed (2009:474)|Status Closed; status-controls disabled|PASS|Н., П.|
|P-15|ISS-003 Closed → Return|Navigate to|P1 / S-02-B after-close (2009:528)|Лише ISS-001, 002, 007|PASS|Н., П.|
|P-16|ISS-003 Member A → Add Comment (порожнє поле)|Navigate to|P1 / S-03 comment-validation (2009:564)|«Enter a comment before adding.»|PASS|Н., П.|
|P-17|comment-validation → Add Comment|Navigate to|P1 / S-03 comment-saved (2009:627)|Saved entry: Member A · 12 Dec 2026, 10:42 + текст|PASS|Н., П.|
|P-18|comment-saved → Add Comment|Navigate to|P1 / S-03 comment-failure (2009:683)|«Couldn't save comment. Try again.»; нового saved entry немає, текст лишився в полі|PASS|Н., П.|
|P-19|S-02-C → Create Issue|Open overlay|P1 / M-01 filled (from Empty)|Заповнена форма|PASS|Н., П.|
|P-19a|M-01 filled (from Empty) → Create|Navigate to|P1 / S-03 ISS-009 new (from Empty)|ISS-009 Open / Not Set / Unassigned|PASS|Н., П.|
|P-19b|ISS-009 new (from Empty) → Return|Navigate to|P1 / S-02-A one-issue (2009:307)|Лише ISS-009|PASS|Н., П.|
|P-20|S-02-A → інші рядки ISS-001…008|—|—|Необов'язково: окремі S-03 є лише для ISS-003|NOT CONFIGURED (свідомо)|—|

Вимкнені controls (Status у Lead-view, Assignee/Priority у Member-view, усі status-controls на Closed і на ISS-009 без assignee) навмисно не мають hotspot: недоступна дія не створює переходу [M §16].

## Знайдені під час проходження проблеми

|ID|Що спостерігалось|Відтворення|Статус|
|---|---|---|---|
|DEF-P01|На S-02-A клік поза кнопками й табами (порожнє місце, Status, підкреслений Title будь-якого рядка) відкриває M-01 через Navigate, як окрему сторінку (URL node 2002-16). З цієї сторінки Cancel не повертає до списку (Close overlay не діє на звичайну сторінку), тобто сценарій заходить у тупик.|Flow 1 → клік по Title «Incorrect date formatting» або по порожньому місцю під таблицею|FIXED (Невмовенко В.); повторно перевірено|
|DEF-P02|Перехід до деталей ISS-003 прив'язано до комірки ID, а в контракті 03 C-04 клікабельний саме Title, і в макеті Title підкреслено як посилання.|Flow 1 → клік по «ISS-003» відкриває S-03, клік по Title — M-01 (через DEF-P01)|FIXED (Невмовенко В.)|

Виправлення (Невмовенко В., Figma → Prototype): з S-02-A видалено зайву interaction «On click → M-01», P-01 лишився тільки на кнопці Create Issue; hotspot P-10 (S-02-A) і P-12 (S-02-B) перенесено з комірки ID на текст Title ISS-003.

Повторна перевірка в Present (Потурайко Н., 12.12.2026):

|Перевірка|Результат|
|---|---|
|S-02-A: клік по порожньому місцю і по Status нічого не відкриває|PASS|
|S-02-A: Create Issue → Cancel повертає на список|PASS|
|S-02-A: Title ISS-003 → S-03 → Return → S-02-A|PASS|
|S-02-B: Title ISS-003 → from-Important → Return → S-02-B|PASS у Present бригади. У перевірці AI за посиланням для перегляду (09, AI-15) після перезавантаження hotspot ще був на комірці ID, тож перехід працював через ID. Це розходження записано як повідомлення студента.|

## Підсумок виконання

|Показник|Значення|
|---|---|
|Заплановано connections (P-01…P-19b)|21|
|Налаштовано|21 (зайву interaction на S-02-A видалено — DEF-P01)|
|PASS у Present|21|
|FAIL запланованих connections|0|
|NOT CONFIGURED|P-20 (необов'язкове)|
|Дефекти прототипу|DEF-P01 (Major), DEF-P02 (Minor) — FIXED; відкритих немає|
|Дата проходження|12.12.2026|

## Ручні тести T-01–T-10: рівні доказів [M §21]

|Тест|Що показано|Доказ|Результат|Що не доведено|
|---|---|---|---|---|
|T-01 Create|Title/Description → Create → ISS-009: Open, Not Set, Unassigned, author, created at; повернення на список з 9 рядками; окремо — зі стану Empty|P-01, P-05…P-07, P-19…P-19b|PASS (prepared prototype)|persistence, генерація ID і часу|
|T-02 Validation|Порожній Title, порожній Description — помилка біля поля, переходу на S-03 немає|P-03, P-04; REF-01 Create Issue states|PASS (prepared prototype)|серверна валідація|
|T-03 Assignment|Member — Assignee disabled; Lead — single-select Member A/Member B/Lead; результат Apply|REF-01 Permission matrix, Dropdown options, Prepared outcomes; P1 Member A view|PASS (статичні state examples; окремого click-flow для Apply немає)|серверна авторизація|
|T-04 Priority|Member — disabled; Lead — лише Low/Normal/High/Critical, Not Set не є option|REF-01 Dropdown options, Prepared outcomes; P1 Member A view|PASS (статичні state examples)|серверна авторизація|
|T-05 Status|4 дозволені переходи; Closed без вихідних; без assignee — ніхто|REF-01 Status transition matrix; P-14, P-15 (Resolved → Closed)|PASS: матриця + симуляція одного переходу|серверна валідація переходів|
|T-06 Lead restriction|Lead non-assignee (ISS-003): Status і Apply disabled, hotspot немає|S-03 (P-10)|PASS|серверна авторизація|
|T-07 Comments|Empty → validation; success → text/author/time; failure → error без saved entry|P-16…P-18|PASS (prepared prototype)|persistence, транзакційність|
|T-08 Important|Лише ISS-001/002/003/007; після закриття ISS-003 — 001/002/007|S-02-B (P-08); P1 after-close (P-15)|PASS|—|
|T-09 Navigation|Return на попередню вкладку (All/Important); Cancel закриває модальне вікно|P-02, P-11, P-13; повторна перевірка після DEF-P01/P02|PASS|—|
|T-10 Scope|Немає Delete, Search, Sort, Attachments, AI, історії змін, bulk controls, page icon|Screenshot A; огляд frames|PASS|—|

## Мінітест з одногрупником [M §21]

**Статус: виконано**, 12.12.2026. Учасник — одногрупник Кравченко Олександр (ПЗПІ-23-8, не член бригади). Проводила бригада. Учасник отримав посилання на прототип (Present) і три завдання без підказок.

|Завдання|Очікуваний маршрут|Факт|Вагання / незрозумілі написи|
|---|---|---|---|
|1. Створити заявку|Flow 1: S-02-A → Create Issue → M-01 → Create → ISS-009 → Return|Виконано|Не зафіксовано|
|2. Знайти важливу Resolved-заявку|Flow 1: S-02-A → Important Issues → ISS-003 або ISS-007 (Resolved)|Виконано|Не зафіксовано|
|3. Пояснити, чому Lead не може змінити status ISS-003|Flow 1: S-02-A → ISS-003 → Status disabled, бо assignee — Member A, а status змінює лише поточний assignee (AC-07.4)|Виконано|Спершу не зрозумів, як перейти до опису (деталей) ISS-003; знайшов перехід сам, без підказки|

**Висновок.** Усі три завдання виконано без підказок. Вагання було одне: не одразу очевидно, що перехід до деталей заявки — це клік по Title у рядку (UX-07 у 08). Це спостереження одного проходження, а не доказ універсальної зручності.

## Чесна симуляція

- Сценарій починається з S-02 для заданого користувача; S-01 не симулює пароль чи SSO (D-02).
- Введення Title/Description замінено підготовленими станами M-01; ISS-009 — prepared state, а не збереження в БД (D-08).
- Права і статуси показано підготовленими frames і REF-01, без conditional logic. Disabled control не доводить серверну авторизацію.
- Comment saved/failure — підготовлені стани; persistence і транзакційність не доведено.
- Стрілки й анотації в REF-01 — це не prototype connections.

## Історія версій

|Версія|Дата|Зміна|Автор / перевірка|
|---|---|---|---|
|v1.1|12.12.2026|Результати мінітесту (Кравченко О.), UX-07|Потурайко Н. / Невмовенко В.|
|v1.0|12.12.2026|Протокол за фактичним налаштуванням і проходженням у Present; DEF-P01, DEF-P02 знайдено, виправлено й повторно перевірено. Замінює чернетку плану (Flow 1–18), виправлену раніше за DEF-08 і DEF-D15|Потурайко Н. / Невмовенко В.|
