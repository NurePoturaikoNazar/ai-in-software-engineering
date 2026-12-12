# 09 AI Interaction Log v1.3 — Додаток B2

Проєкт: Mini Issue Tracker. Бригада ПЗПІ-23-8: Потурайко Назар, Невмовенко Всеволод. Дата редакції: 12.12.2026.

> Формат — Додаток B2 методички: дата / оператор / крок; інструмент / режим; контекст / версія; запит / відповідь; рішення / доказ; ліміт / резервні дії. Запити G1–G6 побудовано на основі промптів методички (M §5, §7, §9, §11, §12, §19) й адаптовано до роботи з файлами; вони наведені для відтворюваності етапу, а не як дослівна стенограма кожної сесії.

## Інструменти та режим

|Поле|Значення|
|---|---|
|Текстовий AI-асистент|Claude Code (десктопний застосунок Claude, вкладка Code)|
|Модель|Claude Opus 5.5|
|Рівень міркування (effort)|medium (середній)|
|Спосіб передачі контексту|Локальні файли: `SD_Spec.docx.md` (S1), `Mini_Issue_Tracker_UX_UI_Methodological_Guide_UA.docx.md` (M), файли `pract/00…08`|
|Дизайн|Figma Design + Figma Agent (F1, F2, P1 states); оператор — Невмовенко Всеволод|
|Мова запитів|українська (Figma brief — англійською, як вимагає M §12)|

## Зведення сесій

|AI-ID|Дата|Оператор|Крок|Результат|
|---|---|---|---|---|
|AI-01|08.11.2026|Потурайко Н.|G1 Input Pack|01 v1.0|
|AI-02|08.11.2026|Потурайко Н.|Decision Log|00 v1.0 (D-01…D-08 PROPOSED)|
|AI-03|08.11.2026|Потурайко Н.|G2 Screen Map|02 v1.0|
|AI-04|08.11.2026|Потурайко Н.|G3 Screen Contracts|03 v1.0|
|AI-05|08.11.2026|Потурайко Н. / Невмовенко В.|G4 Plan Review|04 v1.0|
|AI-06|08.11.2026|Потурайко Н.|G5 Figma brief|05 v1.0|
|AI-07|12.12.2026|Потурайко Н.|Звірка з S1, v1.0 → v1.1|DEF-01…DEF-06|
|AI-08|12.12.2026|Потурайко Н.|Звірка з методичкою, v1.1 → v1.2|DEF-07…DEF-14, DEF-D15…DEF-D17, цей журнал|
|AI-09a|12.12.2026|Невмовенко В.|F1, спроба 1|BLOCKED (read-only), DEF-D18, DEF-D19|
|AI-09|12.12.2026|Невмовенко В.|F1 Figma Agent|Wireframes_v1|
|AI-09b|12.12.2026|Потурайко Н.|Ручний огляд F1 з AI|DEF-F01, UX-04|
|AI-10|12.12.2026|Невмовенко В.|F2 Figma Agent|Wireframes_v2 + Change Report|
|AI-10b|12.12.2026|Потурайко Н.|Перевірка F2|DEF-F01 FIXED|
|AI-12|12.12.2026|Невмовенко В.|P1 states, Figma Agent|13 prepared frames|
|AI-12b|12.12.2026|Потурайко Н.|Перевірка P1 states|OK, план P-16 виправлено|
|AI-13|12.12.2026|Потурайко Н.|Проходження прототипу в Present|07; DEF-P01, DEF-P02|
|AI-11|12.12.2026|Потурайко Н.|G6 фінальний аудит|06 v1.0|
|AI-15|12.12.2026|Потурайко Н.|Повторна перевірка прототипу|DEF-P01, DEF-P02 FIXED|
|AI-16|12.12.2026|Потурайко Н.|Мінітест і фінальна звірка комплекту|07 v1.1, UX-07|
|AI-14|12.12.2026|Потурайко Н.|Фіналізація комплекту|06–09 заповнено, ролі уточнено|

---

### AI-01 — G1: Input Pack

|Поле|Значення|
|---|---|
|Date / operator / step|08.11.2026 / Потурайко Назар / G1|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|S1 повністю (`SD_Spec.docx.md`, §0–§9). Інших UI-прикладів не додано [M §5].|

**Запит:**

> Ти — аналітик вимог. Прочитай повністю файл `SD_Spec.docx.md` (специфікація Mini Issue Tracker, далі S1) і створи UX/UI Design Input Pack лише з нього. Екрани ще не проєктуй.
>
> 1. Спочатку назви прочитаний файл і перелічи розділи, які в ньому є. Якщо щось не прочиталось — скажи про це, не вдавай, що прочитано все.
> 2. Визнач Release MVP за §8 (Release Scope), а не за Candidate MVP з §4. Суперечності між розділами не «скасовуй» мовчки — винеси їх окремо в Q.
> 3. Сформуй розділи: Product purpose (до 3 речень) і actors; Included US / Deferred / Future / Out of scope; для кожної включеної US — ID, actor, мета і ВСІ AC з вихідними ID; UI-релевантні BR (права, початкові значення, переходи status, Important, comments, заборонені дії); NFR з позначкою, чи перевіряються вони макетом; Q-ID (конфлікти, прогалини, питання до людини).
> 4. Для кожного твердження вкажи Source (розділ + US/AC/BR) і тип: SOURCE / DERIVED / PROPOSED / UNRESOLVED.
> 5. US-03 має ненумеровані критерії — посилайся як «US-03, AC, пункт N», не вигадуй AC-ID. Gherkin-сценарії не рахуй як окремі AC.
> 6. Збережи всі негативні умови: відсутні права, недопустимі переходи (BR-08.1), помилку збереження comment (AC-06.5), виключення з Important (AC-08.3/08.4). Розрізняй Not Set і встановлений priority. Не прирівнюй Resolved до Closed (BR-09.1). BR-06 стосується лише priority.
> 7. Не додавай нових функцій, полів, ролей, екранів, способів автентифікації. Не називай SR-10/SR-11 «US-10/US-11».
> 8. Закінчи Source Check: таблиця US → кількість AC → місце в Pack; перелік excluded з причиною; список Q. Очікувано 8 US і 33 AC — якщо вийшло інакше, поясни розбіжність.
>
> Не оголошуй Pack погодженим. Виведи Markdown, придатний для збереження як `01_Input_Pack_v1.0.md`.

|Поле|Значення|
|---|---|
|Response|Input Pack: 8 US, реєстр 33 AC, BR, NFR-01…NFR-04, Q-ID, Source Check.|
|Decision / evidence|Прийнято структуру та вихідні AC-ID. Пізніше знайдено DEF-01 (NFR), DEF-02 (хибне Q) — виправлено в AI-07.|
|Limit / fallback|Обмежень не було.|

### AI-02 — Decision Log

|Поле|Значення|
|---|---|
|Date / operator / step|08.11.2026 / Потурайко Назар / після G1 [M §6]|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|01 v1.0; M §6 (таблиця D-01…D-08)|

**Запит:**

> На основі `01_Input_Pack_v1.0.md` і таблиці D-01…D-08 з §6 методички підготуй `00_Decision_Log_v1.0.md` за шаблоном Додатку B1.
>
> Для кожного D-ID запиши: питання, розглянуті варіанти, обраний підхід, обґрунтування і джерело (S1 або M). Усі записи — зі статусом PROPOSED. Таблицю APPROVED залиш порожньою: її заповнює людина після погодження. Для D-04 явно познач, що в S1 це не деталізовано і потрібне окреме підтвердження.
>
> Не вирішуй самостійно неоднозначності, яких немає в D-01…D-08 — винеси їх як Q-ID. Не додавай роль Reviewer чи дію Approve для Resolved → Closed (M §6). Додай розділ «Контрольні точки A–D» і правило: зміна APPROVED-рішення — лише новим записом і новою версією.

|Поле|Значення|
|---|---|
|Response|Decision Log з D-01…D-08 PROPOSED, Q-ID, контрольні точки.|
|Decision / evidence|Невмовенко В. погодив D-01…D-08 08.11.2026 (таблиця APPROVED у 00).|
|Limit / fallback|—|

### AI-03 — G2: Screen Map

|Поле|Значення|
|---|---|
|Date / operator / step|08.11.2026 / Потурайко Назар / G2|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|01 v1.0 + 00 v1.0 (лише APPROVED D-ID)|

**Запит:**

> Ти — UX architect. Використовуй лише `01_Input_Pack_v1.0.md` і APPROVED-рішення з `00_Decision_Log_v1.0.md`. Не повертай Deferred/Future функції (US-09, SR-10, SR-11).
>
> Побудуй мінімальну систему екранів для Release MVP: S-01 Authentication boundary (без контролів, D-02); S-02 Issues List зі станами S-02-A All, S-02-B Important, S-02-C Empty; M-01 Create modal; S-03 Issue Details; REF-01 — службова state reference поза продуктовими frames. Не створюй окремих сторінок Assignment, Priority, Status, Comments чи Important.
>
> 1. Screen Inventory: ID | Тип (screen / state / modal / annotation) | Name | Purpose | Actors | Entry | Exit | Source/D-ID.
> 2. Для кожного екрана: Visible data, Inputs, Actions, Role/state conditions, Errors/empty states, Exit, Source.
> 3. Окремо: скільки продуктових поверхонь і скільки Figma frames потрібно для демонстрації станів.
> 4. Таблиця переходів TR-ID | From | Actor | Trigger | Preconditions | To | Visible result | Requirement/D-ID. Недопустима дія не створює переходу.
> 5. User flows текстом для: створення і перегляду; validation і Cancel; призначення і priority (Lead); усіх 4 переходів BR-08.1, включно з Resolved → In Progress; comment success / validation / save error; Important; заборонена зміна status для Member non-assignee і для Lead non-assignee; issue без assignee; порожній список.
> 6. Використовуй baseline-дані M §20 і звіряй assignee: ISS-001 Member A, ISS-002 Member B, ISS-003 Member A, ISS-004 Member B, ISS-005/006 Unassigned, ISS-007 Lead, ISS-008 Member A.
> 7. Наведи 3 приклади того, що НЕ слід додавати, навіть якщо це типово для issue trackers.
>
> Наприкінці — unresolved рішення і що план не покриває. Не створюй зображень, коду чи Figma-файлу. Не оголошуй план затвердженим.

|Поле|Значення|
|---|---|
|Response|02 v1.0: Inventory, переходи, user flows.|
|Decision / evidence|Прийнято. Знайдені пізніше DEF-04, DEF-06 (AI-07) і DEF-08…DEF-10 (AI-08) виправлено.|
|Limit / fallback|—|

### AI-04 — G3: Screen Contracts і Traceability

|Поле|Значення|
|---|---|
|Date / operator / step|08.11.2026 / Потурайко Назар / G3|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|01 v1.0; 00 (APPROVED); 02 v1.0 після ручної перевірки|

**Запит:**

> Підготуй Developer-Verifiable Screen Contracts за `02_Screen_Map_v1.0.md`. Не додавай продуктових вимог; нові UX-рішення познач як PROPOSED D-ID, не SOURCE.
>
> Для кожного screen/state:
> 1. ID, призначення, actors, entry.
> 2. Таблиця Visible data: поле | обов'язковість | вигляд відсутнього значення («Not Set», «Unassigned») | Source.
> 3. Таблиця Controls: C-ID | label | type | visible/enabled умова | trigger | результат | Source/D-ID.
> 4. Default, empty, validation, error states.
> 5. Incoming/outgoing TR-ID.
> 6. Що перевіряється в макеті (UI), у прототипі (SIM) і лише в реалізації (IMPL).
>
> Окремо:
> - Permission matrix: Member non-assignee / Member assignee / Lead non-assignee / Lead assignee × view, create, comment, assign, change priority, change status. Assignee — відношення до issue, не роль. Lead не має автоматичного права на status (AC-07.4). Джерело права assign — S1 §1 Open Questions + US-03, AC, пункт 3, а не BR-06.
> - Повна матриця 4×4 status transitions; лише 4 переходи BR-08.1; Closed без вихідних; без assignee status не змінює ніхто.
> - Important predicate: priority ∈ {High, Critical} AND status ≠ Closed; приклади High+Resolved, Critical+Closed, Not Set.
> - Для Create: таблиця користувацьких полів і автоматичних (ID, status, priority, assignee, author, created_at).
> - Closed не блокує comments і priority.
>
> Traceability: Source ID/пункт | UIR-ID | Screen/State | C-ID або annotation | Test ID | Verification level — для всіх 33 AC + UI-релевантних BR/NFR.
>
> Tests TC-xx: actor/context, precondition, action, expected visible result, що цим тестом не доводиться. Не став PASS за майбутній макет. Бізнес-рішення, що потрібні, — окремим списком.

|Поле|Значення|
|---|---|
|Response|03 v1.0: контракти, матриці, traceability, тести.|
|Decision / evidence|Прийнято. DEF-05 (AI-07), DEF-07, DEF-11 (AI-08) виправлено.|
|Limit / fallback|—|

### AI-05 — G4: Plan Review

|Поле|Значення|
|---|---|
|Date / operator / step|08.11.2026 / Потурайко Назар (запит), Невмовенко Всеволод (рецензент-людина) / G4|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|S1 повністю; 00, 01, 02, 03 v1.0|

**Запит:**

> Перевір план як критичний рецензент. Не захищай попередні відповіді. Зістав `SD_Spec.docx.md`, APPROVED-рішення з 00, Input Pack 01, Screen Map 02 і Screen Contracts 03. Якщо якогось файла немає в контексті — назви обмеження і не стверджуй, що перевірив відповідність S1.
>
> Пройди кожну US і кожен AC. Шукай: пропуски; зайві функції; підміну вимог UX-рішеннями; неправильні права; незаконні status transitions; неправильне трактування Resolved чи Not Set; неможливі маршрути; невизначені результати дій; дублювання екранів; зайві product controls; непокриті empty/error states; невідповідність сценаріїв baseline-даним.
>
> Особливо перевір: Lead non-assignee не змінює status; у Create лише Title/Description; Important містить High/Critical Resolved (ISS-003, ISS-007); Closed не має переходів; усі джерельні ID реальні (немає US-10/US-11, BR-06 не використано для assign); HTTPS/backup не стали екранами.
>
> Вихід 1 — coverage-матриця всіх 33 AC: COVERED / MISSING / AMBIGUOUS з доказом у плані.
> Вихід 2 — DEF-ID | severity | source | де в плані | проблема | мінімальне виправлення; окремо UX-пропозиції.
> Вихід 3 — Q-ID, що блокують генерацію, і ті, що можна відкласти.
> Вихід 4 — PLAN READY / NOT READY з поясненням; це лише рекомендація, рішення за людиною.
>
> Не додавай «покращень» без виявленої проблеми і не змінюй джерело.

|Поле|Значення|
|---|---|
|Response|04 v1.0: coverage 33/33, Defect Log, вердикт.|
|Decision / evidence|Рецензент Невмовенко В. окремо перевірив матриці та граничні сценарії (контроль B, 04).|
|Limit / fallback|AI-рецензія в тому самому процесі не незалежна [M §11] — тому контроль B виконала людина.|

### AI-06 — G5: Figma brief

|Поле|Значення|
|---|---|
|Date / operator / step|08.11.2026 / Потурайко Назар / G5|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|Лише погоджені 01, 03 і 00 (APPROVED)|

**Запит:**

> Скомпілюй один self-contained англомовний Figma Design implementation brief з погоджених `03_Screen_Contracts_v1.0.md`, `01_Input_Pack_v1.0.md` і APPROVED D-ID з 00. Це не новий дизайн і не переказ специфікації. Зразок структури — Додаток A методички; використовуй його для порівняння, а не замість власних контрактів.
>
> Обов'язкові секції: purpose and scope; design constraints; canonical screens/states з точними ID (S-01, S-02-A/B/C, M-01, S-03, REF-01); labels/data; controls з C-ID і permissions; status transitions; Important predicate; empty/error examples; navigation intent; baseline sample data (ISS-001…ISS-008); exclusions; acceptance checklist; completion report.
>
> Кожне правило — один раз, з коротким посиланням [Source/D-ID]. Без Candidate MVP, історії обговорення, backend і деталей Deferred/Future.
>
> Вимоги до макета: editable native layers; reusable local components (Button, Field, Badge, Row, Dropdown); Auto Layout де доречно; grayscale low-fi; осмислені назви шарів; одна сторінка; анотації поза продуктовими frames; без page icon placeholders, декоративних квадратів, row-selection і bulk controls. State reference — усі 4 статуси і всі 4 role/assignee контексти, без 16 повних екранів. Prototype — лише анотації; не просити експорт, backend, auth чи conditional logic.
>
> Якщо потрібне рішення не має APPROVED D-ID — не ховай його, а поверни BLOCKER. Виведи лише текст Markdown-файла `05_Figma_Brief_v1.0.md`, без вступу.

|Поле|Значення|
|---|---|
|Response|05 v1.0.|
|Decision / evidence|Контроль C (Невмовенко В., оператор Figma): файл відкрито в редакторі, повний текст, немає незаповнених дужок, 4 статуси, predicate незмінний (08, CHK-G5).|
|Limit / fallback|—|

### AI-07 — Звірка з S1, v1.0 → v1.1

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / повторні G1, G4|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|S1; 00–05 v1.0|

**Запит:**

> Звір файли `pract/00…05` з `SD_Spec.docx.md` (§0–§8). Для кожної невідповідності: що не так, джерело в S1, мінімальне виправлення. Перевір нумерацію і зміст NFR (§6 і Updated NFRs §8), чи немає відкритих питань, на які S1 уже відповідає (§1 Open Questions), узгодженість статусів D-рішень і нумерації Q між файлами, колізії ID. Виправ лише доказові невідповідності, познач версію v1.1 і запиши дефекти в 04 як DEF-ID. Не змінюй тексти APPROVED-рішень.

|Поле|Значення|
|---|---|
|Response|v1.1; DEF-01…DEF-06 у 04.|
|Decision / evidence|Усі правки прийнято; повторно перевірив Невмовенко В. 12.12.2026 (04, 08).|
|Limit / fallback|—|

### AI-08 — Звірка з методичкою, v1.1 → v1.2

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / повторні G1–G5, підготовка 06–09|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|S1; M; робоча програма дисципліни (PDF); `pract/00…08` v1.1; репозиторій іншої бригади — лише для порівняння структури комплекту|

**Запит:**

> У папці `pract/` — наші файли практичної. Звір їх із методичкою `Mini_Issue_Tracker_UX_UI_Methodological_Guide_UA.docx.md` і специфікацією `SD_Spec.docx.md` та виправ.
>
> Перевір: (1) формат кожного артефакту відповідає промптам і шаблонам методички (G1 §5, D-Log §6/B1, G2 §7, G3 §9, G4 §11, G5 §12/Додаток A, журнали B2/B3, комплект §22); (2) джерела правил — зокрема, що BR-06 не використано для assign (M §4); (3) сценарії відповідають baseline-даним M §20; (4) у шаблонах 06–08 немає вигаданих результатів і прикладів із Додатку B3, виданих за наші; (5) є всі обов'язкові файли комплекту.
>
> Виправ лише доказові невідповідності, збережи вихідні ID і тексти APPROVED-рішень, познач редакцію v1.2 і запиши кожну правку як DEF-ID у 04 (план) або 08 (документи процесу). Результатів Figma не вигадуй — 06/07 залиш шаблонами. Підписи контролів A і B став від імені Потурайка Назара та Невмовенка Всеволода (дозвіл надано).

|Поле|Значення|
|---|---|
|Response|DEF-07…DEF-14 (04, прохід 2), DEF-D15…DEF-D17 (08); створено 09; 08 перейменовано на `08_Defect_Change_Log_v1.0.md`.|
|Decision / evidence|Прийнято всі правки. Невмовенко В. перевірив матриці прав і переходів та граничні сценарії ISS-003/004/006 і F-07 (04 «Reviewer записи»).|
|Limit / fallback|PDF робочої програми не розпізнано (кодування) — використано M і S1. Доступу до Figma немає, тому F1–G6 не перевірялись.|

---

## Figma-етапи, прототип і фінальний аудит

### AI-09a — F1, спроба 1 (заблоковано доступом)

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Невмовенко Всеволод / F1|
|Tool / mode|Figma Design → Agent; модель Agent не зафіксовано|
|Context / version|Вкладення `05_Figma_Brief_v1.0.md` (revision 1.2)|
|Prompt|Launcher F1 з M §13 (дослівно)|
|Response|Agent прочитав brief, але файл був read-only: frames і компоненти не створено. Зауваження Agent: у brief є посилання на відсутній розділ Traceability; заголовок v1.2 не збігається з назвою файла.|
|Decision / evidence|Обидва зауваження прийнято (DEF-D18, DEF-D19 у 08), brief виправлено. Генерацію повторено у власному файлі з правом редагування (AI-09).|
|Limit / fallback|Спроба могла витратити частину AI credits; баланс не зафіксовано. Резервний маршрут M §16: «Agent відсутній / немає права edit — перевірити файл і доступ».|

### AI-09 — F1: Figma Agent, основна генерація

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Невмовенко Всеволод / F1|
|Tool / mode|Figma Design → Agent; власна редагована копія файла `Mini Issue Tracker — UX/UI (Copy)` (file key SleuYFDJYmePCCur8SAl2H); модель Agent не зафіксовано|
|Context / version|Вкладення `05_Figma_Brief_v1.0.md` (revision 1.2)|
|Prompt|Launcher F1 з M §13 (дослівно, наведено нижче)|
|Response|Створено на одній сторінці: S-01 (node 2002:2), S-02-A (2002:4), S-02-B (2002:8), S-02-C (2002:12), M-01 (2002:16), S-03 (2002:18), REF-01 State reference (2002:23), Local components (2002:31): Button, Tab, Field, Badge, Row, Dropdown. Agent повідомив: Important містить лише ISS-001/002/003/007; навігація лише задокументована; traceability 33 AC не перевіряв (немає у brief); додаткові деталі прикладів і тексти validation — ілюстративні; auth/persistence/server permissions не тестувались.|
|Decision / evidence|Результат прийнято як Wireframes_v1. Ручний огляд — 08 «Ручний огляд F1»: 1 Minor (DEF-F01, не видно options dropdown), 1 UX (UX-04, тексти помилок comments). Скриншоти: `evidence/F1_v1_screens_A.png`, `evidence/F1_v1_REF-01_B.png`.|
|Limit / fallback|Повідомлень про ліміт не було / не зафіксовано. Окрему резервну копію BEFORE_REVIEW не зберігали; для відкату доступна Version history файла Figma.|

**Запит F1 (вкладення — `05_Figma_Brief_v1.0.md`):**

> Use the attached 05_Figma_Brief_v1.0.md as the approved design contract for Mini Issue Tracker. It is the only source for this generation.
>
> Create the canonical editable low-fidelity screens and compact state reference defined in the file. Keep its exact screen IDs, fields, permissions, transitions and Important Issues rule. Use native editable Figma layers, grayscale, local reusable components and Auto Layout where practical. Keep annotations outside product frames.
>
> Do not add page icons, square icon placeholders, row-selection controls, bulk actions or unsupported features. Do not create full-screen copies for every role/status combination. Do not build prototype interactions or backend logic.
>
> Read the complete attachment before editing. If it is missing, unreadable or contains a blocking unresolved decision, stop and identify the problem; do not invent a design.
>
> After generation, in this same response report:
>
> Created frames/state references; reused components; requirements not represented; assumptions or limitations. Do not claim that persistence, authentication or server permissions were tested.


### AI-09b — аналіз скриншотів F1 (підготовка ручного огляду)

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / ручний огляд після F1 (M §14)|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium (аналіз зображень + тексту)|
|Context / version|2 PNG (frames S-01…S-03; REF-01 + Local components), звіт Agent F1, 03, 05|
|Prompt|> Ось скриншоти Wireframes_v1 і звіт Figma Agent. Порівняй видиме з 05_Figma_Brief і 03_Screen_Contracts за таблицею ручного огляду M §14: структура, права, стани, priority, декор, службовий текст, comments, UI-якість. Для кожної перевірки — що саме видно і результат; невидиме познач NOT VERIFIED, а не PASS. Класифікуй знахідки як DEF / UX / Q з джерелом. Не вважай звіт Agent доказом. Запиши результат у 08 і підготуй короткий F2-запит лише для доказових невідповідностей.|
|Response|Таблиця огляду (08), DEF-F01, UX-04, F2-запит (AI-10).|
|Decision / evidence|UX-04 прийнято зміною 03; DEF-F01 — до F2. Огляд у самій Figma і перевірку редагованості шарів виконав Потурайко Н.|
|Limit / fallback|Нижня частина REF-01 («Prepared outcomes») на скриншоті обрізана — NOT VERIFIED.|

### AI-10 — F2: Figma Agent, корекція

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Невмовенко Всеволод / F2|
|Tool / mode|Figma Agent, той самий чат; виділено лише REF-01 і Local components|
|Prompt|Точковий F2-запит на основі M §15 лише для DEF-F01 (наведено нижче) + вкладений brief. Загальний F2-запит M §15 не надсилали: ручний огляд знайшов лише один доказовий дефект.|
|Response|Change Report: DEF-F01.1 Priority open dropdown (Low/Normal/High/Critical; «Not Set = absence, display only» поза меню); DEF-F01.2 Assignee (Member A/Member B/Lead, single-select); DEF-F01.3 Status для ISS-003 Resolved / Member A (In Progress, Closed; Resolved — поточне значення); DEF-F01.4 Open variant компонента Dropdown. Not represented: живе меню і застосування вибору. Unresolved: немає (знову зауваження про Traceability — див. DEF-D18).|
|Decision / evidence|Прийнято як Wireframes_v2. Звірка зі скриншотом (AI-10b): Open variant видно, канонічні frames не змінились; блок REF-01 2007:151 потребує окремого скриншоту.|
|Limit / fallback|Повідомлень про ліміт не зафіксовано.|

**Запит F2:**

> Review and minimally correct the selected Mini Issue Tracker frames against the attached approved brief. Preserve screen IDs, valid layout and existing correct content. Do not regenerate the whole design or add features. Edit only the selected REF-01 frame and local components; do not alter S-01, S-02-A/B/C, M-01, S-03 or backup copies.
>
> Evidence-backed defect DEF-F01: dropdown options are never visible, so AC-04.1, US-03 item 2 and AC-07.5 cannot be checked. Add to REF-01 one compact "Dropdown options" block with three opened Dropdown component examples:
> - Priority (C-11): Low, Normal, High, Critical. Not Set is NOT an option; note "Not Set = absence of priority, display only".
> - Assignee (C-09): Member A, Member B, Lead. Single select.
> - Status (C-13) for ISS-003 Resolved, actor Member A (assignee): In Progress, Closed only. Current status Resolved is not offered as a transition.
> Reuse the existing Dropdown component (add an "open" variant if needed). Keep it as a review annotation, not a product screen.
>
> Do not change permissions, transitions, sample data, comment texts or navigation. Do not wire a prototype or claim backend verification.
>
> After all edits, provide IN THIS RESPONSE a concise change table:
> CHANGE-ID | Screen/layer | What changed | Why | Source rule.
> Then list NOT REPRESENTED, UNRESOLVED and anything outside static-design verification. Report actual edits, not intended edits. Do not perform further redesign after the report.

### AI-10b — звірка Change Report F2 зі скриншотом

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / перевірка після F2 (M §15 «Що перевірити після F2»)|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|Change Report F2; `evidence/F2_v2_overview.png`; v1-скриншоти|
|Prompt|> Зістав кожен CHANGE-ID зі звіту Figma Agent з тим, що реально видно на новому скриншоті. Перевір, що канонічні frames S-01…S-03 не змінились порівняно з v1 і не з'явилось дублікатів. Що не видно — познач як непідтверджене, не як FIXED.|
|Response|Перший скриншот: DEF-F01.4 підтверджено, канонічні frames без змін, блок 2007:151 не в кадрі. Другий скриншот (повний REF-01): DEF-F01.1–F01.3 підтверджено; «Prepared outcomes on S-03» перевірено — OK.|
|Decision / evidence|DEF-F01 — FIXED, підтверджено (08). `evidence/F2_v2_REF-01_full.webp`.|
|Limit / fallback|Статичні приклади не доводять поведінку живого меню і збереження вибору (IMPL).|

### AI-12 — P1: Figma Agent створює демонстраційні стани

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Невмовенко Всеволод / P1 (підготовка станів)|
|Tool / mode|Figma Agent; модель не зафіксовано|
|Context / version|Wireframes_v2; вкладення `05_Figma_Brief_v1.0.md`|
|Prompt|Запит «P1 states» (наведено нижче): 13 копій frames зі станами після дії, без connections і анотацій усередині frames.|
|Response|Секція «P1 states» (2009:171): M-01 filled (2009:172), missing-Title (2009:186), missing-Description (2009:204); S-03 ISS-009 new (2009:222); S-02-A after-create (2009:276), one-issue (2009:307); S-03 ISS-003 from-Important (2009:378), Member A (2009:417), Closed (2009:474); S-02-B after-close (2009:528); S-03 comment-validation (2009:564), comment-saved (2009:627), comment-failure (2009:683). Оригінали не змінено. Припущення Agent: у validation-станах інше поле лишається заповненим; comment-стани — з погляду Member A.|
|Decision / evidence|Прийнято. Перевірка — AI-12b і 08 CHK-P1-STATES.|
|Limit / fallback|Connections Agent не налаштовує (M §17) — їх налаштував вручну Невмовенко В. (07).|

**Запит P1 states (без виділення, вкладення — brief):**

> Using the attached approved brief and the existing frames, create prepared demo states for a manual click-through prototype. Duplicate existing frames and reuse existing components; do not change S-01, S-02-A/B/C, M-01, S-03, REF-01 or Local components. Put all new frames in a new Section "P1 states" to the right. Product frames only: no annotations inside them.
>
> Create these frames with exact names:
> 1. P1 / M-01 filled — Title "Report totals mismatch", Description "The report total differs from the sum of its rows."
> 2. P1 / M-01 missing-Title — Title empty, error "Title is required".
> 3. P1 / M-01 missing-Description — error "Description is required".
> 4. P1 / S-03 ISS-009 new — Open, Not Set, Unassigned, Author Member A, Created at 12 Dec 2026, 11:05; no comments.
> 5. P1 / S-02-A after-create — 9 rows: baseline + ISS-009 Open / Not Set / Unassigned.
> 6. P1 / S-02-A one-issue — only ISS-009 (after Create from Empty).
> 7. P1 / S-03 ISS-003 from-Important — same as S-03 (Lead view); used so Return goes to S-02-B.
> 8. P1 / S-03 ISS-003 Member A — actor Member A (assignee): Assignee and Priority disabled, Status enabled with Apply enabled, value Closed selected.
> 9. P1 / S-03 ISS-003 Closed — Member A view after Apply: Status Closed, Status control disabled (no next status); comments and priority unchanged.
> 10. P1 / S-02-B after-close — only ISS-001, ISS-002, ISS-007.
> 11. P1 / S-03 comment-validation, 12. P1 / S-03 comment-saved, 13. P1 / S-03 comment-failure — S-03 ISS-003 with the matching comment state from REF-01.
>
> Keep the same data for the same issue ID everywhere. Do not create prototype connections, conditional logic or backend.
>
> Then report in this response: created frame names; anything not created; assumptions.

### AI-12b — перевірка P1 states у Figma

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / перевірка після підготовки P1|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium; вбудований браузер — перегляд файла Figma за посиланням (лише перегляд, без редагування)|
|Context / version|Figma-файл SleuYFDJYmePCCur8SAl2H; 03, 05, таблиця з'єднань P-01…P-19|
|Prompt|> Ось звіт Agent про P1 states і посилання на файл. Перевір сам у Figma кожен ключовий frame (не вір звіту): дані ISS-ID, enabled/disabled за роллю, тексти помилок, відсутність saved entry при failure; звір із 03/05 і з таблицею з'єднань P1. Чи все готово для прототипу?|
|Response|9 із 13 frames відкрито й звірено — OK (див. 08 CHK-P1-STATES). Знайдено невідповідність плану з'єднань (P-16) — план виправлено до налаштування. M-01 filled/missing-Title, from-Important, comment-saved окремо не відкривались (видно лише в загальному вигляді секції).|
|Decision / evidence|Стани готові до ручних connections.|
|Limit / fallback|Перегляд у браузері — статичний; поведінку переходів перевіряє Present (P1).|

### AI-13 — проходження прототипу в Present

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / P1, перевірка connections|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium; вбудований браузер, Figma Present за посиланням на прототип (лише перегляд)|
|Context / version|Prototype Flow 1–3, налаштований Невмовенком В.; план P-01…P-19b|
|Prompt|> Невмовенко налаштував з'єднання P-01…P-19b і три flows, за його перевіркою все правильно. Пройди прототип сам у Present по кожному P-ID, порівняй кожен результат з очікуванням (дані ISS-ID, стани, повернення на ту вкладку), а також клікни поза hotspots, щоб знайти зайві interactions. Що побачив — запиши; невідтворене не став PASS.|
|Response|Усі 21 заплановане з'єднання — PASS. Знайдено: на S-02-A клік поза кнопками (зокрема по Title) відкриває M-01 через Navigate, з якої Cancel не повертає (DEF-P01); hotspot ISS-003 стоїть на комірці ID, а не на Title (DEF-P02). Повторний тест: Create Issue → Cancel працює правильно, якщо M-01 відкрито кнопкою.|
|Decision / evidence|07 заповнено; DEF-P01, DEF-P02 передано Невмовенку В. (08) і виправлено — AI-15.|
|Limit / fallback|Прототип не зберігає даних; перевірено лише підготовлені стани.|

### AI-11 — G6: фінальний аудит доказів

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / G6|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium (аналіз зображень і тексту). M §19 пропонує ChatGPT; використано той самий запит в іншому інструменті.|
|Context / version|03, 05 (approved); Screenshot A `evidence/F1_v1_screens_A.png`; Screenshot B `evidence/F2_v2_REF-01_full.webp`; `evidence/F2_v2_overview.png`; протокол 07; перелік показаних Screen/State IDs; версія Wireframes_v2 + P1 states|

**Запит:** промпт G6 з M §19 дослівно, на початку додано:

> Показано: S-01, S-02-A, S-02-B, S-02-C, M-01, S-03 (Lead + ISS-003) — Screenshot A; REF-01 повністю — Screenshot B; 13 frames «P1 states» і Flow 1–3 переглянуто в Figma. Версія — Wireframes_v2 після F2. Результати прототипу — з 07; ти сам проходив їх у Present (AI-13).

|Поле|Значення|
|---|---|
|Response|06: частина A — усі 33 AC і UI-релевантні BR/D; PASS, крім AC-02.3 (PARTIAL у прототипі; після виправлення DEF-P01/P02 — PASS, AI-15). Persistence, авторизацію і NFR позначено IMPL. Частина B: UX-05, UX-06. Частина C: DEF-P01, DEF-P02. Завершення: UI coverage complete; prototype evidence verified by click-test.|
|Decision / evidence|Контроль D (06): Потурайко Н. прийняв DEF-P01, DEF-P02, UX-05; UX-06 — DEFERRED. Невмовенко В. прийняв DEF-P01/P02 до виправлення.|
|Limit / fallback|Нечитабельних станів немає. 16 повних комбінацій «роль × статус» навмисно замінено REF-01. Виправлення DEF-P01/P02 після цього аудиту AI вже не перевіряє: їх перевіряє людина в Present.|

### AI-15 — повторна перевірка прототипу після виправлень

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / P1, перевірка виправлень DEF-P01, DEF-P02|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium; вбудований браузер, Figma Present за посиланням для перегляду|
|Context / version|Prototype Flow 1 після правок Невмовенка В.|
|Prompt|> Все виконано. [Після першої перевірки:] Виправили S-02-B. [Після другої:] Тепер виправлено. [Після третьої:] У мене все нормально.|
|Response|Перевірка 1: DEF-P01 виправлено (клік поза кнопками нічого не відкриває, Create → Cancel повертає на список); Title ISS-003 на S-02-A відкриває S-03; на S-02-B hotspot ще на ID. Перевірки 2 і 3 (з перезавантаженням): на S-02-B за посиланням для перегляду hotspot досі на ID, Title не реагує.|
|Decision / evidence|DEF-P01 — FIXED (перевірено AI). DEF-P02 — FIXED: S-02-A перевірено AI; S-02-B — за повідомленням бригади, що в її Present перехід з Title працює. Розходження записано у 06, 07, 08.|
|Limit / fallback|Посилання для перегляду могло показувати не останню версію prototype interactions; доступу на редагування в AI немає, тому interaction на S-02-B напряму не перевірено.|

### AI-14 — фіналізація комплекту

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / оформлення 06–09|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|`pract/00…09`; посилання на Figma-файл і прототип; результат перевірки Невмовенка В.|
|Prompt|> п1-07 правильно усе / п 08-11 правильно / п 11-13 правильно / п 13-20 правильно / всі флови правильно (3 правильно). [посилання на прототип і дизайн] Зроби максимально уважно, прибери коменти (для нас які були), заповни хто чим займався (Всеволод — Figma, я перевіряв; текст — я, він перевіряв).|
|Response|06 і 07 переведено з шаблонів у v1.0; 08 і 09 доповнено; ролі уточнено (Figma — Невмовенко В., перевірка — Потурайко Н.; тексти — Потурайко Н., перевірка — Невмовенко В.); робочі нотатки й допоміжну інструкцію прибрано, а промпти Figma перенесено в 09.|
|Decision / evidence|Прийнято. Перевірка тексту — Невмовенко В.|
|Limit / fallback|Мінітест спершу позначено NOT RUN; результати внесено лише після повідомлення бригади (AI-16).|

### AI-16 — результати мінітесту і фінальна звірка комплекту

|Поле|Значення|
|---|---|
|Date / operator / step|12.12.2026 / Потурайко Назар / мінітест [M §21], фінальна перевірка комплекту [M §22]|
|Tool / mode|Claude Code, Claude Opus 5.5, effort medium|
|Context / version|`pract/00…09`; комплект іншої бригади (лише для порівняння структури); M §22|
|Prompt|> Мінітест пройдений успішно з одногрупником Олександр Кравченко. Він його пройшов, тільки не одразу зрозумів, як перейти до опису ISS-003. Перепровір абсолютно всі файли, порівняй з прикладом та скажи, чи все фінально зроблено.|
|Response|Мінітест внесено в 07 (без додавання деталей, яких бригада не повідомила); вагання класифіковано як UX-07. Звірка комплекту — 08, CHK-FINAL.|
|Decision / evidence|UX-07 — DEFERRED (Потурайко Н., Невмовенко В.).|
|Limit / fallback|AI не спостерігав мінітест сам — результати записано зі слів бригади.|
