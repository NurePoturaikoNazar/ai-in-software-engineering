# 06 Review Report — G6 v1.0

Проєкт: Mini Issue Tracker. Бригада ПЗПІ-23-8: Потурайко Назар, Невмовенко Всеволод.

|Поле|Значення|
|---|---|
|Оператор G6 (перевірка макета)|Потурайко Назар|
|Автор макета, що виконує правки|Невмовенко Всеволод|
|Дата перевірки|12.12.2026|
|AI-інструмент|Claude Code, Claude Opus 5.5, effort medium, аналіз зображень і тексту. Запит — промпт G6 з M §19 (09, AI-11). M §19 називає ChatGPT; бригада використала інший інструмент з тим самим запитом.|
|Перевірена версія|Wireframes_v2 (після F2) + секція «P1 states»; прототип Flow 1–3|
|Figma file|https://www.figma.com/design/SleuYFDJYmePCCur8SAl2H/Mini-Issue-Tracker-%E2%80%94-UX-UI--Copy-?node-id=0-1|
|Контракт|`03_Screen_Contracts_v1.0.md` (v1.2), `05_Figma_Brief_v1.0.md` (revision 1.2)|

## 0 — Докази та їхня читабельність

|Доказ|Що показано|Читабельність|
|---|---|---|
|Screenshot A — `evidence/F1_v1_screens_A.png`|S-01, S-02-A, S-02-B, S-02-C, M-01, S-03 (Lead + ISS-003); назви frames видно|Текст читається; дрібний шрифт таблиць читається при 100 %|
|Screenshot B — `evidence/F2_v2_REF-01_full.webp`|REF-01 повністю: Navigation intent, Important Issues, Permission matrix, Status transition matrix, Create Issue states, Comment states, Prepared outcomes, Dropdown options|Читається|
|`evidence/F2_v2_overview.png`|Загальний вигляд після F2, Local components (Dropdown Open variant)|Огляд; деталі — у Screenshot B|
|Figma file (перегляд за посиланням)|Секція «P1 states», 13 frames (node 2009:171…2009:683)|Відкрито у браузері; 9 frames перевірено окремо, решту — у Present|
|Prototype, Present|Flow 1–3, P-01…P-19b (07)|Пройдено оператором G6 особисто|

Нечіткі або відсутні докази: немає. Не показано як окремі frames 16 комбінацій «роль × статус». Це навмисно: їх замінює REF-01 (brief, D-05).

## Частина A — Вимоги

PASS — очікуваний UI-доказ видно; PARTIAL — видно лише частину; FAIL — видно суперечність; NOT VERIFIABLE — даних недостатньо або потрібна реалізація.

|Source|Expected|Screen/State|Observed evidence|Result|Remaining test|
|---|---|---|---|---|---|
|AC-01.1|У Create лише Title і Description|M-01 (A); REF-01 Create Issue states (B)|Поля «Title *» і «Description *», кнопки Cancel / Create; інших полів немає|PASS|—|
|AC-01.2|Порожній Title → «Title is required», issue не створено|REF-01 Missing Title; P1 / M-01 missing-Title|Помилка під полем Title; у прототипі перехід на S-03 не відбувається (P-03)|PASS|серверна валідація — IMPL|
|AC-01.3|Порожній Description → помилка|REF-01 Missing Description; P1 / M-01 missing-Description|«Description is required» під полем|PASS|серверна валідація — IMPL|
|AC-01.4|Нова issue: ID, Open, author, created_at|REF-01 Prepared outcomes; P1 / S-03 ISS-009 new|ISS-009 (generated), Open, Author Member A (current user), Created at 12 Dec 2026, 11:05 (generated)|PASS (UI); генерація — SIM|persistence, генерація ID — IMPL|
|AC-01.5|Priority після створення не встановлено|ISS-009 new|Priority «Not Set»|PASS|—|
|AC-02.1|Список усіх issues|S-02-A (A)|Таблиця ISS-001…ISS-008|PASS|—|
|AC-02.2|У рядку ID, Title, Status, Priority, Assignee|S-02-A|Колонки ID / Title / Status / Priority / Assignee; «Not Set», «Unassigned» показано текстом|PASS|—|
|AC-02.3|Вибір issue відкриває деталі|Prototype P-10, P-12|Під час аудиту: перехід працював з комірки ID, клік по Title відкривав M-01 (DEF-P01, DEF-P02). Після виправлення Title ISS-003 відкриває S-03 на All (перевірено); на Important — за повідомленням бригади|PASS (після виправлення)|—|
|AC-02.4|Деталі: ID, Title, Description, Status, Priority, Assignee, Author, Created at|S-03 (A)|Усі 8 полів видно; додатково блок Comments|PASS|—|
|AC-02.5|Порожній список → «No issues yet»|S-02-C (A)|«No issues yet», таби і Create Issue доступні|PASS|—|
|US-03, AC, пункт 1|Один assignee (single-select)|S-03 C-09; REF-01 Dropdown options|«Single select.»; один вибір Member A|PASS|—|
|US-03, AC, пункт 2|Options — члени команди|REF-01 Dropdown options|Member A, Member B, Lead|PASS|—|
|US-03, AC, пункт 3|Призначає лише Lead|REF-01 Permission matrix; S-03; P1 Member A view|Lead — Assignee Enabled; Member — Disabled (видно сірим у Member A view)|PASS (UI)|серверна авторизація — IMPL|
|US-03, AC, пункт 4|Assignee видно в деталях і списку|S-02-A, S-03|Колонка Assignee; поле Assignee на S-03|PASS|—|
|AC-04.1|Options priority: Low, Normal, High, Critical|REF-01 Dropdown options|Low/Normal/High/Critical; «Not Set = absence of priority, display only»|PASS|—|
|AC-04.2|Priority змінює лише Lead|REF-01 Permission matrix; P1 Member A view|Lead Enabled, Member Disabled|PASS (UI)|серверна авторизація — IMPL|
|AC-05.1|Status видно|S-02, S-03|Колонка Status; поле Status|PASS|—|
|AC-05.2|Status на S-03|S-03|«Resolved» (ISS-003)|PASS|—|
|AC-05.3|Status у рядку списку|S-02-A/B|Кожен рядок має Status|PASS|—|
|AC-06.1|Порожній comment → validation|REF-01 Comment states; P1 comment-validation|«Enter a comment before adding.»; entry не додано|PASS|—|
|AC-06.2|Збережений comment з'являється|REF-01 Saved; P1 comment-saved|Entry з текстом|PASS (UI); збереження — SIM|persistence — IMPL|
|AC-06.3|Author у comment|Saved entry|«Member A»|PASS|—|
|AC-06.4|Час у comment|Saved entry|«12 Dec 2026, 10:42»|PASS|—|
|AC-06.5|Помилка збереження → error, entry не додано|REF-01 Save failure; P1 comment-failure|«Couldn't save comment. Try again.»; текст лишився в полі; нового entry немає|PASS (UI)|transactional save — IMPL|
|AC-07.1|Нова issue — Open|ISS-009 new|Status Open|PASS|—|
|AC-07.2|4 статуси|REF-01 Status transition matrix|Open, In Progress, Resolved, Closed (ISS-001…004)|PASS|—|
|AC-07.3|Оновлений status видно після Apply|Prototype P-14; REF-01 Prepared outcomes|ISS-003 Resolved → Closed; status-controls disabled|PASS (SIM)|persistence — IMPL|
|AC-07.4|Non-assignee не змінює status, зокрема Lead|S-03 (Lead + ISS-003); REF-01 Permission matrix|Status і Apply disabled для Lead non-assignee і Member non-assignee; enabled для Member assignee і Lead assignee (ISS-007)|PASS (UI)|серверна авторизація — IMPL|
|AC-07.5|Options status — лише дозволені переходи|REF-01 Dropdown options (Status); Status transition matrix|Для ISS-003 Resolved: In Progress, Closed; поточний Resolved не пропонується|PASS|серверна валідація — IMPL|
|AC-08.1|High і не Closed у Important|S-02-B (A)|ISS-002 (High/In Progress), ISS-003 (High/Resolved)|PASS|—|
|AC-08.2|Critical і не Closed у Important|S-02-B|ISS-001 (Critical/Open), ISS-007 (Critical/Resolved)|PASS|—|
|AC-08.3|Low/Normal не в Important|S-02-B|ISS-005 (Normal), ISS-008 (Low) відсутні; ISS-006 (Not Set) теж відсутня за загальним predicate|PASS|—|
|AC-08.4|Closed не в Important|S-02-B; P1 after-close|ISS-004 (Critical/Closed) відсутня; після закриття ISS-003 зникає з Important|PASS|—|
|BR-04/05; D-03|Not Set — відображення, не option|S-02-A ISS-006; REF-01 Dropdown options|«Not Set» лише як значення; у меню його немає|PASS|—|
|BR-08.1|Лише 4 переходи; Closed без вихідних|REF-01 Status transition matrix; P1 Closed|Open→In Progress; In Progress→Resolved; Resolved→In Progress/Closed; Closed→None|PASS|серверна валідація — IMPL|
|BR-09.1|Resolved ≠ Closed|S-02-B|ISS-003, ISS-007 (Resolved) присутні в Important|PASS|—|
|D-02|S-01 без контролів|S-01 (A)|Лише «Mini Issue Tracker / Authentication entry — mechanism TBD»|PASS|автентифікація — IMPL|
|D-04|Нова issue без assignee; без assignee status не змінює ніхто|ISS-009 new; REF-01 ISS-005|ISS-009 Unassigned, усі controls disabled для Member A; ISS-005 «None — Unassigned»|PASS|—|
|D-05|Заборонені controls disabled, не приховані|S-03 Lead; P1 Member A view|Disabled controls видно сірими|PASS|—|
|D-07|Return веде на попередню вкладку|Prototype P-11, P-13|Із S-03 після All → S-02-A; після Important → S-02-B|PASS (SIM)|—|

## Окремі контрольні перевірки

- [x] Lead non-assignee не змінює status. Доказ: S-03 (Lead + ISS-003), Status і Apply disabled; REF-01 Permission matrix, рядок «Lead non-assignee».
- [x] У Create лише Title/Description. Доказ: M-01 і REF-01 Create Issue states.
- [x] High/Critical Resolved (ISS-003, ISS-007) у Important. Доказ: S-02-B.
- [x] Closed без вихідних переходів. Доказ: REF-01 «ISS-004 Closed — None»; P1 ISS-003 Closed — status-controls disabled.
- [x] Усі джерельні ID реальні; немає US-10/US-11. Доказ: REF-01 посилається на US-01…US-08, BR, AC, D-ID.
- [x] HTTPS, backup, response time не перетворено на екрани. Доказ: таких frames немає.
- [x] Немає зайвих controls: page icon, checkbox рядка, bulk, Delete, Search, Sort, Attachments, AI. Доказ: Screenshot A.

## Частина B — UX

|UX-ID|Проблема|Де видно|Рекомендація|
|---|---|---|---|
|UX-05|Title у рядку підкреслено як посилання, але в прототипі клікабельна комірка ID. Користувач клікає по Title і потрапляє у форму Create Issue.|S-02-A/B, Prototype Flow 1|Зробити клікабельним Title (C-04), як у контракті; див. DEF-P01/P02|
|UX-06|Disabled Status для Lead на ISS-003 не пояснює, чому дія недоступна. Пояснення є лише в REF-01, а він не є частиною продукту.|S-03 (Lead + ISS-003)|Коротка підказка біля disabled Status, напр. «Only the current assignee can change status» (UX copy, PROPOSED)|

Ці спостереження зроблено на low-fidelity макеті. Вони не замінюють сертифікацію accessibility чи тест з реальними користувачами.

## Частина C — Defect / UX IDs

|DEF-ID / UX-ID|Severity|Location|Source|Evidence|Minimal correction|
|---|---|---|---|---|---|
|DEF-P01|Major|Prototype, S-02-A (2002:4)|M §17 (Create Issue → M-01 overlay; Cancel → Close overlay); 03 TR-04, TR-09; T-09|Клік поза кнопками (Title, Status, порожнє місце) відкриває M-01 через Navigate; з неї Cancel не повертає на список|Видалити зайву interaction з frame / фонового шару S-02-A; P-01 лишити лише на C-03. **FIXED**, повторно перевірено|
|DEF-P02|Minor|Prototype, S-02-A / S-02-B, рядок ISS-003|03 C-04 (Title link); AC-02.3|Hotspot P-10/P-12 на комірці ID, а не на Title|Перенести hotspot на текст Title. **FIXED** (S-02-A перевірено; S-02-B — повідомлення бригади)|
|UX-05|Minor|S-02 rows|consistency|див. Частину B|разом із DEF-P02|
|UX-06|Trivial|S-03 Status disabled|error prevention|див. Частину B|підказка (PROPOSED copy)|

## Завершення

|Поле|Значення|
|---|---|
|UI design coverage|**complete**: усі 33 AC і UI-релевантні BR/D мають видимий доказ; DEF-P01/P02, знайдені під час аудиту, виправлено.|
|Prototype evidence|**verified by click-test**: оператор G6 особисто пройшов P-01…P-19b у Present (07). Мінітест з одногрупником (Кравченко О.) — 3 завдання виконано, одне вагання (07, UX-07).|
|Implementation tests outstanding|NFR-01 (response time < 1 s); NFR-02 (authentication); NFR-03 (HTTPS); NFR-04 (backup); persistence issues, status і comments; генерація ID і created_at; серверна авторизація прав (US-03 п.3, AC-04.2, AC-07.4); серверна валідація полів і переходів (AC-01.2/01.3, AC-07.5, BR-08.1); транзакційне збереження comment (AC-06.5)|

Загального висновку «усі AC виконано» немає: частину вимог макет не може перевірити, вони лишаються на реалізацію (IMPL).

## Контроль D

|Reviewer|Date|Accepted|Rejected / Deferred|Comment|
|---|---|---|---|---|
|Потурайко Назар (оператор G6)|12.12.2026|DEF-P01, DEF-P02, UX-05|UX-06 — DEFERRED: нова UX copy не входить до погодженого brief; її можна додати після MVP окремим D-ID|Кожен рядок частини A звірено із Screenshot A/B і з тим, що видно в Present.|
|Невмовенко Всеволод (автор макета)|12.12.2026|DEF-P01, DEF-P02 — прийнято до виправлення у Figma|—|Виправлено 12.12.2026; повторну перевірку провів Потурайко Н. (07, 08).|

Після аудиту змінено лише prototype interactions (DEF-P01, DEF-P02). Статичний макет не змінювався. Виправлення перевірено повторно в Present (07); S-02-B — за повідомленням бригади, бо в перевірці AI за посиланням для перегляду hotspot ще був на ID (09, AI-15).
