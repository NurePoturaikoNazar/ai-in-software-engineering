# 02 Screen Map v1.2 — G2

Проєкт: Mini Issue Tracker. Дата: 08.11.2026; редакції v1.1 і v1.2: 12.12.2026. Автор: Потурайко Назар. Рецензент (контроль B): Невмовенко Всеволод. Статус: APPROVED у складі плану (див. `04_Plan_Review_v1.0.md`). Ідентифікатори переходів — TR-xx (тести в 03 — TC-xx).

Базується на: `01_Input_Pack_v1.0.md`, `00_Decision_Log_v1.0.md` (D-01..D-08, APPROVED).

## Screen Inventory (продуктові поверхні)

|Screen ID|Тип|Name|Purpose|Actors|Entry|Exit|Source / D-ID|
|---|---|---|---|---|---|---|---|
|S-01|screen (placeholder)|Authentication boundary|Нейтральна межа «вхід до застосунку»; механізм не визначено.|усі|перший візит|немає контролів; демо стартує зі S-02-A (TR-01)|BR-01; D-02|
|S-02|screen|Issues List|Перегляд усіх і важливих заявок.|Member, Lead|старт демо (TR-01); M-01 Cancel (TR-05); S-03 Return (TR-19)|M-01 (TR-04); S-03 (TR-09)|US-02; US-05; US-08; D-01|
|S-02-A|state of S-02|All Issues|Усі зареєстровані issues.|Member, Lead|старт демо; вкладка All (TR-03)|S-02-B; M-01; S-03|AC-02.1–02.3|
|S-02-B|state of S-02|Important Issues|High/Critical і не Closed.|Member, Lead|вкладка Important (TR-02)|S-02-A; M-01; S-03|AC-08.1–08.4; BR-09.1|
|S-02-C|state of S-02|Empty All|Нуль зареєстрованих заявок.|Member, Lead|порожній набір даних|M-01|AC-02.5|
|M-01|modal / overlay|Create Issue overlay|Створити нову заявку.|Member, Lead [BR-02; US-01]|Create Issue на S-02 (TR-04)|Cancel → S-02 (TR-05); Create → S-03 (TR-06)|US-01; D-01|
|S-03|screen|Issue Details|Повна інформація, assignment/priority/status, коментарі.|Member, Lead|Title рядка у S-02 (TR-09); успішний Create (TR-06)|Return → попередній стан S-02 (TR-19)|US-02–US-07; D-04–D-07|
|REF-01|службова annotation|State reference (поза продуктовими frames)|Службові приклади: permission matrix, transition matrix, state examples.|розробник / рецензент|не досяжно з прототипу користувача|—|M §8|

Розрізнення типів: **screen** — продуктова поверхня; **state** — той самий screen з іншими даними; **modal** — overlay над S-02; **component state** — enabled/disabled/error стан control усередині S-03 (не окремий frame продукту); **annotation** — REF-01, не бачить користувач застосунку.

**Не створювати** як окремі продуктові сторінки: Assignment, Priority, Status, Comments, Important (це стан списку, а не окрема сторінка), Change Priority, Delete, Attachments, Search, Sort, Dashboard, Notifications, User Admin, History.

## Figma frames count vs product screens

Кількість продуктових поверхонь: **4** (S-01, S-02, M-01, S-03) + 1 службова секція REF-01.
Очікувана кількість Figma frames: **6+** через окремі стани одного екрана (S-02-A / S-02-B / S-02-C), приклади помилок у M-01, success/validation/save-error для коментарів у S-03. Це не порушує правило «Important — не окремий екран».

## Visible data / Inputs / Actions per screen

### S-01 — Authentication boundary

- **Visible data:** назва застосунку; напис «Authentication entry — mechanism TBD».
- **Inputs:** немає.
- **Actions:** немає. S-01 без контролів; демо стартує зі S-02-A як із вже автентифікованого користувача [D-02].
- **Role/state conditions:** —
- **Errors/empty states:** —
- **Exit:** немає власних переходів; демонстрація починається зі S-02-A (TR-01).
- **Source:** S1 BR-01; D-02.

### S-02 — Issues List (загальні поля)

- **Header:** назва «Issues List»; action Create Issue.
- **Tabs:** All Issues / Important Issues.
- **Row поля:** ID, Title, Status, Priority, Assignee (або порожнє — «Unassigned»).
- **Inputs:** вибір tab; клік по Title.
- **Actions:** Create Issue → відкриває M-01; клік по Title рядка → S-03.
- **Role/state conditions:** усі ролі бачать і All, і Important однаково.
- **Errors/empty states:** S-02-C (empty All). Окремий empty-стан для Important не проєктується (UX-02 у 04: нове UX-рішення без D-ID, відхилено для MVP).
- **Exit:** M-01 (TR-04); S-03 обраної issue (TR-09); перемикання станів A↔B (TR-02/TR-03).
- **Source:** AC-02.1..AC-02.3, AC-02.5; AC-05.3; AC-08.1..AC-08.4; D-01, D-07.

**S-02-A (All):** усі зареєстровані issues, за будь-яким priority.
**S-02-B (Important):** фільтр `(priority ∈ {High, Critical}) AND (status ≠ Closed)`. Resolved включається.
**S-02-C (Empty All):** нуль зареєстрованих issues; текст «No issues yet» + видимі tabs і Create Issue.

### M-01 — Create Issue overlay

- **Visible data:** лейбли полів.
- **Inputs:** Title (обов'язкове), Description (обов'язкове, multiline).
- **Actions:** Create (валідна форма → S-03 з новою issue), Cancel (закриває overlay, повертає на попередній стан S-02).
- **Role/state conditions:** доступний обом ролям [BR-02; US-01].
- **Errors/empty states:** validation error якщо Title порожній («Title is required»); validation error якщо Description порожній; valid-success stub із новим ID.
- **Exit:** Cancel → попередній стан S-02 без створеної issue (TR-05); валідний Create → S-03 нової issue (TR-06); невалідний Create → залишається M-01 з помилкою (TR-07/TR-08).
- **Source:** AC-01.1..AC-01.5; D-01, D-04.

> **Не додавати** у M-01 input'и для: status, priority, author, ID, assignee, attachments.

### S-03 — Issue Details

- **Visible data:** ID, Title, Description, Status, Priority, Assignee, Author, Created at.
- **Inputs:**
  - Assignee: dropdown members → Apply (видимість: Lead enabled; Member disabled).
  - Priority: dropdown {Low, Normal, High, Critical} → Apply (видимість: Lead enabled; Member disabled). Not Set — лише як індикація поточного стану.
  - Status: dropdown дозволених переходів для поточного current assignee → Apply (видимість: current assignee enabled; інші disabled; для Closed — немає дозволених наступних станів, тож control disabled/no-options).
  - Comment input: textarea + Add Comment action.
- **Actions:** Apply Assignee / Apply Priority / Apply Status (кожна — окрема кнопка поруч із control); Add Comment; Return to Issues List.
- **Role/state conditions:** detailed матриця — див. `03_Screen_Contracts_v1.0.md`.
- **Errors/empty states:**
  - Empty comment → validation error під полем; saved entry не створюється.
  - Comment save failure → error-banner; saved entry не створюється.
  - Assignee = Unassigned → display label.
  - Priority = Not Set → display label.
- **Exit:** Return to Issues List → попередній стан S-02-A або S-02-B (TR-19). Apply-дії та коментарі залишають користувача на S-03 (TR-10…TR-18).
- **Source:** AC-02.4; AC-04.1, AC-04.2; AC-05.1, AC-05.2; AC-06.1..AC-06.5; AC-07.1..AC-07.5; BR-04/05/06/08/08.1/09.1; D-03, D-04, D-05, D-06.

> **Не створювати** окремі сторінки для Assign, Priority, Status, Comments — усе на S-03.

## Transition table

|TR-ID|From|Actor|Trigger|Preconditions|To|Visible result|Requirement / D-ID|
|---|---|---|---|---|---|---|---|
|TR-01|— (S-01 лише межа)|Member/Lead|старт демо без контролю|користувач уже автентифікований (D-02)|S-02-A|повний список|BR-01; D-02|
|TR-02|S-02-A|Member/Lead|клік по вкладці Important|немає|S-02-B|відфільтрований список|AC-08.1..AC-08.4; D-01|
|TR-03|S-02-B|Member/Lead|клік по вкладці All|немає|S-02-A|повний список|AC-02.1; D-01|
|TR-04|S-02-A/B|Member/Lead|клік по Create Issue|немає|M-01|відкрито overlay|US-01; D-01|
|TR-05|M-01|Member/Lead|Cancel|немає|попередній S-02-A або B|overlay закрито, issue не створено|D-07|
|TR-06|M-01|Member/Lead|Create з валідними полями|Title ≠ ∅, Description ≠ ∅|S-03 (new issue)|нова issue Open, no priority, no assignee|AC-01.1..AC-01.5|
|TR-07|M-01|Member/Lead|Create без Title|Title = ∅|M-01 з error|«Title is required»; issue не створено|AC-01.2|
|TR-08|M-01|Member/Lead|Create без Description|Description = ∅|M-01 з error|«Description is required»; issue не створено|AC-01.3|
|TR-09|S-02|Member/Lead|клік по Title рядка|rowId дійсний|S-03|повні деталі issue|AC-02.3|
|TR-10|S-03|Lead|Apply Assignee|вибір зроблено|S-03 (оновлений)|Assignee оновлено|US-03 п.3; D-04/06|
|TR-11|S-03|Lead|Apply Priority|вибір зроблено|S-03 (оновлений)|Priority оновлено|AC-04.2; D-06|
|TR-12|S-03|current assignee|Apply Status (Open → In Progress)|current status = Open|S-03 (In Progress)|Status оновлено|BR-08.1; AC-07.4|
|TR-13|S-03|current assignee|Apply Status (In Progress → Resolved)|current status = In Progress|S-03 (Resolved)|Status оновлено|BR-08.1|
|TR-14|S-03|current assignee|Apply Status (Resolved → In Progress)|current status = Resolved|S-03 (In Progress)|Status оновлено|BR-08.1|
|TR-15|S-03|current assignee|Apply Status (Resolved → Closed)|current status = Resolved|S-03 (Closed)|Status оновлено|BR-08.1|
|TR-16|S-03|Member/Lead|Add Comment (valid)|text ≠ ∅|S-03 (саме поле + saved entry)|comment додано|AC-06.2..AC-06.4|
|TR-17|S-03|Member/Lead|Add Comment (empty)|text = ∅|S-03 з error|validation; saved entry не додано|AC-06.1|
|TR-18|S-03|Member/Lead|Add Comment (server error)|save failed|S-03 з error-banner|помилка; saved entry не додано|AC-06.5|
|TR-19|S-03|Member/Lead|Return to Issues List|немає|попередній стан S-02-A/B|контекст збережено|D-07|

**Недопустимі дії не створюють переходів:**
- Member non-assignee клікає Apply Status — control disabled, перехід не стартує.
- Member клікає Apply Priority — control disabled.
- Будь-хто для Closed issue клікає Apply Status — доступних переходів немає.
- Transition Open → Resolved (пропускаючи In Progress) — не існує.
- Transition Closed → будь-що — не існує.

## User flows (текстом)

**F-01 Основний сценарій створення:**
S-02-A (старт демо; S-01 лише межа) → клік Create Issue → M-01 → ввести Title+Description → Create → S-03 нової issue (Open, Not Set, Unassigned) → Return → S-02-A (нова issue у списку).

**F-02 Перегляд важливих:**
S-02-A → клік вкладки Important → S-02-B (ISS-001, 002, 003, 007 за baseline даними) → клік по Title → S-03 → Return → S-02-B (повернулись на Important, не на All).

**F-03 Призначення Lead'ом:**
S-02-A → клік по Title ISS-005 (Unassigned) → S-03 → Lead обирає Member A у dropdown Assignee → Apply → S-03 оновлений.

**F-04 Зміна priority Lead'ом:**
S-03 (будь-яка issue) → Lead обирає High у Priority → Apply → S-03 оновлений. (Якщо issue була в All з Normal і тепер High — у S-02-B вона з'явиться.)

**F-05 Валідна зміна статусу:**
Member B як assignee ISS-002 (In Progress, High) → S-03 → Status dropdown (options: Resolved) → Resolved → Apply → S-03 (Resolved; ISS-002 лишається в Important за BR-09.1). Окремо: Member A як assignee ISS-003 (Resolved, High) → Status → Closed → Apply → S-03 (Closed) → Return → S-02-B: ISS-003 зникає [M §20 «Сценарій переходу»].

**F-05a Повернення Resolved у роботу:**
Member A як assignee ISS-003 (Resolved) → S-03 → Status dropdown (options: In Progress, Closed) → In Progress → Apply → S-03 (In Progress). ISS-003 лишається в Important (High, не Closed) [BR-08.1; TR-14].

**F-06 Заборонена зміна статусу (Member non-assignee):**
Member A відкриває ISS-002 (assignee = Member B) → S-03 → Status dropdown і Apply Status **disabled** (видно поточний status, але змінити не можна); Assignee і Priority також disabled (Member). Ніякого переходу.

**F-07 Заборонена зміна статусу (Lead non-assignee):**
Lead відкриває ISS-003 (assignee = Member A, Resolved) → S-03 → Assignee enabled (Lead може перепризначити), Priority enabled, **Status disabled** (бо Lead не є assignee цієї issue) [AC-07.4]. Критичний приклад; збігається з canonical example у 05.

**F-08 Comment success:**
S-03 → ввести «Added details about reproduction» → Add Comment → saved entry з author/time відображається під input.

**F-09 Comment validation:**
S-03 → порожнє поле → Add Comment → «Enter a comment before adding.» під полем (UX copy, див. 08 UX-04); saved entry не додано.

**F-10 Comment server error:**
S-03 → ввести коментар → Add Comment → error-banner «Couldn't save comment. Try again.» (UX copy, див. 08 UX-04); saved entry не додано.

**F-11 Empty state:**
Застосунок з нульовими даними → S-02-C «No issues yet» → Create Issue → M-01 → valid → S-03 нової issue → Return → S-02-A з однією issue.

**F-12 Create validation і Cancel:**
S-02-A → Create Issue → M-01 → Create з порожнім Title → «Title is required», issue не створено (TR-07); Create з порожнім Description → «Description is required» (TR-08); Cancel → S-02-A, кількість issues не змінилась (TR-05).

**F-13 Issue без assignee:**
Будь-хто відкриває ISS-006 (Open, Not Set, Unassigned) → S-03 → Status disabled для всіх, бо assignee відсутній [M §10 «Що означає enabled»]; Lead бачить enabled Assignee і Priority.

## 3 приклади того, що НЕ слід додавати

1. **Search / Filter / Sort над списком** — немає в S1, не входить у MVP, типово для issue trackers але тут заборонено.
2. **Row-selection checkbox / Bulk Delete** — BR-10 забороняє delete взагалі; bulk-дії поза scope.
3. **Reviewer role або окрема дія «Approve» для переходу Resolved → Closed** — S1 не вводить таку роль; перехід виконує current assignee.

## Unresolved в плані

Єдиний список Q (див. 00 і 01): Q-01 (представлення Not Set — не впливає на UI), Q-02 (редагування Title/Description — припущення «не можна»), Q-03 (Important: AC-08 + BR-09.1), Q-04 (Release scope §8). Блокувальних питань немає. Питання «хто створює issue» закрито джерелом (BR-02).

## Що план ще не покриває (навмисно)

- Візуальне оформлення (кольори, типографіка) — low-fi grayscale.
- Пагінацію / lazy load — поза scope.
- Пошук / фільтр — поза scope.
- Експорт — поза scope.
- Реальний API / збереження — поза макетом.

## Історія версій

|Версія|Дата|Зміни|
|---|---|---|
|v1.0|08.11.2026|Початкова редакція.|
|v1.1|12.12.2026|Переходи перейменовано на TR-xx; прибрано C-00 «Continue» зі S-01 (див. 04 DEF-04, DEF-06).|
|v1.2|12.12.2026|Додано колонки Тип / Exit / Source у Screen Inventory і рядок Exit для кожного екрана (M §7); виправлено F-05/F-06/F-07 під baseline-дані (ISS-002 assignee = Member B); додано F-05a (Resolved → In Progress), F-12 (validation + Cancel), F-13 (issue без assignee); у F-09/F-10 — UX copy з макета (08 UX-04). Див. 04 DEF-08, DEF-09, DEF-10.|
