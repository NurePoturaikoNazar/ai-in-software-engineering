# 08 Review / Defect / Change Log v1.3

Проєкт: Mini Issue Tracker. Бригада ПЗПІ-23-8: Потурайко Назар, Невмовенко Всеволод. Дата поточної редакції: 12.12.2026. Автор журналу: Потурайко Назар; перевірив Невмовенко Всеволод. Роботу в Figma (F1, F2, P1) виконував Невмовенко В., перевіряв її Потурайко Н.; текстові документи писав Потурайко Н., перевіряв Невмовенко В. Відомості про використання AI-інструментів — у `09_AI_Interaction_Log.md`.

> Файл поєднує журнал перевірок (хто, який документ, як, результат), Defect Log (що знайдено) і Change Log (хто й як виправив, доказ) [M §22, Додаток B3].

## Класифікація

- **DEF** — невідповідність вимозі зі специфікації або погодженому brief. Виправлення обов'язкове.
- **DEF-D** — дефект документації процесу (шаблони, журнали), не продуктової логіки.
- **UX** — рекомендація покращення, не формальний дефект. Може бути відхилена.
- **Q** — неузгоджене питання, потребує рішення людини.

**Severity (для DEF):** Critical — порушено права або переходи; Major — помилка, що впливає на перевірку AC; Minor — локальна помилка без сумніву щодо відповідності; Trivial — косметика.

## 1. Перевірки по етапах

|CHK-ID|Етап / контроль|Документ|Хто перевіряв|Як перевіряли|Результат|Знайдені проблеми|Доказ|
|---|---|---|---|---|---|---|---|
|CHK-G1-1|G1 / A, прохід 1|01 v1.0|Потурайко Н.|AI-звірка 01 із S1 §1/§3/§5/§6/§8 + ручний перегляд|33 AC на місці; знайдено неточності NFR і хибне відкрите питання|DEF-01, DEF-02|04, прохід 1|
|CHK-G1-2|G1 / A, прохід 2|01 v1.1|Потурайко Н.|Повторна звірка з S1 і з вимогами M §5–§6 до структури Pack|8 US, 33 AC, втрат немає; бракувало секції APPROVED і повного Source Check|DEF-12, DEF-13|01 «Source Check» — PASS, 12.12.2026|
|CHK-G2|G2|02 v1.1|Потурайко Н. (з AI), рецензент Невмовенко В.|Звірка 02 із M §7–§8 (поля Screen/State, сценарії) і baseline-даними M §20|4 продуктові поверхні, 6 canonical frames; знайдено помилки даних у flows і пропуски Exit/сценаріїв|DEF-04, DEF-06, DEF-08, DEF-09, DEF-10|02 v1.2|
|CHK-G3|G3|03 v1.1|Потурайко Н. (з AI), рецензент Невмовенко В.|Звірка 03 із M §9–§10 (permission matrix, transition matrix, predicate, traceability)|Матриці відповідають M §10; знайдено хибне джерело Assign і неповні описи controls|DEF-05, DEF-07, DEF-11|03 v1.2|
|CHK-G4|G4 / B|00–03, 05 v1.2|Невмовенко В.|Ручна перевірка матриць і граничних сценаріїв ISS-003/004/006, F-07 за відкритою S1|PLAN READY; блокерів немає|— (DEF-01…DEF-14 закриті)|04 «Reviewer записи»|
|CHK-G5|G5 / C|05 v1.2|Невмовенко В. (оператор Figma, перед F1)|Відкрито .md у редакторі: повний текст, немає незаповнених дужок, рівно 4 статуси, predicate незмінний, ролі збережені [M §12]|Ready для F1|DEF-14|05 v1.2|
|CHK-DOC|Звірка комплекту з M §22|06, 07, 08, 09|Потурайко Н. (з AI)|Порівняння комплекту з обов'язковим переліком M §22|Знайдено помилки в шаблонах, вигадані записи і відсутній 09|DEF-D15, DEF-D16, DEF-D17|цей файл; 06, 07, 09|
|CHK-F1-0|F1, спроба 1|Figma-файл; 05|Невмовенко В. (оператор F1)|Запуск launcher F1 з вкладеним 05|**BLOCKED**: файл відкрито без права редагування, Agent нічого не створив|DEF-D18, DEF-D19|звіт Agent (09, AI-09)|
|CHK-F1|F1 — ручний огляд після генерації|Figma Wireframes_v1 (файл SleuYFDJYmePCCur8SAl2H, 12.12.2026)|Потурайко Н. (огляд у Figma і за скриншотами, з AI — 09 AI-09b)|Огляд скриншотів A і B за таблицею M §14 і чеклістом 05|6 canonical frames + REF-01 + Local components створено; критичних дефектів прав/переходів немає; знайдено 1 Minor і 1 UX|DEF-F01, UX-04; не видно нижньої частини REF-01|`evidence/F1_v1_screens_A.png`, `evidence/F1_v1_REF-01_B.png`; розділ «Ручний огляд F1» нижче|
|CHK-F2|F2 — точкова корекція|Figma Wireframes_v2 (REF-01, Local components)|Потурайко Н. (звірка Change Report зі скриншотами, з AI — 09 AI-10b)|Кожен CHANGE-ID зіставлено з видимим шаром; канонічні frames порівняно з v1|Change Report: DEF-F01.1–F01.4. На скриншоті видно Dropdown Open variant (Low/Normal/High/Critical) у Local components; S-01…S-03 без змін. Блок REF-01 «Dropdown options» (node 2007:151) на скриншоті не потрапив|DEF-F01 — FIXED, підтверджено повним скриншотом REF-01|`evidence/F2_v2_overview.png`, `evidence/F2_v2_REF-01_full.webp`|
|CHK-P1-STATES|P1 — підготовка демонстраційних станів|Figma, секція «P1 states» (node 2009:171), 13 frames|Потурайко Н. (огляд frames у Figma, з AI — 09 AI-12b)|Відкрито кожен ключовий frame за node-id і звірено з 03/05: дані, enabled/disabled, тексти помилок|OK: ISS-009 new — Open/Not Set/Unassigned, усі controls disabled для Member A (без assignee status не змінюється); after-create — 9 рядків; one-issue — лише ISS-009; Member A view — Assignee/Priority disabled, Status enabled (Closed обрано); Closed — усі status-controls disabled; after-close — лише 001/002/007; comment-validation/failure — Member A view, failure без saved entry; M-01 missing-Description — «Description is required». Канонічні frames не змінено.|Невідповідність у плані з'єднань: P-16 стартував із Lead-кадру S-03, а comment-кадри — Member A view. Виправлено в плані з'єднань до налаштування (07, P-16 від «P1 / S-03 ISS-003 Member A»).|Figma node 2009:171…2009:683|
|CHK-P1|P1 — connections і Present|Prototype Flow 1–3; 07|Потурайко Н. (Present, з AI — 09 AI-13); налаштовував Невмовенко В.|Кожен P-01…P-19b пройдено у Present; додатково клік поза hotspots на кожному списку|21/21 запланованих connections — PASS. Знайдено зайву interaction на S-02-A і hotspot не на Title|DEF-P01, DEF-P02|07 «Протокол connections»|
|CHK-P1-RETEST|P1 — повторна перевірка після виправлень|Prototype Flow 1|Потурайко Н. (Present; з AI — 09 AI-15)|Клік поза кнопками на S-02-A; Create → Cancel; Title ISS-003 на All і Important; Return|S-02-A — PASS. S-02-B: у Present бригади — PASS; у перевірці AI за посиланням для перегляду hotspot ще був на ID|DEF-P01, DEF-P02 — FIXED|07 «Повторна перевірка»|
|CHK-G6|G6 / D|06|Потурайко Н. (з AI — 09 AI-11); контроль D — Потурайко Н., Невмовенко В.|Промпт M §19 + Screenshot A/B + Present; кожен AC/BR/D звірено з видимим доказом|UI coverage complete; AC-02.3 у прототипі PARTIAL (після виправлення DEF-P01/P02 — PASS, CHK-P1-RETEST); NFR і persistence — IMPL|DEF-P01, DEF-P02, UX-05, UX-06|06|
|CHK-MINI|Мінітест з одногрупником|Prototype Flow 1; 07|Учасник — Кравченко Олександр (ПЗПІ-23-8); проводила бригада|3 завдання без підказок у Present [M §21]|Усі 3 завдання виконано; одне вагання — не одразу знайшов перехід до деталей ISS-003|UX-07|07 «Мінітест»|

## 2. Дефекти та зміни

|ID / клас|Severity|Етап виявлення|Де|Source|Опис проблеми|Хто виправляв|Як виправляв|Доказ виправлення|Статус|Повторна перевірка|
|---|---|---|---|---|---|---|---|---|---|---|
|DEF-01|Major|G1 / A, прохід 1|01 NFR; 03 traceability|S1 §6, §8|Нумерація й зміст NFR не відповідали S1; був вигаданий NFR-05.|Потурайко Н.|AI-асистент за списком зауважень; правку переглянуто вручну|01 «Relevant NFR»; 03 UIR-038|FIXED (v1.1)|Невмовенко В., 12.12.2026|
|DEF-02|Major|G1 / A, прохід 1|00, 01, 02, 03, 04|S1 §1 Open Questions; BR-02|«Хто створює issue» подано як відкрите питання, хоча S1 відповідає.|Потурайко Н.|AI-асистент; питання перенесено в «Закрито джерелом»|01 розділ Q|FIXED (v1.1)|Невмовенко В., 12.12.2026|
|DEF-03|Minor|G4, прохід 1|00, 01, 03|M §6, B1|Суперечливі статуси рішень і нумерація Q.|Потурайко Н.|AI-асистент; єдиний список Q-01…Q-04, історія версій|00 «Історія версій»|FIXED (v1.1)|Невмовенко В., 12.12.2026|
|DEF-04|Minor|G4, прохід 1|02, 03|M §7, §21|T-xx означало і переходи, і тести.|Потурайко Н.|Переходи — TR-xx, тести — TC-xx|02 Transition table; 03 Tests|FIXED (v1.1)|Невмовенко В., 12.12.2026|
|DEF-05|Minor|G4, прохід 1|03|M §9|Не було UIR-ID; AC-02.x/05.x вказували на тест Important.|Потурайко Н.|Додано UIR-001…038 і TC-11|03 Traceability|FIXED (v1.1)|Невмовенко В., 12.12.2026|
|DEF-06|Minor|G4, прохід 1|02, 03|D-02; brief|У S-01 була кнопка C-00 «Continue».|Потурайко Н.|C-00 і переходи видалено|02 S-01; 03 S-01|FIXED (v1.1)|Невмовенко В., 12.12.2026|
|DEF-07|Major|G4, прохід 2|03 Permission Matrix|M §4; S1 §1; US-03|Право Assign посилалось на BR-06 (це правило про priority).|Потурайко Н.|AI-асистент (Claude, див. 09); заміна source + примітка|03 Permission Matrix|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-08|Major|G4, прохід 2|02 F-05/06/07; 07 Flow 6, мінітест 3|M §20 baseline data|ISS-002 у сценаріях мав assignee Member A замість Member B.|Потурайко Н.|AI-асистент; сценарії переписано під baseline; F-07 переведено на ISS-003|02 User flows; 07|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-09|Minor|G4, прохід 2|02 Inventory|M §7|Не було Exit і типу поверхні.|Потурайко Н.|AI-асистент; додано колонки й рядки Exit|02 Screen Inventory|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-10|Minor|G4, прохід 2|02 User flows|M §7|Не було flow для Resolved → In Progress, Create validation/Cancel, issue без assignee.|Потурайко Н.|AI-асистент; додано F-05a, F-12, F-13|02 User flows|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-11|Minor|G4, прохід 2|03 S-02/M-01/S-03|M §9|Controls без label/type/enabled/trigger/результату; не було visible data з виглядом відсутнього значення.|Потурайко Н.|AI-асистент; таблиці C-01…C-17, TC-12|03 контракти екранів|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-12|Minor|G1 / A, прохід 2|01|M §6|Не було секції APPROVED design decisions.|Потурайко Н.|AI-асистент; додано секцію|01 «APPROVED design decisions»|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-13|Minor|G1 / A, прохід 2|01 Source Check|M §5|Source Check без мапінгу US → AC → місце, без excluded, не підписано.|Потурайко Н.|AI-асистент + підпис автора|01 «Source Check»|FIXED (v1.2)|Потурайко Н., 12.12.2026|
|DEF-14|Minor|G5 / C|05|M Додаток A, §12|Немає правила про дублювання editable/read-only, варіантів assignee, статусу approved.|Потурайко Н.|AI-асистент|05 S-03; заголовок|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-D15|Major|Звірка комплекту|06, 07 шаблони|M §20; S1 §6/§8|У 06: AC-08.1/08.2 описано з неправильними priority (ISS-001 як High); NFR-02/03/04 переплутано. У 07: Flow 6 «перепризначити на Member B» для issue, де вже Member B; мінітест 3 з неправильним assignee; P-01…P-08 заздалегідь позначено PASS до проходження.|Потурайко Н.|AI-асистент; виправлено дані; статуси скинуто до незаповнених; додано рядки BR/D у 06 і Flow 18 у 07|06 Частина A; 07 Flows і таблиця P|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-D16|Major|Звірка комплекту|08 (попередній шаблон)|M Додаток B3 («приклади, а не фактичний звіт»)|Журнал містив приклади з методички (Lead non-assignee enabled, priority Normal замість Not Set тощо) зі статусом FIXED, хоча Figma-макет ще не створено.|Потурайко Н.|Записи вилучено; журнал переписано за фактичними перевірками|цей файл, розділи 1–2|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-D17|Minor|Звірка комплекту|комплект|M §22 (AI interaction log)|Відсутній журнал AI-взаємодій 09, хоча 08 на нього посилався.|Потурайко Н.|Створено 09 за шаблоном B2|`09_AI_Interaction_Log.md`|FIXED (v1.2)|Невмовенко В., 12.12.2026|
|DEF-D18|Minor|F1, спроба 1|05 acceptance checklist|M §12 (brief self-contained)|Brief посилався на розділ Traceability, якого немає у вкладенні; Agent вказав, що не може перевірити покриття.|Потурайко Н.|AI-асистент (09, AI-09); посилання замінено самодостатнім критерієм|05 Acceptance checklist|FIXED|Невмовенко В., 12.12.2026|
|DEF-D19|Trivial|F1, спроба 1|05 заголовок|M §12|Заголовок «v1.2» не збігався з назвою файла `…_v1.0.md`.|Потурайко Н.|Заголовок: «v1.0 (revision 1.2)»|05 рядок 1|FIXED|Невмовенко В., 12.12.2026|
|DEF-F01|Minor|F1, ручний огляд|S-03 C-09/C-11/C-13; REF-01|AC-04.1; US-03, AC, пункт 2; AC-07.5; 05 S-03|Не видно переліку options: Priority (Low/Normal/High/Critical, без Not Set), Assignee (Member A, Member B, Lead), Status для Resolved (In Progress, Closed). AC-04.1 і US-03 п.2 за макетом лише PARTIAL.|Figma Agent (F2), запустив Невмовенко В.|Точковий F2-запит (09 AI-10): блок «Dropdown options» у REF-01 з трьома відкритими dropdown + Open variant компонента Dropdown|REF-01 node 2007:151 (Priority 2007:158, Assignee 2007:175, Status 2007:192); Dropdown 2002:73; `evidence/F2_v2_overview.png` (видно Open variant)|FIXED; блок «Dropdown options» видно на `evidence/F2_v2_REF-01_full.webp`: Priority — Low/Normal/High/Critical + «Not Set = absence of priority, display only»; Assignee — Member A/Member B/Lead, single select; Status (ISS-003 Resolved, Member A) — In Progress/Closed|Потурайко Н., 12.12.2026 — канонічні frames не змінились|
|DEF-P01|Major|P1 / G6|Prototype S-02-A (2002:4)|M §17; 03 TR-04, TR-09|Клік поза кнопками на S-02-A (Title, Status, порожнє місце) відкриває M-01 через Navigate; з неї Cancel не повертає до списку.|Невмовенко В.|Вручну у Figma → Prototype: видалено interaction з frame/фонового шару, P-01 лишився лише на Create Issue|07 «Повторна перевірка»; Present|FIXED|Потурайко Н., 12.12.2026 — PASS|
|DEF-P02|Minor|P1 / G6|Prototype S-02-A/B, рядок ISS-003|03 C-04; AC-02.3|Hotspot P-10/P-12 на комірці ID, а за контрактом клікабельний Title.|Невмовенко В.|Вручну: hotspot перенесено на текст Title (S-02-A, S-02-B)|07 «Повторна перевірка»|FIXED|Потурайко Н., 12.12.2026 — S-02-A PASS; S-02-B PASS у Present бригади (у перевірці AI за посиланням для перегляду hotspot ще на ID)|

### Ручний огляд F1 (M §14) — Wireframes_v1, 12.12.2026

|Перевірка (M §14 / 05)|Що видно на скриншотах|Результат|
|---|---|---|
|Структура: S-01, S-02-A/B/C, M-01, S-03 + REF-01 поза ними; немає окремих сторінок Assign/Priority/Status|Усі 6 frames і окремий frame REF-01 «Review only»; Local components окремо|OK|
|S-01 без контролів|Лише назва і «Authentication entry — mechanism TBD»|OK|
|S-02-A: 8 рядків, дані як baseline; «Not Set», «Unassigned»|ISS-001…ISS-008 збігаються з 05; ISS-006 Not Set/Unassigned|OK|
|S-02-B: лише 001, 002, 003, 007|Так; ISS-004 (Closed), 005, 006, 008 відсутні|OK|
|S-02-C: «No issues yet» + tabs + Create Issue|Так|OK|
|Декор: page icon placeholder, row checkboxes, Delete/Search/Sort|Відсутні|OK|
|M-01: лише Title*/Description*, Create primary, Cancel secondary|Так|OK|
|M-01 validation: missing-Title, missing-Description|REF-01 «Create Issue states»: «Title is required», «Description is required»; issue не створюється|OK|
|S-03 поля AC-02.4|ID, Title, Description, Author, Created at, Assignee, Priority, Status — усі є|OK|
|Права: Lead + ISS-003 → Assignee/Priority enabled, Status disabled|S-03: Status dropdown і Apply сірі (disabled); REF-01 Permission matrix 4 контексти коректні (Lead non-assignee: Status Disabled)|OK|
|4 статуси і дозволені переходи; Closed без переходів; без assignee — ніхто|REF-01 Status transition matrix: ISS-001 Open→In Progress; ISS-002 In Progress→Resolved; ISS-003 Resolved→In Progress/Closed; ISS-004 Closed→None; ISS-005 Unassigned→None|OK|
|Options dropdown: Priority = Low/Normal/High/Critical (без Not Set); Assignee = члени команди|Dropdown показано лише закритими; списків options не видно ні в S-03, ні в REF-01|**DEF-F01**|
|Comments: ready / validation / saved (author+time) / failure без saved entry|REF-01 «Comment states»: усі 4; у failure entry не додано|OK; тексти помилок відрізняються від 03 → **UX-04**|
|Службовий текст поза продуктовими frames|Матриці лише в REF-01|OK|
|Компоненти Button, Tab, Field, Badge, Row, Dropdown|Є у «Local components» (включно з disabled і error варіантами)|OK (редагованість шарів підтверджує оператор у Figma)|
|REF-01 «Prepared outcomes on S-03»|На v1 видно лише верх. Повний скриншот v2: New issue ISS-009 — Open, Not Set, Unassigned, author Member A (current user), Created at generated; Apply outcomes: Assignee Member A → Member B (Lead), Priority High → Critical (Lead), Status Resolved → Closed (Member A, assignee); кожен Apply змінює лише своє поле|OK (перевірено на `evidence/F2_v2_REF-01_full.webp`)|

Зауваження Agent «Traceability section not included» — не дефект: traceability навмисно зберігається в 03 поза Figma (див. DEF-D18).

### UX-пропозиції

|ID|Severity|Етап|Де|Опис|Рішення|Хто вирішив|
|---|---|---|---|---|---|---|
|UX-01|Minor|G4|03 UX copy|Лише «Title is required» є SOURCE; решта — робоча UX copy.|ACCEPTED: розділ «UX copy» у 03.|Невмовенко В.|
|UX-02|Minor|G4|S-02-B|Окремий empty-стан «No important issues».|REJECTED для MVP (нове рішення без D-ID).|Невмовенко В.|
|UX-03|Trivial|G4|S-03 comments|Порядок saved comments не визначено.|DEFERRED.|Невмовенко В.|
|UX-04|Trivial|F1 огляд|REF-01 Comment states|Тексти в макеті («Enter a comment before adding.», «Couldn't save comment. Try again.») відрізняються від робочої UX copy у 03 («Comment text is required», «Failed to save comment»). Це PROPOSED copy, не SOURCE.|ACCEPTED: 03 оновлено під тексти макета (дружніші формулювання); макет не змінюється.|Потурайко Н., 12.12.2026|
|UX-05|Minor|G6|S-02 rows|Title підкреслено як посилання, але клікабельна комірка ID.|ACCEPTED: виправлено разом із DEF-P02.|Потурайко Н., 12.12.2026|
|UX-06|Trivial|G6|S-03 Status disabled|Немає пояснення, чому status недоступний для non-assignee.|DEFERRED: нова UX copy поза погодженим brief.|Потурайко Н., 12.12.2026|
|UX-07|Minor|Мінітест|S-02 rows, Title як посилання|Учасник не одразу зрозумів, як перейти до деталей ISS-003. Підкреслений Title — єдина ознака посилання; станів hover/cursor у low-fi прототипі немає.|DEFERRED: hover-стани і клікабельний рядок — рішення для high-fidelity / реалізації; для MVP-макета достатньо підкресленого Title (C-04).|Потурайко Н., Невмовенко В., 12.12.2026|

### Типові помилки макета — перевірені контрольні випадки

|Випадок|Source / місце|Спостереження у фінальній версії|Статус|
|---|---|---|---|
|Page icon placeholder біля «Issues List»|05 exclusions; S-02-A/B/C|Декоративного квадрата немає|PASS|
|Enabled Status для Lead non-assignee|AC-07.4; S-03 ISS-003|Status і Apply disabled; у Present клік нічого не змінює|PASS|
|High + Resolved (ISS-003) виключено з Important|AC-08.1; BR-09.1; S-02-B|ISS-001/002/003/007 присутні|PASS|
|Closed (ISS-004) у Important|AC-08.4; S-02-B|ISS-004 відсутня|PASS|
|Not Set як option priority або підміна на Normal|BR-04/05; D-03; ISS-006|ISS-006 — «Not Set»; у меню лише Low/Normal/High/Critical|PASS|
|Немає empty-comment validation|AC-06.1; P1 comment-validation|«Enter a comment before adding.»; нового entry немає|PASS|
|Saved entry після save failure|AC-06.5; P1 comment-failure|Помилка показана, нового entry немає|PASS|
|Priority/Status у формі Create|AC-01.1; M-01|Лише Title і Description|PASS|

## 3. Невиправлені / непідтверджувані макетом вимоги

|ID|Чому не виправлено|Що натомість зроблено|
|---|---|---|
|NFR-01 response time < 1 s|Статичним макетом не доводиться.|NOT VERIFIABLE у 03 (UIR-038); тест під час реалізації.|
|NFR-02 authentication|Механізм не проєктується (D-02).|S-01 — лише межа; IMPL.|
|NFR-03 HTTPS|Технічна вимога, не екран.|NOT VERIFIABLE; deployment test.|
|NFR-04 backup|Поза UI.|NOT VERIFIABLE; restore test.|
|AC-07.3, AC-06.2 persistence|Прототип не зберігає дані.|Симульовано prepared states у P1 (07, D-08).|
|Серверна авторизація (US-03 п.3, AC-04.2, AC-07.4)|Disabled control — лише візуальний доказ [M §10].|Позначено IMPL у 03.|

## 4. Що лишилось виконати

|Що|Хто|Статус|
|---|---|---|
|NFR-01…NFR-04, persistence, серверна авторизація й валідація|—|поза макетом, на етапі реалізації (06 «Завершення»)|

## 5. CHK-FINAL — звірка комплекту з методичними рекомендаціями (M §22)

Дата: 12.12.2026. Перевіряв: Потурайко Н. (з AI — 09, AI-16); перевірив текст: Невмовенко В. Метод: повторне читання всіх файлів `pract/00…09`, звірка ID між файлами (AC, D, DEF, UX, AI, P, TC, TR), звірка з обов'язковим переліком M §22 і зі структурою комплекту іншої бригади (лише як зразок оформлення).

|Артефакт M §22|Файл|Критерій приймання|Результат|
|---|---|---|---|
|Input Pack + Source Check|01|8 US і 33 AC (29 нумерованих AC-ID + 4 пункти US-03); джерела; відкриті питання видимі|PASS|
|Decision Log + Screen Contracts|00, 02, 03|D-01…D-08 APPROVED окремо від PROPOSED; Screen/Control/Transition IDs; матриці прав і переходів|PASS|
|Figma brief + Figma link|05; 06, 07|Brief самодостатній (DEF-D18 виправлено); макет редагований; доступ на перегляд за посиланням; версія названа (Wireframes_v2 + P1 states)|PASS|
|Prototype + test record|07|21 connection — PASS; T-01…T-10 з рівнем доказу; симуляції позначено; мінітест проведено|PASS|
|Review / Defect / Change Log|08|Перевірки по етапах (хто, документ, як, результат); кожен DEF має виправника, спосіб, доказ і повторну перевірку|PASS|
|AI interaction log|09|AI-01…AI-16: запит, контекст, модель і режим, рішення, обмеження; промпти Figma — дослівно|PASS|
|Відео-звіт|—|Не входить до файлів репозиторію|поза репозиторієм|

Відкриті дефекти: немає. Відкладено: UX-03, UX-06, UX-07. Відхилено: UX-02. Поза макетом, на етапі реалізації: NFR-01…NFR-04, persistence, серверна авторизація й валідація (розділ 3).

Обмеження: G1–G6 у 09 записано як відтворювані запити, а не стенограму кожної сесії. Перехід на S-02-B після DEF-P02 підтверджено бригадою; у перевірці AI за посиланням для перегляду hotspot ще був на ID (AI-15).

