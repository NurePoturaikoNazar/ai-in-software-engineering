# 04 Plan Review v1.2 — G4 / контроль B

Проєкт: Mini Issue Tracker. Дата: 08.11.2026; редакції v1.1 і v1.2: 12.12.2026. Автор звірки: Потурайко Назар (з AI-асистентом, див. 09). Рецензент контролю B: Невмовенко Всеволод. Метод: звірка документів 00–03, 05 із SD_Spec.docx (§0–§8) і методичкою M (§4–§12, §20). Статус: **PLAN READY — APPROVED рецензентом 12.12.2026.**

Перевірено: `00_Decision_Log_v1.0.md`, `01_Input_Pack_v1.0.md`, `02_Screen_Map_v1.0.md`, `03_Screen_Contracts_v1.0.md`, `05_Figma_Brief_v1.0.md`. Перший прохід — версії v1.0 (DEF-01…DEF-06, виправлено у v1.1); другий прохід — версії v1.1 (DEF-07…DEF-14, виправлено у v1.2).

> **Обмеження перевірки.** AI-звірка в тому самому процесі, що й виправлення, не є незалежною [M §11]. Тому рецензент-людина (другий учасник бригади) окремо перевірив матриці прав і переходів та граничні сценарії ISS-003, ISS-004, ISS-006 і F-07 (Lead non-assignee) за відкритою S1.

## Вихід 1 — Coverage Matrix для всіх 33 AC

COVERED означає, що вимога описана планом; це не доказ виконання дизайну.

|AC / пункт|Статус|Доказ у плані|UIR|Тест|
|---|---|---|---|---|
|AC-01.1|COVERED|M-01; C-05, C-06|UIR-001|TC-01|
|AC-01.2|COVERED|M-01 / missing-title; C-05 + error|UIR-002|TC-02|
|AC-01.3|COVERED|M-01 / missing-description; C-06 + error|UIR-003|TC-02|
|AC-01.4|COVERED|S-03 / new issue; header + метадані|UIR-004|TC-01|
|AC-01.5|COVERED|S-03 / new issue; Priority = Not Set|UIR-005|TC-01|
|AC-02.1|COVERED|S-02-A; C-04 rows|UIR-006|TC-11|
|AC-02.2|COVERED|S-02-A, S-02-B; C-04 поля рядка|UIR-007|TC-11|
|AC-02.3|COVERED|S-02 → S-03 (TR-09); C-04 Title|UIR-008|TC-09|
|AC-02.4|COVERED|S-03; усі поля деталей|UIR-009|TC-11|
|AC-02.5|COVERED|S-02-C; empty-state текст|UIR-010|TC-11|
|US-03, AC, пункт 1|COVERED|S-03; C-09 single-select|UIR-011|TC-03|
|US-03, AC, пункт 2|COVERED|S-03; C-09 options = члени команди|UIR-012|TC-03|
|US-03, AC, пункт 3|COVERED|S-03; C-09/C-10 enabled лише Lead|UIR-013|TC-03|
|US-03, AC, пункт 4|COVERED|S-03; Assignee display|UIR-014|TC-03|
|AC-04.1|COVERED|S-03; C-11 options Low/Normal/High/Critical|UIR-015|TC-04|
|AC-04.2|COVERED|S-03; C-11/C-12 enabled лише Lead|UIR-016|TC-04|
|AC-05.1|COVERED|S-02, S-03; Status у рядку й у деталях|UIR-017|TC-11|
|AC-05.2|COVERED|S-03; Status display|UIR-018|TC-11|
|AC-05.3|COVERED|S-02; Status у рядку|UIR-019|TC-11|
|AC-06.1|COVERED|S-03 / comment validation; C-15, C-16 + error|UIR-020|TC-07|
|AC-06.2|COVERED|S-03 / comment saved; список saved entries|UIR-021|TC-07|
|AC-06.3|COVERED|S-03 / comment saved; author у saved entry|UIR-022|TC-07|
|AC-06.4|COVERED|S-03 / comment saved; час у saved entry|UIR-023|TC-07|
|AC-06.5|COVERED|S-03 / comment failure; error-banner, entry не додано|UIR-024|TC-07|
|AC-07.1|COVERED|S-03 / new issue; Status = Open|UIR-025|TC-01|
|AC-07.2|COVERED|S-03; REF-01; C-13 options; перелік 4 статусів|UIR-026|TC-05|
|AC-07.3|COVERED|S-03 після Apply; C-14; оновлений Status|UIR-027|TC-05|
|AC-07.4|COVERED|S-03; REF-01; C-13/C-14 disabled для non-assignee (Member і Lead)|UIR-028|TC-05, TC-06|
|AC-07.5|COVERED|S-03; C-13 options лише дозволені переходи|UIR-029|TC-05|
|AC-08.1|COVERED|S-02-B; ISS-001, ISS-002, ISS-003, ISS-007 видимі|UIR-030|TC-08|
|AC-08.2|COVERED|S-02-B; Critical (ISS-001, ISS-007) включено|UIR-031|TC-08|
|AC-08.3|COVERED|S-02-B; Low/Normal (ISS-005, ISS-008) виключено|UIR-032|TC-08|
|AC-08.4|COVERED|S-02-B; Closed (ISS-004) виключено|UIR-033|TC-08|

**Разом:** 33/33 COVERED. 0 MISSING. 0 AMBIGUOUS.

## Вихід 2 — Defect Log

### Прохід 1: знайдено в v1.0, виправлено у v1.1

|DEF-ID|Severity|Source|Де|Проблема|Виправлення у v1.1|Статус|
|---|---|---|---|---|---|---|
|DEF-01|Major|S1 §6, §8|01, розділ NFR; 03, traceability|Нумерація й зміст NFR не відповідали S1; був вигаданий NFR-05.|Розділ NFR замінено на NFR-01…NFR-04 зі S1; NFR-05 видалено в 01 і 03.|FIXED; повторно перевірено 12.12.2026 (Невмовенко В.)|
|DEF-02|Major|S1 §1 Open Questions; BR-02|00, 01, 02, 03, 04|Q-01 «хто створює issue» подано як відкрите питання/умовний блокер, хоча S1 відповідає.|Q-01 видалено; питання закрито джерелом; зірочки й «(підтвердити Q-01)» прибрано.|FIXED; повторно перевірено 12.12.2026 (Невмовенко В.)|
|DEF-03|Minor|методичка §6, B1|00, 01, 03|Суперечність статусів: шапка 00 «очікує погодження» при заповненій таблиці APPROVED; Q-05 названо блокером при затвердженому D-04; Q-03 дублював D-07; різна нумерація Q.|Єдиний список Q-01…Q-04; шапку 00 виправлено; додано історію версій.|FIXED; повторно перевірено 12.12.2026 (Невмовенко В.)|
|DEF-04|Minor|методичка §7, §21|02, 03|Колізія ID: T-xx означало і переходи, і тести.|Переходи — TR-xx, тести — TC-xx.|FIXED; повторно перевірено 12.12.2026 (Невмовенко В.)|
|DEF-05|Minor|методичка §9|03|У traceability не було UIR-ID; AC-02.x/05.x помилково вказували на тест Important.|Додано UIR-001…UIR-038; додано TC-11 View; мапінг виправлено.|FIXED; повторно перевірено 12.12.2026 (Невмовенко В.)|
|DEF-06|Minor|D-02; brief|02, 03|У S-01 була кнопка-контрол C-00 «Continue» при забороні контролів у S-01.|C-00 і відповідні переходи видалено; старт демо — зі S-02-A.|FIXED; повторно перевірено 12.12.2026 (Невмовенко В.)|

### Прохід 2: знайдено в v1.1, виправлено у v1.2

|DEF-ID|Severity|Source|Де|Проблема|Виправлення у v1.2|Статус|
|---|---|---|---|---|---|---|
|DEF-07|Major|M §4 («BR-06 стосується priority, а не assignee»); S1 §1 Open Questions; US-03|03, Permission Matrix|Право Assign / reassign посилалось на BR-06.|Source замінено на §1 Open Questions + US-03, AC, пункт 3 + D-04; додано примітку.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|
|DEF-08|Major|M §20 baseline data; 05 sample data|02 F-05/F-06/F-07; 07 Flow 6, мінітест 3|ISS-002 у сценаріях мав assignee Member A, хоча за baseline — Member B; сценарій прав був би перевірений на неправильних даних.|F-05: Member B для ISS-002; F-06: Member A як non-assignee ISS-002; F-07: Lead + ISS-003 (canonical example 05); 07 виправлено.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|
|DEF-09|Minor|M §7 (поле Exit)|02, Screen Inventory і опис екранів|Не було колонки/рядка Exit і явного типу поверхні (screen/state/modal/annotation).|Додано Тип, Exit, Source у Inventory і рядок Exit для кожного екрана.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|
|DEF-10|Minor|M §7 (сценарій «повернення Resolved у роботу»)|02, User flows|Для TR-14 не було user flow; не було flow для Create validation/Cancel та issue без assignee.|Додано F-05a, F-12, F-13.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|
|DEF-11|Minor|M §9 п.2–3|03, S-02/M-01/S-03|Controls перелічено одним рядком без label/type/enabled/trigger/результату/source; не було таблиць visible data з виглядом відсутнього значення.|Додано таблиці Visible data і Controls (C-01…C-17); відокремлено користувацькі й автоматичні поля Create; додано TC-12.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|
|DEF-12|Minor|M §6 контрольне повідомлення|01|Не було окремої секції APPROVED design decisions поряд із SOURCE.|Додано секцію D-01…D-08.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|
|DEF-13|Minor|M §5 (Source Check)|01|Source Check містив лише незаповнений чекліст; не було мапінгу US → AC → місце у Pack і excluded з причиною; контроль A не підписано.|Додано таблиці, заповнено чекліст і результат контролю A.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|
|DEF-14|Minor|M Додаток A; §12|05|Не було правила «не дублювати editable і read-only значення»; не вказано варіанти assignee; у заголовку немає статусу approved.|Додано відповідні речення і статус.|FIXED; перевірено 12.12.2026 (Невмовенко В.)|

Дефекти шаблонів 06–08 і відсутність 09 обліковано в `08_Defect_Change_Log_v1.0.md` (DEF-D15…DEF-D17), бо вони не є частиною плану G4.

**UX-пропозиції (не блокують):**

|UX-ID|Severity|Location|Опис|Рішення|
|---|---|---|---|---|
|UX-01|Minor|M-01, S-03|Із текстів помилок SOURCE лише «Title is required»; решта — робоча UX copy.|ПРИЙНЯТО: додано розділ «UX copy» у 03.|
|UX-02|Minor|S-02-B|Немає окремого empty-стану «No important issues right now».|REJECTED для MVP (Невмовенко В., 12.12.2026; див. 00): нове UX-рішення без D-ID; до brief не додано.|
|UX-03|Trivial|S-03 comments|Порядок saved entries (newest first/last) не визначено.|DEFERRED (Невмовенко В., 12.12.2026; див. 00): для low-fi достатньо одного порядку.|

## Вихід 3 — Q-ID, що блокують генерацію

|Q-ID|Блокує F1?|Пояснення|
|---|---|---|
|Q-01 (Not Set storage)|Ні|Backend, не UI.|
|Q-02 (редагування Title/Description)|Ні|Припущення «не можна»; контролів немає.|
|Q-03 (Important: AC-08 + BR-09.1)|Ні|Прийнято сукупне правило.|
|Q-04 (Release scope §8)|Ні|Діє §8.|

Блокерів немає.

## Вихід 4 — Вердикт

**PLAN READY.** Рекомендацію AI-звірки прийнято рецензентом-людиною (Невмовенко Всеволод, 12.12.2026).

Умови READY, що виконано:
- 33/33 AC COVERED; джерельні ID реальні.
- Permission matrix узгоджена з AC-07.4 (Lead non-assignee не змінює status).
- 4 переходи узгоджено з BR-08.1; Closed не має вихідних переходів.
- Not Set ≠ Normal; Resolved залишається в Important.
- Немає US-10/US-11, ролі Reviewer, delete/attachments/search/bulk.
- Create містить лише Title/Description; S-01 без контролів.

Рецензент підтвердив: кількість AC (33), Release Scope (§8) і відсутність суперечностей між AC та D-01…D-08. Після цього 01, 02, 03 і 05 зафіксовано як v1.2 APPROVED і передаються до F1 [M §11].

## Критичні перевірки (рецензент підтверджує окремо)

- [x] Team Lead non-assignee НЕ може змінити status (F-07, Permission Matrix).
- [x] У Create лише Title/Description.
- [x] Important включає High/Critical Resolved (ISS-003, ISS-007).
- [x] Closed не має вихідних переходів і не блокує comments/priority.
- [x] Усі source ID реальні; для US-03 немає локальних AC-ID.
- [x] HTTPS/backup не перетворено на екрани.
- [x] Немає ролі Reviewer, Approve-кнопки, окремого Changelog.

## Reviewer записи

|Поле|Значення|
|---|---|
|Reviewer|Невмовенко Всеволод|
|Date|12.12.2026|
|Version reviewed|00, 01, 02, 03, 05 — v1.2|
|Як перевірено|Звірка матриць прав і переходів із S1 (BR-08.1, AC-07.4, US-03); ручне проходження граничних сценаріїв ISS-003 (High+Resolved → Important), ISS-004 (Critical+Closed → не Important), ISS-006 (Not Set, без assignee), F-07 (Lead non-assignee → status disabled); перевірка, що Create має лише Title/Description.|
|Accepted decisions|D-01…D-08 (D-04 підтверджено окремо); DEF-01…DEF-14 FIXED; UX-01 прийнято; UX-02 відхилено; UX-03 відкладено.|
|Open blockers|немає|
|Verdict|PLAN READY — передати 05_Figma_Brief v1.2 у F1|
|Signature|Невмовенко Всеволод, 12.12.2026|

## Історія версій

|Версія|Дата|Зміни|
|---|---|---|
|v1.0|08.11.2026|Перша рецензія плану: coverage 33/33, вердикт.|
|v1.1|12.12.2026|Прохід 1: DEF-01…DEF-06.|
|v1.2|12.12.2026|Прохід 2: DEF-07…DEF-14; рішення по UX-02/UX-03; підпис рецензента.|
