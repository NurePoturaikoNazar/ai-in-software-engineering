# 01 Input Pack v1.2 — G1

Проєкт: Mini Issue Tracker. Дата підготовки: 08.11.2026; редакції v1.1 і v1.2: 12.12.2026. Автор: Потурайко Назар. Контроль A: Потурайко Назар (12.12.2026, PASS). Контроль B: Невмовенко Всеволод (див. 04). Статус: v1.2 APPROVED.

> **Звірка з джерелом.** У v1.1 текст звірено з SD_Spec.docx.md (§0–§8): список US/AC, BR, NFR, Open Questions і Release Scope. Це AI-звірка; контроль A виконує людина (див. кінець файла). У разі розбіжності пріоритет має S1.

## Джерела та типи тверджень

Вихідна специфікація S1 (SD_Spec.docx): §1 Open Questions; §3 System Requirements і Business Rules; §5 User Stories та Acceptance Criteria; §8 Release Scope та Updated NFRs. Методичні рекомендації M (Mini_Issue_Tracker_UX_UI_Methodological_Guide_UA.docx): 29 сторінок.

Типи тверджень:
- **SOURCE** — пряма вимога S1.
- **DERIVED** — логічний висновок, обґрунтований джерелами.
- **PROPOSED** — UX-пропозиція навчального варіанта (див. 00_Decision_Log).
- **UNRESOLVED** — конфлікт, прогалина або питання, що потребує рішення людини (див. розділ Q).

## Product purpose — SOURCE

Mini Issue Tracker — внутрішня вебсистема для реєстрації та відстеження проблем невеликої команди розробників. Координує відповідальних, пріоритети, поточні статуси й обговорення заявок. Мета — скоротити час від реєстрації проблеми до її призначення та вирішення. [S1 §1–§2]

## Actors і scope

**Actors (SOURCE):**
- Team Member — рядовий учасник команди; створює, переглядає, коментує; змінює статус тільки тих issue, де він assignee.
- Team Lead — керівник команди; усе, що Member, плюс призначає assignee та встановлює priority.
- Current assignee — відношення конкретного користувача до конкретної заявки, а не окрема роль. Може бути Member або Lead.

У MVP три заздалегідь визначені користувачі: два Team Member і один Team Lead. [S1 §3, BR-01]

**Release MVP (SOURCE):** US-01 … US-08. [S1 §8]
**Deferred:** US-09 Attach files to an issue (включно з AC-09.1–AC-09.6).
**Future:** SR-10 Automatic issue categorization; SR-11 Automatic priority recommendation.
**Out of scope (SOURCE):** Customer support portal; Billing; Source-code hosting; CI/CD; Time tracking; Full project management; Mobile application; інтеграції з GitHub/GitLab/Jira та іншими issue trackers. [S1 §1 KC-05; §2]

> SR-10/SR-11 — системні вимоги зі списку Future, а не User Stories. US-10/US-11 у S1 немає.

## Included user stories — SOURCE

|US|Actor|Назва|Мета|
|---|---|---|---|
|US-01|Team Member / Team Lead|Create Issue|Створити issue з назвою й описом, щоб проблема була зареєстрована.|
|US-02|Team Member / Team Lead|View Issues|Переглянути зареєстровані проблеми та їхні деталі.|
|US-03|Team Lead|Assign Issue to the responsible team member|Призначити заявку члену команди.|
|US-04|Team Lead|Set Issue Priority|Встановити пріоритет заявки.|
|US-05|Team Member / Team Lead|Track Issue Progress|Побачити поточний стан заявки.|
|US-06|Team Member / Team Lead|Add Comment|Додати коментар до заявки.|
|US-07|Current assignee|Update Issue Status|Змінити статус відповідальної заявки.|
|US-08|Team Member / Team Lead|View Important Open Issues|Швидко побачити важливі незакриті заявки.|

## Повний реєстр AC — SOURCE (реконструйовано)

Разом 33 змістові AC. Формулювання подано за змістом (AC-06.x — дослівно, як у S1 англійською); дослівний текст — у S1. US-03 має 4 ненумеровані пункти; на них посилаємося як «US-03, AC, пункт N», без локальних AC-ID.

|№|Source ID / пункт|Зміст|Source|
|---|---|---|---|
|1|AC-01.1|Користувач може ввести Title і Description.|S1 §5 US-01|
|2|AC-01.2|Title є обов'язковим; приклад повідомлення «Title is required» наведено в Gherkin-сценарії US-01 (не є окремим AC).|S1 §5 US-01|
|3|AC-01.3|Description є обов'язковим.|S1 §5 US-01|
|4|AC-01.4|Після створення заявка отримує ID, status=Open, created_at, author.|S1 §5 US-01|
|5|AC-01.5|Після створення issue його priority не встановлено.|S1 §5 US-01|
|6|AC-02.1|Авторизований член команди може переглянути список зареєстрованих issues.|S1 §5 US-02|
|7|AC-02.2|У списку відображаються щонайменше ID, Title, Status, Priority, Assignee (якщо призначений).|S1 §5 US-02|
|8|AC-02.3|Користувач може вибрати issue зі списку та відкрити сторінку деталей.|S1 §5 US-02|
|9|AC-02.4|На сторінці деталей: ID, Title, Description, Status, Priority, Assignee, Author, Created at.|S1 §5 US-02|
|10|AC-02.5|Якщо зареєстрованих issues немає, система відображає порожній список або повідомлення.|S1 §5 US-02|
|11|US-03, п.1|Можна вибрати одного assignee.|S1 §5 US-03|
|12|US-03, п.2|Assignee повинен бути членом команди.|S1 §5 US-03|
|13|US-03, п.3|Призначати заявку може лише Team Lead.|S1 §5 US-03|
|14|US-03, п.4|Поточний assignee відображається у заявці.|S1 §5 US-03|
|15|AC-04.1|Допустимі значення Priority: Low, Normal, High, Critical.|S1 §5 US-04|
|16|AC-04.2|Встановлювати та змінювати priority може лише Team Lead.|S1 §5 US-04|
|17|AC-05.1|Поточний status відображається для кожного issue.|S1 §5 US-05|
|18|AC-05.2|Status відображається на сторінці issue.|S1 §5 US-05|
|19|AC-05.3|Status відображається у списку issues.|S1 §5 US-05|
|20|AC-06.1|Comment text cannot be empty.|S1 §5 US-06|
|21|AC-06.2|Added comment is stored and shown for the issue.|S1 §5 US-06|
|22|AC-06.3|Comment author is stored and displayed.|S1 §5 US-06|
|23|AC-06.4|Creation date/time is stored and displayed.|S1 §5 US-06|
|24|AC-06.5|Failed save does not create a comment and produces an error.|S1 §5 US-06|
|25|AC-07.1|Нова заявка створюється зі статусом Open.|S1 §5 US-07|
|26|AC-07.2|Допустимі статуси: Open, In Progress, Resolved, Closed.|S1 §5 US-07|
|27|AC-07.3|Після зміни статусу система зберігає нове значення та відображає його при наступному перегляді.|S1 §5 US-07|
|28|AC-07.4|Користувач, який не є виконавцем заявки, не може змінити її статус.|S1 §5 US-07|
|29|AC-07.5|Система не дозволяє встановити значення статусу, якого немає у визначеному переліку.|S1 §5 US-07|
|30|AC-08.1|Заявка з priority=High і статусом ≠ Closed відображається у Important Issues.|S1 §5 US-08|
|31|AC-08.2|Заявка з priority=Critical і статусом ≠ Closed відображається у Important Issues.|S1 §5 US-08|
|32|AC-08.3|Заявки з priority=Low або Normal не відображаються в Important Issues.|S1 §5 US-08|
|33|AC-08.4|Заявки зі status=Closed не відображаються в Important незалежно від priority.|S1 §5 US-08|

**Розподіл AC по US:** US-01=5; US-02=5; US-03=4 (ненумеровані); US-04=2; US-05=3; US-06=5; US-07=5; US-08=4. **Разом = 33.** Gherkin-сценарії US-01 і US-09 не рахуються як окремі AC. [Еталонна цифра: M §5 «Контроль A»; Додаток C2]

## UI-релевантні business rules — SOURCE

|ID|Зміст і межі|Source|
|---|---|---|
|BR-01|Користуватися системою можуть лише автентифіковані члени команди. У першій версії — три заздалегідь визначені користувачі: 2 Team Member і 1 Team Lead.|S1 §3|
|BR-02|Будь-який автентифікований член команди може створити issue (Member і Lead).|S1 §1 Open Questions; §3 BR-02; US-01|
|BR-03|Під час створення status = Open автоматично.|S1 §3 BR-03|
|BR-04/05|Нова issue має priority «Not Set» (відсутнє значення). Після встановлення — одне з Low/Normal/High/Critical. Технічне представлення Not Set (null/enum) S1 однозначно не визначає (Q-01).|S1 §3 BR-04/05|
|BR-06|Priority встановлює або змінює лише Team Lead.|S1 §3 BR-06; AC-04.2|
|BR-07|Допустимі статуси: Open, In Progress, Resolved, Closed.|S1 §3 BR-07; AC-07.2|
|BR-08 + AC-07.4|BR-08: відповідальний за issue член команди може змінювати status. AC-07.4: користувач, який не є виконавцем, не може змінити status. Для UI діє обидва джерела разом.|S1 §3 BR-08; §5 AC-07.4|
|BR-08.1|Дозволені переходи (лише 4): Open → In Progress; In Progress → Resolved; Resolved → In Progress; Resolved → Closed. Інші заборонені; Closed не має вихідних переходів.|S1 §3 BR-08.1|
|BR-09.1|Resolved — вирішена, але не закрита заявка; залишається активною й може бути серед Important Issues за priority.|S1 §3 BR-09.1|
|Important (DERIVED)|Important = (priority ∈ {High, Critical}) AND status ≠ Closed. Resolved не виключається; Not Set не відповідає High/Critical. Це сукупний висновок із BR-09, BR-09.1 і AC-08.1–AC-08.4, а не дослівний AC-08.3 (див. Q-03).|S1 §3 BR-09/09.1; §5 AC-08.1–08.4|
|BR-10|Видалення issue заборонене.|S1 §3 BR-10|
|BR-11|Окрема користувацька історія змін у MVP не передбачена.|S1 §3 BR-11|
|BR-12|Стосується майбутніх рекомендацій (SR-10/SR-11). У MVP не породжує UI-контролів.|S1 §3 BR-12|

## Relevant NFR — SOURCE (S1 §6; Updated NFRs §8)

|ID|Зміст|Verifiable in design?|
|---|---|---|
|NFR-01|Response time < 1 s.|Ні — не доводиться статичним макетом.|
|NFR-02|Authentication required.|Частково — у макеті лише межа S-01 (D-02); механізм автентифікації не проєктується.|
|NFR-03|HTTPS only.|Ні — технічна вимога, не продуктовий екран.|
|NFR-04|Backup of all data (Updated NFR, §8; без attachments, див. Q-04).|Ні — поза UI.|

> Web application і desktop-first випливають із KC-03 та D-01, а не з NFR. HTTPS і backup **не породжують окремих екранів** і не можуть бути PASS за картинкою. Інших NFR, ніж NFR-01…NFR-04, у S1 немає.

## APPROVED design decisions (окремо від SOURCE)

Це не вимоги S1, а погоджені UX-рішення навчального варіанта [M §6; `00_Decision_Log_v1.0.md`]. Погодив: Невмовенко Всеволод, 08.11.2026; D-04 окремо підтверджено 12.12.2026.

|D-ID|Рішення|Де застосовано|
|---|---|---|
|D-01|Desktop, grayscale, low-fidelity; один список з All / Important tabs; Create — modal.|02, 03, 05|
|D-02|S-01 — лише межа authentication; демо стартує з автентифікованого S-02.|02, 03, 05|
|D-03|Відсутній priority показується як «Not Set»; вибір лише Low/Normal/High/Critical; reset немає.|03, 05|
|D-04|Нова issue без assignee; Team Lead призначає/перепризначає одного члена команди.|02, 03, 05|
|D-05|Заборонені role-dependent controls — disabled, не приховані.|03, 05|
|D-06|Assignee/priority/status: вибір → Apply поруч із control; результат лишається на S-03.|02, 03, 05|
|D-07|Return з S-03 повертає на попередню вкладку списку.|02, 03, 05|
|D-08|Фіктивні дані; прототип показує наперед підготовлені результати, без login/БД.|05, 06, 07|

## Q — питання, конфлікти та припущення

|Q-ID|Питання|Тип|Блокує макет?|Хто вирішує|
|---|---|---|---|---|
|Q-01|Технічне представлення «Not Set» для priority (null / окремий enum / відсутнє поле). S1 BR-04/05 однозначно не визначає.|UNRESOLVED|Ні — стосується API/БД, не UI|Розробник|
|Q-02|Чи можна редагувати Title/Description після створення. У S1 немає відповідного AC. Припущення для MVP: не можна; контролів редагування в макеті немає.|UNRESOLVED (припущення)|Ні|Викладач|
|Q-03|Конфлікт у S1: §1 Open Questions визначає «важливі» лише як priority = High або Critical, а AC-08.1, AC-08.4 і BR-09.1 додають умову status ≠ Closed. Прийнято: діють AC-08 + BR-09.1.|DERIVED|Ні|Підтверджує людина|
|Q-04|Конфлікт у S1: Candidate MVP (§4) містить US-09, а NFR-04 у §6 згадує attachments; Release MVP (§8) = US-01…US-08, Updated NFR-04 — без attachments. Прийнято: діє §8.|DERIVED|Ні|Підтверджує людина|

**Закрито джерелом (не є відкритими питаннями):**
- Хто створює issue — будь-який автентифікований член команди [S1 §1 Open Questions; BR-02; US-01].
- Хто призначає assignee — лише Team Lead [S1 §1 Open Questions; US-03].
- Assignee відсутній після створення, Lead перепризначає — D-04 (APPROVED).
- Повернення з деталей на попередню вкладку списку — D-07 (APPROVED).

Блокувальних питань для генерації Figma немає.

## Source Check — контроль A

### Included US → AC → місце у Pack

|US|AC (кількість)|Місце у Pack (№ у реєстрі AC)|Пов'язані BR|
|---|---|---|---|
|US-01 Create Issue|AC-01.1–AC-01.5 (5)|№1–5|BR-02, BR-03, BR-04/05|
|US-02 View Issues|AC-02.1–AC-02.5 (5)|№6–10|BR-01|
|US-03 Assign Issue|US-03, AC, пункти 1–4 (4, ненумеровані)|№11–14|§1 Open Questions; D-04|
|US-04 Set Issue Priority|AC-04.1–AC-04.2 (2)|№15–16|BR-05, BR-06|
|US-05 Track Issue Progress|AC-05.1–AC-05.3 (3)|№17–19|BR-07|
|US-06 Add Comment|AC-06.1–AC-06.5 (5)|№20–24|—|
|US-07 Update Issue Status|AC-07.1–AC-07.5 (5)|№25–29|BR-07, BR-08, BR-08.1|
|US-08 View Important Open Issues|AC-08.1–AC-08.4 (4)|№30–33|BR-09, BR-09.1|
|**Разом**|**33**|№1–33||

### Excluded вимоги з причиною

|Вимога|Причина виключення|Source|
|---|---|---|
|US-09 Attach files (AC-09.1–AC-09.6)|Deferred: перенесено за межі першого релізу через складність (storage, ліміти, антивірус, backup).|S1 §7 Recommended scope adjustment; §8|
|SR-10 Automatic issue categorization|Future; Won't for now.|S1 §4; §8|
|SR-11 Automatic priority recommendation|Future; Won't for now. BR-12 діятиме лише після реалізації.|S1 §4; §8; BR-12|
|Customer portal, Billing, CI/CD, Time tracking, Mobile app тощо|Out of scope продукту.|S1 §2|
|Інтеграції з GitHub/GitLab/Jira|Не в першій версії.|S1 KC-05|
|Історія змін issue|Не передбачено в MVP.|S1 BR-11|
|Видалення issue|Заборонено.|S1 BR-10|

### Unresolved

Q-01…Q-04 (див. розділ Q вище); жодне не блокує G2.

### Чекліст контролю A

- [x] Усі 8 US присутні (US-01…US-08).
- [x] Усі 33 змістові AC перенесено без втрат.
- [x] US-03 має 4 ненумеровані пункти, посилання «US-03, AC, пункт N» збережено, локальних AC-ID не вигадано.
- [x] Negative conditions збережено: обмеження прав (US-03 п.3, AC-04.2, AC-07.4), недопустимі transitions (AC-07.5, BR-08.1), comment save failure (AC-06.5), виключення з Important (AC-08.3, AC-08.4).
- [x] «Not Set» розрізняється від «встановлений Low/Normal/High/Critical» (AC-01.5, BR-04/05).
- [x] Resolved ≠ Closed (BR-09.1).
- [x] Deferred (US-09) та Future (SR-10, SR-11) явно позначено.
- [x] Out of scope позиції перераховано.
- [x] Не додано вигаданих US-10/US-11, нових полів, нових ролей.
- [x] Для кожного твердження є Source.

**Як перевірено:** звірка 01 з S1 §1, §3, §5, §8 по кожному AC (номер, зміст, кількість по US). Перевірку підготовлено з AI-асистентом (див. `09_AI_Interaction_Log.md`, G1), результат переглянув автор вручну за відкритою S1.

**Результат контролю A:** PASS — 8 US, 33 AC (5+5+4+2+3+5+5+4), втрат немає. Підписав: Потурайко Назар. Дата: 12.12.2026.

## Історія версій

|Версія|Дата|Зміни|
|---|---|---|
|v1.0|08.11.2026|Початкова редакція.|
|v1.1|12.12.2026|NFR узгоджено з S1 §6/§8 (вилучено вигаданий NFR-05); закрито хибне питання «хто створює issue» (див. 04 DEF-01, DEF-02).|
|v1.2|12.12.2026|Додано секцію APPROVED design decisions окремо від SOURCE (M §6); Source Check доповнено таблицею US → AC → місце у Pack і переліком excluded з причиною (M §5); заповнено контроль A. Див. 04 DEF-12, DEF-13.|
