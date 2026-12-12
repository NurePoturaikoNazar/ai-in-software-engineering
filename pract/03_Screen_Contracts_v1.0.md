# 03 Screen Contracts v1.2 — G3

Проєкт: Mini Issue Tracker. Дата: 08.11.2026; редакції v1.1 і v1.2: 12.12.2026. Автор: Потурайко Назар. Рецензент (контроль B): Невмовенко Всеволод. Статус: APPROVED у складі плану (див. 04). Переходи — TR-xx (див. 02), тести — TC-xx.

Developer-Verifiable Screen Contracts. Нові UX-рішення — PROPOSED D-ID, не SOURCE.

## Рівні верифікації

- **UI** — видимі поля, тексти, options, disabled controls у макеті.
- **SIM** — ручне проходження підготовлених prototype connections; без реального обчислення умов і збереження.
- **IMPL** — authentication, серверні права, валідація запитів, persistence, час відгуку, HTTPS, backup. Не доводяться wireframe чи прототипом.

Coverage у traceability означає наявність контракту, а не PASS. Фактичні результати тестів фіксуються в 06/07.

## Permission Matrix

|Дія|Member non-assignee|Member assignee|Lead non-assignee|Lead assignee|Source|
|---|---|---|---|---|---|
|View issue (list & details)|✓|✓|✓|✓|AC-02.1..AC-02.4|
|Create issue|✓|✓|✓|✓|US-01; BR-02|
|Add comment|✓|✓|✓|✓|US-06|
|Assign / reassign|✗|✗|✓|✓|S1 §1 Open Questions; US-03, AC, пункт 3; D-04 (reassign)|
|Change priority|✗|✗|✓|✓|AC-04.2; BR-06|
|Change status|✗|✓ (за BR-08.1)|✗|✓ (за BR-08.1)|AC-07.4; BR-08; BR-08.1|

> **Критичний випадок:** Lead non-assignee **НЕ** може змінити статус. AC-07.4 вище за будь-які «керівні» припущення.
>
> **Примітка до джерел.** BR-06 стосується лише priority. Право призначення assignee підтверджують S1 §1 Open Questions («Хто може призначати виконавця — Team Lead») і US-03, AC, пункт 3; не BR-06 [M §4].

## Status Transition Matrix

|З \ До|Open|In Progress|Resolved|Closed|
|---|---|---|---|---|
|Open|поточний|✓|✗|✗|
|In Progress|✗|поточний|✓|✗|
|Resolved|✗|✓|поточний|✓|
|Closed|✗|✗|✗|поточний (немає вихідних переходів)|

**4 дозволених переходи (BR-08.1):**
1. Open → In Progress
2. In Progress → Resolved
3. Resolved → In Progress
4. Resolved → Closed

> Перехід виконує лише `current user = current assignee`. Якщо `assignee = null`, **ніхто** не може змінити status до призначення.

## Important predicate

```
Important(issue) = (issue.priority ∈ {High, Critical}) AND (issue.status ≠ Closed)
```

Приклади:
- High + Resolved → **Important** (ISS-003)
- Critical + Closed → **НЕ** Important (ISS-004)
- Not Set + Open → **НЕ** Important (ISS-006). Відсутність priority ≠ High/Critical.
- Normal + Open → **НЕ** Important.

## Screen Contract: S-01 — Authentication boundary

|Поле|Значення|
|---|---|
|ID|S-01|
|Purpose|Нейтральна межа входу. Без реальної авторизації.|
|Actors|будь-який користувач|
|Entry|перший візит|
|Visible data|назва застосунку, рядок «Authentication entry — mechanism TBD»|
|Controls|немає (S-01 без контролів; демо стартує зі S-02-A) [D-02]|
|States|default|
|Errors|—|
|Outgoing|немає|
|Source|BR-01; D-02|
|Що перевіряється|UI: наявність межі без контролів. IMPL: сама автентифікація (NFR-02).|

## Screen Contract: S-02 — Issues List

|Поле|Значення|
|---|---|
|ID / States|S-02-A (All), S-02-B (Important), S-02-C (Empty All)|
|Purpose|Перегляд issues і навігація до деталей / створення нової.|
|Actors|Member, Lead|
|Entry|TR-05, TR-19; старт демо зі S-02-A|
|Visible data (рядок)|ID, Title, Status, Priority (або «Not Set»), Assignee (або «Unassigned»)|
|Visible data (header)|назва «Issues List», tabs, Create Issue|
|Controls|C-01 Tab All; C-02 Tab Important; C-03 Create Issue (button); C-04 Row (клікабельний Title)|
|Required|немає user input'ів|
|Role conditions|C-01…C-04 — усі ролі (C-03 за BR-02)|
|Default (A)|усі issues|
|Default (B)|фільтр Important predicate|
|Empty (C)|«No issues yet», tabs і Create Issue залишаються видимими|
|Validation|—|
|Errors|—|
|Outgoing|TR-02, TR-03 (між станами), TR-04 (Create), TR-09 (деталі)|
|Source|AC-02.1..AC-02.5; AC-05.3; AC-08.1..AC-08.4; D-01, D-07|
|Що перевіряється|UI: рядки, tabs, склад Important, empty. SIM: TR-02/03/04/09. IMPL: реальна вибірка з БД.|

**Visible data (рядок списку):**

|Поле|Обов'язкове|Вигляд відсутнього значення|Source|
|---|---|---|---|
|ID|так|—|AC-02.2|
|Title|так|— (довгий Title скорочується, повний текст — у S-03 [M §8])|AC-02.2|
|Status|так|— (завжди є, початково Open)|AC-02.2; AC-05.3|
|Priority|так (поле)|«Not Set»|AC-02.2; BR-04/05; D-03|
|Assignee|якщо призначений|«Unassigned»|AC-02.2; D-04|

**Controls:**

|C-ID|Label|Type|Visible / enabled|Trigger|Результат|Source / D-ID|
|---|---|---|---|---|---|---|
|C-01|All Issues|tab|завжди; активна в S-02-A, S-02-C|On click|S-02-A (TR-03)|AC-02.1; D-01|
|C-02|Important Issues|tab|завжди; активна в S-02-B|On click|S-02-B (TR-02)|AC-08.1–08.4; D-01|
|C-03|Create Issue|button (primary)|завжди, обидві ролі|On click|M-01 overlay (TR-04)|US-01; BR-02; D-01|
|C-04|Title рядка|link у row|для кожного рядка|On click|S-03 цієї issue (TR-09)|AC-02.3|

## Screen Contract: M-01 — Create Issue overlay

|Поле|Значення|
|---|---|
|ID|M-01|
|Purpose|Створити нову issue.|
|Actors|Member, Lead [BR-02; US-01]|
|Entry|TR-04|
|Visible data|labels «Title», «Description»|
|Controls|C-05 Title (text input, required); C-06 Description (textarea, required); C-07 Create (primary); C-08 Cancel (secondary)|
|Default|порожні поля|
|Validation|Title ≠ ∅; Description ≠ ∅|
|Errors|«Title is required» під C-05; «Description is required» під C-06|
|Success|нова issue: ID (generated), status = Open, priority = Not Set, assignee = Unassigned, author = current user, created_at = now|
|Outgoing|TR-05 (Cancel), TR-06 (valid), TR-07/TR-08 (validation)|
|Source|AC-01.1..AC-01.5; D-01, D-04|
|Що перевіряється|UI: два поля, validation-приклади. SIM: підготовлений результат Create. IMPL: генерація ID/created_at, збереження.|

**Користувацькі поля vs автоматично задані:**

|Поле|Хто задає|Значення після Create|Source|
|---|---|---|---|
|Title|користувач (required)|введений текст|AC-01.1, AC-01.2|
|Description|користувач (required)|введений текст|AC-01.1, AC-01.3|
|ID|система|згенерований (у прототипі — prepared ISS-009)|AC-01.4|
|Status|система|Open|AC-01.4; AC-07.1; BR-03|
|Priority|система|відсутній → «Not Set»|AC-01.5; BR-04|
|Assignee|система|відсутній → «Unassigned»|D-04|
|Author|система|поточний користувач|AC-01.4|
|Created at|система|поточний час|AC-01.4|

**Controls:**

|C-ID|Label|Type|Visible / enabled|Trigger|Результат|Source / D-ID|
|---|---|---|---|---|---|---|
|C-05|Title|text input, required|завжди enabled|введення|значення поля; порожнє → «Title is required»|AC-01.1, AC-01.2|
|C-06|Description|textarea, required|завжди enabled|введення|значення поля; порожнє → «Description is required»|AC-01.1, AC-01.3|
|C-07|Create|button (primary)|завжди enabled|On click|валідно → S-03 нової issue (TR-06); невалідно → M-01 з помилкою (TR-07/08)|AC-01.1–01.5|
|C-08|Cancel|button (secondary)|завжди enabled|On click|закрити overlay, issue не створено (TR-05)|D-01; D-07|

> **Не додавати** в M-01: priority, status, assignee, author, ID, attachments як input'и. Priority/Assignee встановлюються лише з S-03.

## Screen Contract: S-03 — Issue Details

|Поле|Значення|
|---|---|
|ID|S-03|
|Purpose|Повна інформація, керування assignee/priority/status, коментарі.|
|Actors|Member, Lead|
|Entry|TR-06 (нова), TR-09 (з рядка списку)|
|Visible data|ID, Title, Description, Status, Priority (або «Not Set»), Assignee (або «Unassigned»), Author, Created at|
|Controls|C-09 Assignee dropdown + C-10 Apply Assignee; C-11 Priority dropdown + C-12 Apply Priority; C-13 Status dropdown + C-14 Apply Status; C-15 Comment textarea + C-16 Add Comment; C-17 Return to Issues List|
|Visibility (C-09, C-10)|enabled лише для Lead; disabled для Member|
|Visibility (C-11, C-12)|enabled лише для Lead; disabled для Member|
|Visibility (C-13, C-14)|enabled лише коли `current user = current assignee` AND існує ≥1 дозволений перехід; disabled для non-assignee; disabled для Closed (немає вихідних переходів); disabled для будь-кого якщо assignee = null|
|C-13 options|лише дозволені наступні status для поточного (див. Transition Matrix)|
|C-11 options|Low, Normal, High, Critical. «Not Set» — не selectable option, лише індикація|
|Validation (comment)|text ≠ ∅|
|States (comments)|empty (initial), validation-error, saved-success, save-failure|
|Errors|«Enter a comment before adding.» (empty); «Couldn't save comment. Try again.» (save failure)|
|Saved comment entry|text, author, timestamp|
|Outgoing|TR-10..TR-18, TR-19|
|Source|AC-02.4; AC-04.1, AC-04.2; AC-05.1, AC-05.2; AC-06.1..AC-06.5; AC-07.1..AC-07.5; BR-04/05/06/08/08.1/09.1; D-03..D-06|
|Що перевіряється|UI: disabled/enabled, options, поля, comment-стани. SIM: Apply-переходи. IMPL: серверна авторизація, persistence, transactional save.|

**Visible data (S-03):**

|Поле|Обов'язкове|Вигляд відсутнього значення|Source|
|---|---|---|---|
|ID, Title, Description|так|—|AC-02.4|
|Status|так|— (завжди одне з 4)|AC-02.4; AC-05.2|
|Priority|так (поле)|«Not Set»|AC-02.4; BR-04/05; D-03|
|Assignee|якщо призначений|«Unassigned»|AC-02.4; US-03, AC, пункт 4|
|Author, Created at|так|—|AC-02.4|
|Saved comment: text, author, date/time|так для кожного entry|список порожній, якщо коментарів немає|AC-06.2–06.4|

**Controls:**

|C-ID|Label|Type|Visible / enabled|Trigger|Результат|Source / D-ID|
|---|---|---|---|---|---|---|
|C-09|Assignee|dropdown, single-select; options = Member A, Member B, Lead|видимий завжди; enabled лише для Lead, disabled для Member|вибір|обране значення (ще не застосоване)|US-03, AC, пункти 1–3; D-04; D-05|
|C-10|Apply (assignee)|button|як C-09|On click|Assignee оновлено, залишаємось на S-03 (TR-10)|US-03, AC, пункт 4; D-06|
|C-11|Priority|dropdown; options = Low, Normal, High, Critical|видимий завжди; enabled лише для Lead|вибір|обране значення; «Not Set» не є option|AC-04.1; AC-04.2; D-03; D-05|
|C-12|Apply (priority)|button|як C-11|On click|Priority оновлено (TR-11)|AC-04.2; BR-06; D-06|
|C-13|Status|dropdown; options = лише дозволені наступні status|enabled лише якщо current user = assignee і є ≥1 дозволений перехід|вибір|обране значення|AC-07.2; AC-07.4; AC-07.5; BR-08.1; D-05|
|C-14|Apply (status)|button|як C-13|On click|Status оновлено (TR-12…TR-15)|AC-07.3; D-06|
|C-15|Comment|textarea|завжди enabled для всіх ролей і статусів|введення|текст коментаря|US-06; AC-06.1|
|C-16|Add Comment|button|завжди enabled|On click|непорожній → saved entry (TR-16); порожній → «Enter a comment before adding.» (TR-17); помилка → «Couldn't save comment. Try again.», entry не створено (TR-18)|AC-06.1–06.5|
|C-17|Return to Issues List|link / button|завжди|On click|попередній стан S-02-A або S-02-B (TR-19)|D-07|

> Closed блокує лише зміну status (немає вихідних переходів). Comments і priority для Closed не блокуються — у S1 такого правила немає [M §10].

## UX copy

|Текст|Тип|Де|
|---|---|---|
|«Title is required»|SOURCE (Gherkin US-01)|M-01|
|«Description is required»|PROPOSED UX copy, не SOURCE|M-01|
|«Enter a comment before adding.»|PROPOSED UX copy, не SOURCE (08 UX-04)|S-03|
|«Couldn't save comment. Try again.»|PROPOSED UX copy, не SOURCE (08 UX-04)|S-03|
|«No issues yet»|PROPOSED UX copy (AC-02.5 допускає порожній список або повідомлення)|S-02-C|
|«Unassigned», «Not Set»|UX-подання відсутнього значення [D-03; AC-02.2]|S-02, S-03|

## REF-01 — State reference (поза продуктовими frames)

Містить компактні приклади для розробника/рецензента:
- Повна Permission Matrix (вище).
- Повна Status Transition Matrix (вище).
- Приклади для 4 статусів у різних ролях (Member/Lead × assignee/non-assignee).
- Comment states (ready, validation, saved, failure).
- Priority display states (Not Set, Low, Normal, High, Critical).

**Не є частиною продуктового UI** — окремий frame REF-01 поза продуктовими frames. Додатково містить приклади Create Issue states, Prepared outcomes і Dropdown options (08, DEF-F01).

## Traceability Matrix

|Source ID / пункт|UIR-ID|Screen/State|Control / annotation|Test ID|Verification level|
|---|---|---|---|---|---|
|AC-01.1|UIR-001|M-01|C-05, C-06|TC-01|UI|
|AC-01.2|UIR-002|M-01 / missing-title|C-05 + error|TC-02|UI (серверна валідація — IMPL)|
|AC-01.3|UIR-003|M-01 / missing-description|C-06 + error|TC-02|UI (серверна валідація — IMPL)|
|AC-01.4|UIR-004|S-03 / new issue|header + метадані|TC-01|SIM (генерація ID/created_at — IMPL)|
|AC-01.5|UIR-005|S-03 / new issue|Priority = Not Set|TC-01|UI|
|AC-02.1|UIR-006|S-02-A|C-04 rows|TC-11|UI|
|AC-02.2|UIR-007|S-02-A, S-02-B|C-04 поля рядка|TC-11|UI|
|AC-02.3|UIR-008|S-02 → S-03 (TR-09)|C-04 Title|TC-09|SIM|
|AC-02.4|UIR-009|S-03|усі поля деталей|TC-11|UI|
|AC-02.5|UIR-010|S-02-C|empty-state текст|TC-11|UI|
|US-03, AC, пункт 1|UIR-011|S-03|C-09 single-select|TC-03|UI|
|US-03, AC, пункт 2|UIR-012|S-03|C-09 options = члени команди|TC-03|UI|
|US-03, AC, пункт 3|UIR-013|S-03|C-09/C-10 enabled лише Lead|TC-03|UI (серверна авторизація — IMPL)|
|US-03, AC, пункт 4|UIR-014|S-03|Assignee display|TC-03|UI|
|AC-04.1|UIR-015|S-03|C-11 options Low/Normal/High/Critical|TC-04|UI|
|AC-04.2|UIR-016|S-03|C-11/C-12 enabled лише Lead|TC-04|UI (серверна авторизація — IMPL)|
|AC-05.1|UIR-017|S-02, S-03|Status у рядку й у деталях|TC-11|UI|
|AC-05.2|UIR-018|S-03|Status display|TC-11|UI|
|AC-05.3|UIR-019|S-02|Status у рядку|TC-11|UI|
|AC-06.1|UIR-020|S-03 / comment validation|C-15, C-16 + error|TC-07|UI|
|AC-06.2|UIR-021|S-03 / comment saved|список saved entries|TC-07|SIM (persistence — IMPL)|
|AC-06.3|UIR-022|S-03 / comment saved|author у saved entry|TC-07|UI|
|AC-06.4|UIR-023|S-03 / comment saved|час у saved entry|TC-07|UI|
|AC-06.5|UIR-024|S-03 / comment failure|error-banner, entry не додано|TC-07|UI (transactional save — IMPL)|
|AC-07.1|UIR-025|S-03 / new issue|Status = Open|TC-01|UI|
|AC-07.2|UIR-026|S-03; REF-01|C-13 options; перелік 4 статусів|TC-05|UI|
|AC-07.3|UIR-027|S-03 після Apply|C-14; оновлений Status|TC-05|SIM (persistence — IMPL)|
|AC-07.4|UIR-028|S-03; REF-01|C-13/C-14 disabled для non-assignee (Member і Lead)|TC-05, TC-06|UI (серверна авторизація — IMPL)|
|AC-07.5|UIR-029|S-03|C-13 options лише дозволені переходи|TC-05|UI (серверна валідація — IMPL)|
|AC-08.1|UIR-030|S-02-B|ISS-001, ISS-002, ISS-003, ISS-007 видимі|TC-08|UI|
|AC-08.2|UIR-031|S-02-B|Critical (ISS-001, ISS-007) включено|TC-08|UI|
|AC-08.3|UIR-032|S-02-B|Low/Normal (ISS-005, ISS-008) виключено|TC-08|UI|
|AC-08.4|UIR-033|S-02-B|Closed (ISS-004) виключено|TC-08|UI|
|BR-02|UIR-034|M-01; S-02 C-03|Create доступний Member і Lead|TC-01|UI|
|BR-08.1|UIR-035|REF-01 transition matrix|4 дозволені переходи; Closed без вихідних|TC-05|UI|
|BR-09.1|UIR-036|S-02-B|ISS-003 High+Resolved присутня|TC-08|UI|
|BR-01|UIR-037|S-01|межа автентифікації без механізму|—|NOT VERIFIABLE (IMPL)|
|NFR-01…NFR-04 (§6/§8)|UIR-038|—|немає продуктового екрана|—|NOT VERIFIABLE (IMPL/deployment)|

UIR-ID — локальні ідентифікатори цього документа; вихідні ID (AC-xx.x, «US-03, AC, пункт N») не змінюються.

## Tests (анкета для розробника)

|Test ID|Actor / Context|Precondition|Action|Expected visible result|Що НЕ доводиться|
|---|---|---|---|---|---|
|TC-01 Create|Member/Lead; S-02|—|Create Issue → M-01 → ввести Title+Description → Create|S-03 нової issue: Open, Not Set, Unassigned, author=current, time=now|persistence у БД|
|TC-02 Validation|Member/Lead; M-01|—|Create з порожнім Title / Description|error «… is required»; issue не створено|серверна валідація|
|TC-03 Assignment|Member, Lead; S-03|issue існує|Member: C-09 disabled. Lead: обрати member → Apply|Member: нічого. Lead: Assignee оновлено|авторизація на сервері|
|TC-04 Priority|Member, Lead; S-03|issue існує|Member: C-11 disabled. Lead: обрати level → Apply|Member: нічого. Lead: Priority оновлено|серверна валідація|
|TC-05 Status (allowed)|current assignee; S-03|current status має дозволений перехід|обрати valid next → Apply|Status оновлено; у S-02 оновлено|persistence|
|TC-06 Lead restriction|Lead non-assignee; S-03|issue з assignee ≠ Lead|перевірити C-13|C-13 disabled|авторизація|
|TC-07 Comments|Member/Lead; S-03|—|empty → Add → validation. valid → Add → saved. simulated failure → Add → error|три окремі стани|transactional save|
|TC-08 Important|Member/Lead; S-02|baseline data|відкрити Important tab|у списку ISS-001, 002, 003, 007|реальний запит до БД|
|TC-09 Navigation|Member/Lead; S-03|увійшли з Important|Return|повернутись на Important (D-07)|—|
|TC-10 Scope|Member/Lead|—|оглянути макет цілком|немає Delete, Attachments, AI, Search, Sort, History, bulk, page icon placeholder|—|
|TC-11 View|Member/Lead; S-02, S-03|baseline data|відкрити All, відкрити issue зі списку|у списку: ID, Title, Status, Priority, Assignee; у деталях: усі поля AC-02.4; empty-стан S-02-C|реальне завантаження даних|
|TC-12 No assignee|Member/Lead; S-03|ISS-006 (Open, Unassigned)|відкрити ISS-006, перевірити C-13/C-14|C-13/C-14 disabled для всіх; Lead бачить enabled C-09 і C-11|серверна авторизація|

## Business decisions required

Блокувальних питань немає. Відкриті питання Q-01…Q-04 — див. 00 і 01; жодне з них не блокує генерацію макета.

## Історія версій

|Версія|Дата|Зміни|
|---|---|---|
|v1.0|08.11.2026|Початкова редакція.|
|v1.1|12.12.2026|UIR-001…UIR-038, TC-11, TR/TC розділено, NFR узгоджено зі S1 (див. 04 DEF-01, DEF-04, DEF-05).|
|v1.2|12.12.2026|Виправлено джерело Assign у Permission Matrix (BR-06 → §1 Open Questions + US-03 п.3); додано таблиці Visible data і Controls (C-ID, label, type, enabled, trigger, результат, source) для S-02, M-01, S-03 (M §9); відокремлено користувацькі й автоматичні поля Create; колонки Traceability впорядковано за M §9; додано TC-12; тексти помилок коментарів узгоджено з макетом (08 UX-04). Див. 04 DEF-07, DEF-11.|
