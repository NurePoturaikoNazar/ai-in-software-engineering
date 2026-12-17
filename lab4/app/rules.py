"""Класифікатор записів притулку за таблицями основ слів і фраз."""
import re


def _rx(*parts: str) -> re.Pattern:
    return re.compile(r"\b(?:" + "|".join(parts) + ")")


SPLIT = re.compile(r"[.;:!?\n]+|\b(?:але|проте|однак|зате|а)\b")
GENITIVE = (
    r"(?:збоїв|збою|проблеми?|скарг|травми?|поранень|ушкоджень|пошкоджень|симптомів|ознак|загрози"
    r"|небезпеки|ризику|втечі?|постраждалих|травмованих|хворих|хвороби|кашлю|блювання|крові"
    r"|кровотечі|перебоїв|затримок|несправностей|порушень)\b")
ABSENT = (r"(?:немає|нема|відсутн\w+|не (?:було|виявлено|виявили|помічено|помітили|зафіксовано"
          r"|сталося|спостеріга\w+))\b")
NEGATED = _rx(
    rf"(?<!через ){GENITIVE}(?:\s+[\w']+){{0,3}}?\s+{ABSENT}",
    rf"(?:{ABSENT}|без)(?:\s+(?:жодн|ніяк|явн|нов|поточн|ознак|видим)\w*)*\s+{GENITIVE}",
    r"не (?:постражд|травм|поран|втік|втек|хвор|кашля|чха|блю|кульга|загрож|пошкод|зламан"
    r"|порушен|протіка)\w*")
FINE = _rx(r"[ву] (?:нормі|порядку)", "нормальн", "справн", "здоров(?!')", "добре(?! видно)",
           "достатньо", "вистачає", r"працю(?:є|ють)\s*$")
TROUBLE = _rx("не", "злама", "полама", "втік", "втек", "пошкодж", "порван", "закінч", "відсутн",
              "лише", "тільки", "частково", "погано", "ледь", "перебо", "раптом")
MAYBE = re.compile(r"\b(?:(?<!не )може\b|можуть\b|можлив[оаие]й?\b|ризик|якщо|ймовірн|щоб\b).*")

SYMPTOM = _rx(
    "чха", "кашл", "блю[вє]", "нудот", "понос", "діаре", "кульга", "шкутиль", "(?<!для )хвор",
    "захвор", "травм", "поран", r"ран(?:а|и|у|ою)\b", "кров", "перелом", "опік", "опух", "набряк",
    "сверб", "висип", "гарячк", r"температур\w+ тіла", "мляв", "апат", "апетит", "схуд", "судом",
    "непритом", "знепритом", "задиха", "диха", "отру", "параліч", "інфекц", "бліх", "кліщ",
    "паразит", "глист", "лишай", "укус", "покус", "сльоз", "гно[їює]", "болить", "біль", "болю",
    "виразк", "симптом", "здоров'", "поріза", "обпек", "загину", "помер", "помира", "постражд",
    "лап[аиуоік]", r"не (?:(?:може|хоче) )?(?:їсть|їсти|їдять|їв|їла|п'є|п'ють|пити)\b",
    r"не торка\w+ (?:корм|їж)", r"відмов\w+ (?:від (?:корм|їж|вод)|їсти|пити)")
TREATMENT = _rx("лік(?:и|ів|ам|ами|ах)\\b", "лікув", "вакцин", "щеплен", "антибіот", "таблетк",
                "стерил", "операц", "діагноз")
WEAK_HEALTH = _rx("ветеринар", "лікар", "температур", "подряп")
DOCUMENT = re.compile(
    r"\b(?<!за )(?<!згідно з )(?:документ|догов[оі]р|інструкц|довідк|анкет|бланк|графік|розклад"
    r"|журнал|звіт|сайт|оголошен|паспорт|карт(?:к|ц|ок)|реєстр|накладн)")
FEEDING = ("корм", "годівни", "годув", "нагод", "поїлк", "мис[оц]?к", "дієт", "їж[аіиуе]", "раціон",
           r"вод(?:а|и|і|у|ою)\b", "водопост", "водопров", "питн", "харч", "напува")
ENCLOSURE = ("замок", "замк", "двер", "засув", "обігр", "опален", "приб[ие]?р", "решіт", "дах",
             "підлог", "стін", "огорож", "паркан", "сітк", "хвіртк", "защіпк", "лежанк",
             "підстилк", "холодно", "освітл", "вентиляц", "табличк", "бруд", "втік", "втекл")
CAGE = _rx("вольєр", "кліт(?:к|ц|ок)")

DANGER = _rx(
    r"втік\b", "втекл", r"втеч[ау]\b", "вибіг", r"не (?:може )?диха", "важко диха", "задиха",
    "непритом", "знепритом", "судом", "кровотеч", "отру", "помира", "при смерті", "пожеж",
    "загорі", "полум", r"диму?\b", "димить", "задимл", "іскр", "переохолодж", "напа(?:в|ла)\\b",
    r"безпосередн\w* (?:загроз|небезпе)", r"загроз\w* (?:для )?(?:житт|безпец)",
    r"загрож\w+ (?:житт|безпец)")
EVERYONE = re.compile(r"(?<!не )(?<!не у )(?<!не для )\b(?:[ву]с(?:і|іх|ім|ьому)\b|жодн|ніхто"
                      r"|повністю|(?:весь|увесь|вся|уся)\b(?! (?:день|час|тиждень)))")
UNAVAILABLE = _rx("закінч", "скінч", "немає", "нема", "відсутн", "не працю", "недоступн", "зник",
                  "перекрит", "злама", "без (?:вод|корм|їж|обігр)", "неможлив")
NO_WAY = _rx("нічим", "нізвідки", "неможливо", r"(?:немає|нема|без) (?:обхід|запас|замін|альтерн"
             r"|резерв|інш)", r"(?:обхідн|інш)\w* [\w']+ (?:немає|нема|відсутн)",
             r"(?:запас|резерв|альтернатив|замін)\w* (?:немає|нема|відсутн|закінч|вичерп)")
MINOR = _rx(
    "косметич", "перекош", "подряпин", "вицвіл", "вигорі", "фарб", "пофарб", "перефарб", "кол[іь]о?р",
    "потьмян", "друкарськ", "одрук", "описк", "орфограф", r"помилк(?:а|и|у|ою)\b", "просимо",
    "просять", "прохання", "хотіл", "хочемо", "бажан", "побажан", "пропону", "пропозиц", "було б",
    "зручніш", "естетич", "обл[уі][пщз]", "напис", "стерл", "скрип", r"не (?:заважа|вплива)",
    "догляд не порушен")
PARTIAL = _rx(
    r"не (?:працю|зачин|відчин|закри|замик|вистача|прогр|прибра|вказан)", "злама", "полама",
    "немає", "нема", "закінч", "бракує", "недоступн", "протіка", "трісн", "заклин", "холодно",
    "невідом", "незрозуміл", "затрим", "дір[ак]", "без (?:вод|корм|їж)")


class RuleBasedClassifier:
    def classify(self, title: str, description: str) -> dict:
        raw = re.sub("[’ʼ`]", "'", f"{title or ''}. {description or ''}".lower())
        raw = re.sub(r"[^\S\n]+", " ", raw)
        pieces = self._active_pieces(raw)
        active = ", ".join(pieces)
        certain = ", ".join(MAYBE.sub("", piece) for piece in pieces)
        category = self._category(active, certain)
        return {"category": category, "priority": self._priority(category, raw, active, certain),
                "summary": self._summary(title, description)}

    @staticmethod
    def _active_pieces(text: str) -> list:
        """Прибирає заперечені проблеми та частини, де все справне (разом з переліком)."""
        result = []
        for segment in SPLIT.split(text):
            kept = []
            for piece in NEGATED.sub(" ", segment).split(","):
                if FINE.search(piece) and not re.search(TROUBLE.pattern + r"\w*", piece):
                    while kept and len(kept[-1].split()) == 1:
                        kept.pop()
                else:
                    kept.append(piece.strip())
            result += [piece for piece in kept if piece]
        return result

    @staticmethod
    def _category(active: str, certain: str) -> str:
        if SYMPTOM.search(certain):
            return "health"
        feeding = sum(3 for stem in FEEDING if _rx(stem).search(active))
        enclosure = sum(3 for stem in ENCLOSURE if _rx(stem).search(active))
        enclosure += bool(CAGE.search(active))
        document = DOCUMENT.search(active)
        topic = _rx(*FEEDING, *ENCLOSURE, CAGE.pattern, TREATMENT.pattern).search(active)
        if document and (not topic or document.start() < topic.start()):
            return "other"
        if TREATMENT.search(active):
            return "health"
        if feeding or enclosure:
            return "feeding" if feeding >= enclosure else "enclosure"
        return "health" if WEAK_HEALTH.search(certain) and not document else "other"

    @staticmethod
    def _priority(category: str, raw: str, active: str, certain: str) -> str:
        blocked = all(rule.search(active) for rule in (EVERYONE, UNAVAILABLE, NO_WAY))
        if DANGER.search(certain) or blocked and (category != "other" or "догляд" in active):
            return "high"
        if category != "health" and MINOR.search(raw) and not PARTIAL.search(active):
            return "low"
        return "medium"

    @staticmethod
    def _summary(title: str, description: str) -> str:
        text = " ".join((description or "").split()) or " ".join((title or "").split())
        if len(text) > 160:
            text = text[:159].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
        return text or "Опис відсутній"
