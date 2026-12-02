"""What each detail means for this person: one line per row of the details sheet, a paragraph
per planet and per house, and notes for two people side by side.

Only reads the report and the app's own tables. The wording follows the sources the rest of
the app uses: BPHS for houses, aspects, karakas and benefics; Brihat Jataka (tr. 1905) for the
star and Moon sign traits; the Tamil porutham rules in engine/porutham.py for matching; muhurtha
groupings for tithi, yoga, karana and star nature. Folk readings are called folk readings.
"""

from __future__ import annotations

from datetime import datetime, timedelta

from tamil_josiyam.data.brihat_jataka import MOON_SIGN_TRAITS, STAR_TRAITS
from tamil_josiyam.data.glossary import TERMS
from tamil_josiyam.data.nakshatras import NAKSHATRAS, NAKSHATRA_BY_EN, NAKSHATRA_SPAN, YONI_ENEMIES
from tamil_josiyam.data.planets import (HOUSE_SIGNIFICATIONS, NATURAL_ENEMIES, NATURAL_FRIENDS, PLANET_ORDER,
                                        VIMSHOTTARI_SEQUENCE)
from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.engine.dignity import parashari_aspects
from tamil_josiyam.engine.pipeline import functional_nature
from tamil_josiyam.data.porutham_tables import count_rasis
from tamil_josiyam.ui.i18n import nak_label, planet_label, rasi_label

_SIGNS = [r["en"] for r in RASIS]
_RASI = {r["en"]: r for r in RASIS}


def _w(pair, ta: bool) -> str:
    return pair[1] if ta else pair[0]


def _house_topic(h: int, ta: bool) -> str:
    return HOUSE_SIGNIFICATIONS[h]["ta"] if ta else HOUSE_SIGNIFICATIONS[h]["en"].lower()


def _ord(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _nth(sign: str, n: int) -> str:
    return _SIGNS[(_SIGNS.index(sign) + n - 1) % 12]


def _join(items: list[str], ta: bool) -> str:
    items = [i for i in items if i]
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + (" மற்றும் " if ta else " and ") + items[-1]


# ---------------------------------------------------------------- small tables
FEEL = {  # how tradition describes a sign's nature (same words as the portrait)
    "Aries": ("direct and energetic", "நேரடியும் உற்சாகமும்"), "Taurus": ("steady and comfort loving", "நிலையும் வசதி விருப்பமும்"),
    "Gemini": ("curious and talkative", "ஆர்வமும் பேச்சும்"), "Cancer": ("caring and home centred", "அக்கறையும் வீட்டுப் பற்றும்"),
    "Leo": ("warm and proud of your work", "அன்பும் தன் வேலையில் பெருமையும்"), "Virgo": ("careful and detail minded", "கவனமும் நுணுக்கமும்"),
    "Libra": ("fair minded and partnership oriented", "நடுநிலையும் துணை நாட்டமும்"), "Scorpio": ("intense and private", "தீவிரமும் அந்தரங்கமும்"),
    "Sagittarius": ("hopeful and meaning seeking", "நம்பிக்கையும் பொருள் தேடலும்"),
    "Capricorn": ("responsible and goal driven", "பொறுப்பும் இலக்கு நாட்டமும்"),
    "Aquarius": ("independent and idea driven", "சுதந்திரமும் சிந்தனையும்"), "Pisces": ("sensitive and imaginative", "உணர்வும் கற்பனையும்"),
}
ELEMENT = {
    "fire": ("fire", "நெருப்பு", "bold, quick to act, needs a goal", "துணிவு, விரைவான செயல், இலக்கு தேவை"),
    "earth": ("earth", "நிலம்", "practical, patient, builds slowly", "நடைமுறை, பொறுமை, மெதுவாகக் கட்டி எழுப்புதல்"),
    "air": ("air", "காற்று", "thinking, talking, connecting with people", "சிந்தனை, பேச்சு, மக்களுடன் தொடர்பு"),
    "water": ("water", "நீர்", "feeling, caring, sensing moods", "உணர்வு, அக்கறை, மனநிலையை உணர்தல்"),
}
MODALITY = {
    "movable": ("movable (chara)", "சர", "starts things and likes change", "தொடங்குவதும் மாற்றமும் விருப்பம்"),
    "fixed": ("fixed (sthira)", "ஸ்திர", "holds on and finishes", "பிடித்ததை விடாமல் முடிப்பது"),
    "dual": ("dual (ubhaya)", "உபய", "adapts and does two things at once", "சூழலுக்கு ஏற்ப மாறுவது, இரண்டையும் செய்வது"),
}
TOPIC = {  # natural significations (BPHS karakas, in everyday words)
    "Sun": ("self respect, authority, father, health and vitality", "தன்மானம், அதிகாரம், தந்தை, உயிர்ச் சக்தி"),
    "Moon": ("mind, feelings, mother, home and the public", "மனம், உணர்வு, தாய், வீடு, மக்கள்"),
    "Mars": ("courage, energy, brothers, land and quick action", "தைரியம், சக்தி, சகோதரர், நிலம், விரைவான செயல்"),
    "Mercury": ("speech, study, trade, writing and clever work", "பேச்சு, படிப்பு, வியாபாரம், எழுத்து, நுட்பமான வேலை"),
    "Jupiter": ("wisdom, teachers, children, faith and wealth", "ஞானம், குரு, பிள்ளைகள், நம்பிக்கை, செல்வம்"),
    "Venus": ("love, marriage, art, beauty, comfort and vehicles", "காதல், திருமணம், கலை, அழகு, வசதி, வாகனம்"),
    "Saturn": ("discipline, hard work, delay, service and long life", "ஒழுக்கம், கடின உழைப்பு, தாமதம், சேவை, நீண்ட ஆயுள்"),
    "Rahu": ("ambition, the foreign or unusual, and sudden turns", "லட்சியம், வெளிநாடு அல்லது அசாதாரணம், திடீர் திருப்பம்"),
    "Ketu": ("detachment, research, spiritual life and letting go", "பற்றின்மை, ஆய்வு, ஆன்மீகம், விட்டுவிடுதல்"),
}
SEAT = {
    "exalted": ("exalted, its strongest seat", "உச்சம், மிக வலுவான இடம்"),
    "moolatrikona": ("in its moolatrikona, a strong home base", "மூலத்திரிகோணம், வலுவான சொந்த இடம்"),
    "own": ("in its own sign, at home", "ஆட்சி, சொந்த வீட்டில்"),
    "debilitated": ("debilitated, its weakest seat, so it has to work harder", "நீசம், பலவீனமான இடம்; அதிக முயற்சி தேவை"),
    "neutral": ("in an ordinary seat", "சாதாரண இடம்"),
}
GROUP = {  # BPHS house groups
    "kendra": ("an angle (kendra), where planets act strongly and openly", "கேந்திரம்; இங்கு கிரகங்கள் வலுவாக, வெளிப்படையாகச் செயல்படும்"),
    "trikona": ("a house of fortune (trikona), the most helpful kind", "திரிகோணம்; மிக உதவும் பாவம்"),
    "dusthana": ("a house of difficulty (dusthana)", "துஸ்தானம்; சிரமம் தரும் பாவம்"),
    "upachaya": ("a house of growth (upachaya), which improves with effort and age", "உபசய ஸ்தானம்; முயற்சியாலும் வயதாலும் வளரும்"),
    "other": ("", ""),
}
BHAVA_KARAKA = {1: "Sun", 2: "Jupiter", 3: "Mars", 4: "Moon", 5: "Jupiter", 6: "Saturn", 7: "Venus", 8: "Saturn",
                9: "Jupiter", 10: "Mercury", 11: "Jupiter", 12: "Saturn"}  # BPHS ch. 32, first named karaka
WEEKDAY_LORD = {"Sunday": "Sun", "Monday": "Moon", "Tuesday": "Mars", "Wednesday": "Mercury", "Thursday": "Jupiter",
                "Friday": "Venus", "Saturday": "Saturn"}
TITHI_CLASS = [("Nanda (joy)", "நந்தா (மகிழ்ச்சி)"), ("Bhadra (wellbeing)", "பத்ரா (நலம்)"), ("Jaya (victory)", "ஜயா (வெற்றி)"),
               ("Rikta (empty)", "ரிக்தா (வெறுமை)"), ("Purna (full)", "பூர்ணா (நிறைவு)")]
NATURE_USE = {
    "fixed": ("lasting things: building a house, planting, foundations", "நிலையானவை: வீடு கட்டுதல், நடுதல், அடித்தளம்"),
    "movable": ("travel, vehicles and things that should move", "பயணம், வாகனம், நகர வேண்டியவை"),
    "dreadful": ("bold or hard tasks; avoided for gentle beginnings", "துணிவான, கடினமான வேலைகள்; மென்மையான தொடக்கங்களுக்குத் தவிர்க்கப்படும்"),
    "mixed": ("everyday work and work with fire or metal", "அன்றாட வேலை, நெருப்பு, உலோக வேலை"),
    "light": ("trade, learning, medicine and short journeys", "வியாபாரம், கல்வி, மருத்துவம், குறும் பயணம்"),
    "soft": ("arts, friendship, music and new clothes or jewels", "கலை, நட்பு, இசை, புதிய ஆடை அணிகலன்"),
    "sharp": ("tough, cutting or separating tasks", "கடினமான, வெட்டும், பிரிக்கும் வேலைகள்"),
}
NATURE_FEEL = {
    "light": ("quick to start and light on your feet", "விரைவாகத் தொடங்கும் இயல்பு"),
    "soft": ("gentle, with an artistic taste", "மென்மையும் கலை நாட்டமும்"),
    "fixed": ("steady, likes to finish what you start", "நிலையாக, தொடங்கியதை முடிக்கும் இயல்பு"),
    "movable": ("restless, fond of change and travel", "மாற்றத்தையும் பயணத்தையும் விரும்பும் இயல்பு"),
    "sharp": ("sharp and competitive, says things plainly", "கூர்மையும் போட்டியும், நேரடிப் பேச்சு"),
    "mixed": ("a blend of push and patience", "உந்துதலும் பொறுமையும் கலந்தது"),
    "dreadful": ("serious and determined when it matters", "முக்கியமான நேரத்தில் தீவிரமும் உறுதியும்"),
}
GANA_FEEL = {
    "Deva": ("gentle, idealistic and giving", "மென்மை, இலட்சியம், கொடை"),
    "Manushya": ("practical, balanced and people minded", "நடைமுறை, சமநிலை, மக்கள் நாட்டம்"),
    "Rakshasa": ("strong willed, independent and frank; it does not mean a bad person", "உறுதியான மனம், தனித்தன்மை, வெளிப்படை; கெட்டவர் என்று பொருள் அல்ல"),
}
GANA_MATCH = {
    "Deva": ("A Deva or Manushya partner suits; with a Rakshasa groom the Tamil rule still passes, but a Rakshasa bride with a Deva groom does not.",
             "தேவ அல்லது மனித கணத் துணை பொருந்தும்; ராட்சச கண மணமகனுடன் தமிழ் விதிப்படி பொருந்தும், ஆனால் ராட்சச கண மணமகள் தேவ கண மணமகனுடன் பொருந்தாது."),
    "Manushya": ("A Manushya or Deva partner suits. Sources disagree on a Rakshasa groom; a Rakshasa bride with a Manushya groom does not pass.",
                 "மனித அல்லது தேவ கணத் துணை பொருந்தும். ராட்சச கண மணமகன் பற்றி நூல்கள் வேறுபடுகின்றன; ராட்சச கண மணமகள் மனித கண மணமகனுடன் பொருந்தாது."),
    "Rakshasa": ("Another Rakshasa suits best. A Rakshasa groom with any bride passes; a Rakshasa bride with a Deva or Manushya groom does not.",
                 "இன்னொரு ராட்சச கணமே சிறந்தது. ராட்சச கண மணமகன் எந்த மணமகளுடனும் பொருந்தும்; ராட்சச கண மணமகள் தேவ அல்லது மனித கண மணமகனுடன் பொருந்தாது."),
}
YONI_TA = {"Horse": "குதிரை", "Elephant": "யானை", "Goat": "ஆடு", "Serpent": "பாம்பு", "Dog": "நாய்", "Cat": "பூனை",
           "Rat": "எலி", "Cow": "பசு", "Buffalo": "எருமை", "Tiger": "புலி", "Deer": "மான்", "Monkey": "குரங்கு",
           "Mongoose": "கீரி", "Lion": "சிங்கம்"}
YONI_FOLK = {  # popular Tamil reading of the animal's nature; not in BPHS or Brihat Jataka
    "Horse": ("energetic, quick and fond of freedom", "சுறுசுறுப்பு, வேகம், சுதந்திர விருப்பம்"),
    "Elephant": ("strong, dignified and patient", "வலிமை, கம்பீரம், பொறுமை"),
    "Goat": ("gentle, hardworking and peace loving", "மென்மை, உழைப்பு, அமைதி விருப்பம்"),
    "Serpent": ("perceptive, private and hard to read", "கூர்ந்த கவனம், அந்தரங்கம், எளிதில் புரியாதவர்"),
    "Dog": ("loyal, protective and hardworking", "விசுவாசம், காவல் உணர்வு, உழைப்பு"),
    "Cat": ("independent, careful and alert", "தனித்தன்மை, கவனம், விழிப்பு"),
    "Rat": ("clever, thrifty and good at saving", "புத்திசாலித்தனம், சிக்கனம், சேமிப்பு"),
    "Cow": ("gentle, nurturing and giving", "மென்மை, பேணுதல், கொடை"),
    "Buffalo": ("steady, hardworking and enduring", "நிலைப்பு, உழைப்பு, தாங்கும் சக்தி"),
    "Tiger": ("bold, commanding and self reliant", "துணிவு, ஆளுமை, தன்னம்பிக்கை"),
    "Deer": ("gentle, alert and sensitive", "மென்மை, விழிப்பு, உணர்திறன்"),
    "Monkey": ("quick, playful and curious", "வேகம், விளையாட்டு, ஆர்வம்"),
    "Mongoose": ("brave, protective and quick to act", "தைரியம், காவல், விரைவான செயல்"),
    "Lion": ("proud, courageous and a natural leader", "பெருமை, தைரியம், இயல்பான தலைமை"),
}
RAJJU_PART = {"Siro": ("head", "தலை"), "Kantha": ("neck", "கழுத்து"), "Udara": ("stomach", "வயிறு"),
              "Kati": ("waist", "இடுப்பு"), "Pada": ("feet", "பாதம்")}
GUNA_FEEL = {"Sattva": ("calm, clear and kind", "அமைதி, தெளிவு, இரக்கம்"), "Rajas": ("active, driven and ambitious", "செயல், உந்துதல், லட்சியம்"),
             "Tamas": ("steady, grounded and hard to move", "நிலைப்பு, உறுதி, அசையாமை")}
SEASON_NOTE = {
    "Ila-venil": ("early summer (Chithirai, Vaikasi)", "இளவேனில் (சித்திரை, வைகாசி)"),
    "Mudhu-venil": ("late summer (Aani, Aadi)", "முதுவேனில் (ஆனி, ஆடி)"), "Kar": ("the rains (Avani, Purattasi)", "மழைக்காலம் (ஆவணி, புரட்டாசி)"),
    "Kulir": ("the cool season (Aippasi, Karthigai)", "குளிர்காலம் (ஐப்பசி, கார்த்திகை)"),
    "Mun-pani": ("early dew (Margazhi, Thai)", "முன்பனி (மார்கழி, தை)"), "Pin-pani": ("late dew (Maasi, Panguni)", "பின்பனி (மாசி, பங்குனி)"),
}
GENTLE = {"Jupiter", "Venus", "Mercury"}
HARD = {"Sun", "Mars", "Saturn", "Rahu", "Ketu"}


def _group(h: int) -> str:
    if h == 1:
        return "kendra"
    if h in (5, 9):
        return "trikona"
    if h in (4, 7, 10):
        return "kendra"
    if h in (6, 8, 12):
        return "dusthana"
    if h in (3, 11):
        return "upachaya"
    return "other"


def _gentle(planet: str, waxing: bool) -> bool | None:
    if planet == "Moon":
        return waxing
    if planet in GENTLE:
        return True
    if planet in HARD:
        return False
    return None


def _stars_with(field: str, value: str, lang: str, skip: str = "") -> str:
    return ", ".join(nak_label(n["en"], lang) for n in NAKSHATRAS if n[field] == value and n["en"] != skip)


def _traits(table: dict, key: str, ta: bool, n: int = 4) -> tuple[str, str]:
    rec = table.get(key)
    if not rec:
        return "", ""
    good, watch = (rec[2], rec[4]) if ta else (rec[1], rec[3])
    return ", ".join(good[:n]), ", ".join(watch[:2])


def _waxing(ch: dict) -> bool:
    pos = {p["planet"]: p for p in ch["planets"]}
    return (pos["Moon"]["sidereal_lon"] - pos["Sun"]["sidereal_lon"]) % 360 < 180


def _digs(rep: dict) -> dict[str, dict]:
    return {d["planet"]: d for d in rep["dignity"]["dignities"]}


# ---------------------------------------------------------------- one line per detail row
def row_meanings(rep: dict, lang: str) -> dict[str, str]:
    ta = lang == "ta"
    ch = rep["chart"]
    pan = rep.get("panchangam") or {}
    pos = {p["planet"]: p for p in ch["planets"]}
    digs = _digs(rep)
    lords = {r["house"]: r for r in ch["lords"]}
    lagna_sign = ch["lagna"]["rasi"]
    nak = NAKSHATRA_BY_EN[ch["moon_nakshatra"]]
    moon_sign = ch["moon_rasi"]
    waxing = _waxing(ch)
    P = lambda x: planet_label(x, lang)  # noqa: E731
    R = lambda x: rasi_label(x, lang)  # noqa: E731
    out: dict[str, str] = {}

    out["date"] = ("லக்னம் சுமார் 4 நிமிடத்துக்கு 1° நகரும்; நவாம்சம் சுமார் 13 நிமிடத்துக்கு ஒருமுறை மாறும். அதனால் பிறந்த நேரம் சரியாக இருப்பது முக்கியம்."
                   if ta else "The Lagna moves about 1° every 4 minutes and the navamsa changes about every 13 minutes, so an exact birth time matters.")
    out["place"] = ("இடம் உள்ளூர் அடிவானத்தை நிர்ணயிக்கிறது: லக்னம், பாவங்கள், பஞ்சாங்கத்துக்கான சூரிய உதயம் அனைத்தும் இதிலிருந்தே."
                    if ta else "The place fixes your local horizon: the Lagna, the houses and the sunrise used for the panchangam all come from it.")
    out["tz"] = ("உங்கள் கடிகார நேரத்தை உலக நேரமாக மாற்ற இது பயன்படுகிறது; அதன் பிறகே வானம் கணிக்கப்படுகிறது."
                 if ta else "Used to turn your clock time into world time before the sky is worked out.")

    vara = (pan.get("vara") or {}).get("en_full")
    if vara in WEEKDAY_LORD:
        lord = WEEKDAY_LORD[vara]
        out["weekday"] = (f"இந்தக் கிழமை {P(lord)}க்கு உரியது ({_w(TOPIC[lord], ta)}); பிறந்த நாளின் முதல் ஹோரையும் {P(lord)}தான். பஞ்சாங்கத்தில் நாள் சூரிய உதயத்திலிருந்து எண்ணப்படுகிறது."
                          if ta else f"This day belongs to {lord} ({_w(TOPIC[lord], ta)}), and the first hora of your birth day was {lord}'s. The panchangam counts the day from sunrise.")
    tm = pan.get("tamil_month") or {}
    if tm:
        term = TERMS.get(f"MONTH_{tm['en'].upper()}") or TERMS.get(tm["en"].upper())
        note = (term["tells_ta"] if ta else term["tells_en"]) if term else ""
        out["tamil_date"] = (f"சூரியன் {R(tm['rasi'])} ராசியில் இருந்த மாதம். {note}" if ta
                             else f"The month while the Sun was in {tm['rasi']}. {note}").strip()
    out["tamil_year"] = ("60 ஆண்டுச் சுழற்சியில் உங்கள் பிறந்த ஆண்டின் பெயர்; ஜாதகத்தின் தலைப்பில் எழுதப்படுவது. 60 ஆண்டுக்கு ஒருமுறை மீண்டும் வரும்."
                         if ta else "The name of your birth year in the 60 year cycle, written at the top of a Tamil horoscope. It comes round again every 60 years.")
    if pan.get("sunrise") and pan.get("sunset"):
        try:
            born = datetime.fromisoformat(str(ch["person"]["dt_local"]))
            rise = datetime.fromisoformat(str(pan["sunrise"])).replace(tzinfo=None)
            sset = datetime.fromisoformat(str(pan["sunset"])).replace(tzinfo=None)
            after = born - rise
            if after < timedelta(0):
                after += timedelta(days=1)  # born before sunrise: counted from the previous sunrise
            mins = after.total_seconds() / 60
            naz, vin = int(mins // 24), int(round((mins % 24) * 2.5))
            if vin == 60:
                naz, vin = naz + 1, 0
            day = rise <= born < sset
            out["sun_times"] = (f"நீங்கள் சூரிய உதயத்திலிருந்து {naz} நாழிகை {vin} விநாழிகையில் பிறந்தீர்கள் (உதயாதி நாழிகை; 1 நாழிகை = 24 நிமிடம்). இது {'பகல்' if day else 'இரவு'} பிறப்பு."
                                if ta else f"You were born {naz} nazhigai {vin} vinazhigai after sunrise (1 nazhigai = 24 minutes), the way Tamil horoscopes write the birth time. This is a {'day' if day else 'night'} birth.")
        except (KeyError, ValueError, TypeError):
            pass
    ti = pan.get("tithi") or {}
    if ti.get("index"):
        n = (ti["index"] - 1) % 15 + 1
        cls = TITHI_CLASS[(n - 1) % 5]
        half = ("வளர்பிறை" if ti.get("paksha") == "shukla" else "தேய்பிறை") if ta else ("waxing" if ti.get("paksha") == "shukla" else "waning")
        extra = ""
        if ti.get("rikta"):
            extra = (" ரிக்த திதிகள் புதிய காரியம் தொடங்கத் தவிர்க்கப்படுகின்றன; இது உங்களைப் பற்றிய குறை அல்ல." if ta
                     else " Rikta tithis are avoided for starting new work; it says nothing bad about you.")
        out["tithi"] = (f"{half}யின் {n}ஆம் திதி. முகூர்த்த நூல்கள் திதிகளை ஐந்தாகப் பிரிக்கின்றன; உங்களுடையது {_w(cls, ta)}.{extra}"
                        if ta else f"Day {n} of the {half} half of the lunar month. Muhurtha texts sort tithis into five groups; yours is {_w(cls, ta)}.{extra}")
    yg = pan.get("yoga") or {}
    if yg.get("name"):
        bad = yg.get("inauspicious")
        out["yoga"] = (("சூரியன், சந்திரன் இருவரின் நிலையையும் கூட்டி வரும் 27 யோகங்களில் ஒன்று. இது முகூர்த்த நூல்கள் தவிர்க்கும் ஒன்பது யோகங்களில் ஒன்று; நாள் தேர்வுக்கானது, உங்கள் குணத்துக்கானது அல்ல."
                         if bad else "சூரியன், சந்திரன் இருவரின் நிலையையும் கூட்டி வரும் 27 யோகங்களில் ஒன்று. முகூர்த்த நூல்கள் இதை நல்ல யோகமாகக் கொள்கின்றன.") if ta else
                       ("One of 27 day yogas, from the Sun and Moon added together. It is one of the nine that muhurtha texts avoid; that is about choosing dates, not about your character."
                        if bad else "One of 27 day yogas, from the Sun and Moon added together. Muhurtha texts count it as a good one."))
    kr = pan.get("karana") or {}
    if kr.get("name"):
        out["karana"] = (("பாதி திதி. பத்திரை (விஷ்டி) கரணம் புதிய தொடக்கங்களுக்குத் தவிர்க்கப்படுகிறது; நாள் தேர்வுக்கான விதி மட்டுமே." if kr.get("vishti")
                          else "பாதி திதி. இது சாதாரணக் கரணம்; முகூர்த்தத்தில் தடையில்லை.") if ta else
                         ("Half a tithi. Vishti (Bhadra) is avoided for new beginnings; it is a date choosing rule only." if kr.get("vishti")
                          else "Half a tithi. This is an ordinary karana with no restriction in muhurtha."))
    if pan.get("ayana"):
        north = pan["ayana"] == "Uttarayana"
        out["ayana"] = (("சூரியன் வடக்கு நோக்கிச் செல்லும் தை முதல் ஆனி வரையிலான காலம்; புதிய தொடக்கங்களுக்கு விரும்பப்படும் பாதி." if north
                         else "சூரியன் தெற்கு நோக்கிச் செல்லும் ஆடி முதல் மார்கழி வரையிலான காலம்; விரதங்கள், வழிபாட்டுக்கு உரிய பாதி.") if ta else
                        ("The Sun's northward half year, Thai to Aani, traditionally preferred for new beginnings." if north
                         else "The Sun's southward half year, Aadi to Margazhi, traditionally a time of vows and worship."))
    se = pan.get("season") or {}
    if se.get("en") in SEASON_NOTE:
        out["season"] = (f"ஆறு தமிழ்ப் பருவங்களில் ஒன்று: {_w(SEASON_NOTE[se['en']], ta)}." if ta
                         else f"One of the six Tamil seasons: {_w(SEASON_NOTE[se['en']], ta)}.")
    bal = (rep.get("dasa") or {}).get("balance") or {}
    if bal:
        lord = bal["lord"]
        i = VIMSHOTTARI_SEQUENCE.index(lord)
        nxt = [P(VIMSHOTTARI_SEQUENCE[(i + k) % 9]) for k in (1, 2, 3)]
        out["dasa_birth"] = (f"உங்கள் நட்சத்திர அதிபதி {P(lord)} என்பதால் வாழ்க்கை {P(lord)} திசையில் தொடங்கியது; அந்தக் காலத்தில் {_w(TOPIC[lord], ta)} முன்னிலை பெறும் என்பது மரபு. அடுத்து வரிசைப்படி {_join(nxt, ta)} திசைகள்."
                             if ta else f"Your star's ruler is {lord}, so life began in {lord}'s period, a time tradition links with {_w(TOPIC[lord], ta)}. Then come {_join(nxt, ta)}, in fixed order.")
    out["ayanamsa"] = ("மேற்கத்திய (சாயன) ராசிச் சக்கரத்துக்கும் இந்திய (நிராயன) சக்கரத்துக்கும் இடையிலான இடைவெளி. அதனால் மேற்கத்திய ராசி பலனில் உங்கள் ராசி வேறாக இருக்கலாம்."
                       if ta else "The gap between the Western (tropical) zodiac and the Indian (sidereal) one in your birth year. That is why your Western sun sign can differ from your Indian one.")

    # ---- Lagna and key points
    el, mo = _RASI[lagna_sign]["element"], _RASI[lagna_sign]["modality"]
    deg = ch["lagna"]["lon"] % 30
    edge = ""
    if deg < 1 or deg > 29:
        edge = (" லக்னம் ராசியின் விளிம்பில் உள்ளது; சில நிமிட நேரப் பிழையில் ராசி மாறலாம்." if ta
                else " The Lagna is at the very edge of the sign, so a few minutes of birth time error could change it.")
    out["lagna"] = (f"லக்னம் {R(lagna_sign)}: மரபு உங்களை {_w(FEEL[lagna_sign], ta)} இயல்பு உள்ளவராகப் படிக்கிறது. இது {_w(ELEMENT[el][:2], ta)} ராசி ({ELEMENT[el][3]}), {MODALITY[mo][1]} ராசி ({MODALITY[mo][3]}); அதிபதி {P(_RASI[lagna_sign]['lord'])}. 1ஆம் பாவம் என்பதால் உடல், உடல்நலம், மற்றவர் முதலில் காணும் உங்கள் தோற்றம் இதிலிருந்து.{edge}"
                    if ta else f"{lagna_sign} rising: tradition reads you as {FEEL[lagna_sign][0]}. It is {"an" if el in ("air", "earth") else "a"} {el} sign ({ELEMENT[el][2]}) and a {MODALITY[mo][0]} sign ({MODALITY[mo][2]}), ruled by {_RASI[lagna_sign]['lord']}. As house 1 it stands for your body, health and the way people first see you.{edge}")
    ln = NAKSHATRA_BY_EN[ch["lagna"]["nakshatra"]]
    out["lagna_star"] = (f"லக்னம் விழும் நட்சத்திரத்தின் அதிபதி {P(ln['lord'])}; சில ஜோதிடர்கள் இதை உங்கள் ஆளுமையின் இரண்டாவது தாக்கமாகப் படிக்கின்றனர் ({_w(TOPIC[ln['lord']], ta)})."
                         if ta else f"The star on your Lagna is ruled by {ln['lord']}; some astrologers read it as a second influence on your personality ({_w(TOPIC[ln['lord']], ta)}).")

    def lord_line(h: int, what_en: str, what_ta: str) -> str:
        row = lords[h]
        lord, lh = row["lord"], row["lord_house"]
        dig = digs.get(lord, {}).get("dignity", "neutral")
        seat = _w(SEAT.get(dig, SEAT["neutral"]), ta)
        weak = ""
        if lh in (6, 8, 12) and h != lh:
            weak = (" துஸ்தானத்தில் இருப்பதால் அதன் பாவங்களுக்குச் சற்றுப் பலம் குறைவாகப் படிக்கப்படும்." if ta
                    else " Sitting in a house of difficulty, it is read as a little weaker for the houses it rules.")
        return (f"{what_ta}ஐ நடத்தும் {P(lord)} {lh}ஆம் பாவத்தில் ({_house_topic(lh, ta)}) {R(pos[lord]['rasi'])} ராசியில், {seat}. மரபுப்படி {what_ta} {_house_topic(lh, ta)} உடன் இணைகிறது.{weak}"
                if ta else f"{lord} runs your {what_en} and sits in house {lh} ({_house_topic(lh, ta)}) in {pos[lord]['rasi']}, {seat}. Tradition links your {what_en} with that area of life.{weak}")

    out["lagna_lord"] = lord_line(1, "life direction and energy", "வாழ்க்கைத் திசை, சக்தி")
    d7 = _nth(lagna_sign, 7)
    out["desc"] = (f"7ஆம் ராசி {R(d7)} வாழ்க்கைத் துணையையும் கூட்டாண்மையையும் குறிக்கிறது; மரபு இந்த ராசியின் இயல்பை ({_w(FEEL[d7], ta)}) துணையிடம் தேடுகிறது."
                   if ta else f"The 7th sign, {d7}, stands for your partner and partnerships; tradition looks for its nature ({FEEL[d7][0]}) in the person you join with.")
    out["desc_lord"] = lord_line(7, "marriage and partnerships", "திருமணம், கூட்டாண்மை")
    mc_sign = _SIGNS[int(ch["mc"]["lon"] // 30) % 12]
    mc_h = (_SIGNS.index(mc_sign) - _SIGNS.index(lagna_sign)) % 12 + 1
    out["mc"] = (f"தொழில், பொது வாழ்க்கையுடன் சேர்த்துப் படிக்கப்படுகிறது; உங்கள் ஜாதகத்தில் இது {mc_h}ஆம் பாவத்தில் ({_house_topic(mc_h, ta)})."
                 if ta else f"Read with career and public life; in your chart it falls in house {mc_h} ({_house_topic(mc_h, ta)}).")
    ic_h = (mc_h + 5) % 12 + 1
    out["ic"] = (f"வீடு, வேர்கள், மன அமைதியுடன் சேர்த்துப் படிக்கப்படுகிறது; இது {ic_h}ஆம் பாவத்தில்."
                 if ta else f"Read with home, roots and peace of mind; it falls in house {ic_h}.")
    out["chandra_lagna"] = (f"சந்திரன் இருக்கும் {R(ch['chandra_lagna'])} ராசியை 1ஆம் பாவமாக வைத்து: ஏழரை சனி, கோசாரம், சந்திரனிலிருந்து செவ்வாய் தோஷம் இப்படியே பார்க்கப்படுகின்றன."
                            if ta else f"Counting houses from the Moon in {ch['chandra_lagna']}: Sade Sati, transits and Chevvai dosham from the Moon are all read this way.")
    s10 = _nth(ch["surya_lagna"], 10)
    out["surya_lagna"] = (f"சூரியனிலிருந்து எண்ணுவது. பிருஹத் ஜாதகம் (அத். 10) தொழிலைக் காண சூரியனிலிருந்து 10ஆம் ராசியையும் ({R(s10)}) லக்னம், சந்திரனுடன் சேர்த்துப் பார்க்கிறது."
                          if ta else f"Counting from the Sun. Brihat Jataka (ch. 10) uses the 10th sign from the Sun ({s10}), with those from the Lagna and Moon, to judge livelihood.")
    d9 = rep["vargas"]["D9"]["lagna"]
    varg = d9 == lagna_sign
    out["navamsa_lagna"] = ((f"நவாம்சக் கட்டம் {R(d9)} ராசியில் உதிக்கிறது; திருமணமும் கிரகங்களின் உள் வலிமையும் இதிலிருந்து."
                             + (" லக்னமும் நவாம்ச லக்னமும் ஒரே ராசி (வர்க்கோத்தமம்): லக்னம் வலுவாகக் கொள்ளப்படும்." if varg else "")) if ta else
                            (f"Your D9 chart rises in {d9}; marriage and the inner strength of planets are read from it."
                             + (" Lagna and navamsa Lagna are the same sign (vargottama), which counts the Lagna as strong." if varg else "")))

    # ---- Moon and birth star
    good, watch = _traits(MOON_SIGN_TRAITS, moon_sign, ta)
    bj = ""
    if good:
        bj = (f" பிருஹத் ஜாதகம் (அத். 17) இங்குள்ள சந்திரனுக்கு: {good}." if ta else f" Brihat Jataka (ch. 17) on the Moon here: {good}.")
    out["rasi"] = (f"பிறந்தபோது சந்திரன் {R(moon_sign)} ராசியில்: மரபு உங்கள் மனதை {_w(FEEL[moon_sign], ta)} இயல்பாகப் படிக்கிறது. ராசி பலன், ஏழரை சனி, திருமணப் பொருத்தம் எல்லாம் இதிலிருந்தே.{bj}"
                   if ta else f"The Moon was in {moon_sign}: tradition reads your mind as {FEEL[moon_sign][0]}. Rasi palan, Sade Sati and marriage matching all use this sign.{bj}")
    rl = _RASI[moon_sign]["lord"]
    out["rasi_lord"] = (f"ராசி அதிபதி {P(rl)} {pos[rl]['house_whole_sign']}ஆம் பாவத்தில் ({_house_topic(pos[rl]['house_whole_sign'], ta)}); மனம் அதிகம் செல்லும் இடமாக இது படிக்கப்படுகிறது. பொருத்தத்தில் இருவரின் ராசி அதிபதிகளின் நட்பு பார்க்கப்படும்."
                        if ta else f"Your Moon sign's ruler {rl} sits in house {pos[rl]['house_whole_sign']} ({_house_topic(pos[rl]['house_whole_sign'], ta)}), read as where your mind is drawn. In matching, the two Moon sign rulers are checked for friendship.")
    moon = pos["Moon"]
    frac = (moon["sidereal_lon"] % NAKSHATRA_SPAN) / NAKSHATRA_SPAN
    out["moon_deg"] = (f"சந்திரன் நாளுக்குச் சுமார் 13° நகரும். உங்கள் நட்சத்திரத்தில் {frac:.0%} தூரம் கடந்திருந்தது; மீதமுள்ள பங்கே பிறப்பு திசை இருப்பைத் தீர்மானிக்கிறது."
                       if ta else f"The Moon moves about 13° a day. It had covered {frac:.0%} of your birth star; the part left decides the dasa balance at birth.")
    out["paksha"] = (("வளர்பிறையில் பிறப்பு: சந்திரன் ஒளி கூடிக்கொண்டிருந்தது; பராசர முறையில் அது சுப கிரகமாகவும் வலுவாகவும் கொள்ளப்படும்." if waxing
                      else "தேய்பிறையில் பிறப்பு: சந்திரன் ஒளி குறைந்துகொண்டிருந்தது; பராசர முறையில் அது சற்றுப் பலவீனமாகக் கொள்ளப்படும். மனம் உள்நோக்கியது என்பது மரபு வாசிப்பு.") if ta else
                     ("Born in the waxing half: the Moon was gaining light, and BPHS counts it as a gentle, strong planet." if waxing
                      else "Born in the waning half: the Moon was losing light, and BPHS counts it as weaker; tradition reads the mind as more inward."))
    sg, sw = _traits(STAR_TRAITS, nak["en"], ta, 5)
    star_txt = ""
    if sg:
        star_txt = (f"பிருஹத் ஜாதகம் (அத். 16) இந்த நட்சத்திரத்தில் பிறந்தவர்: {sg}." if ta else f"Brihat Jataka (ch. 16) on people born under it: {sg}.")
    if sw:
        star_txt += (f" கவனிக்க: {sw}." if ta else f" Points to watch: {sw}.")
    out["star"] = (star_txt + (" திருமணப் பொருத்தத்தின் பத்து சோதனைகளும் இந்த நட்சத்திரத்திலிருந்தே தொடங்குகின்றன." if ta
                               else " All ten marriage checks start from this star.")).strip()
    d9moon = dict((p["planet"], p["rasi"]) for p in rep["vargas"]["D9"].get("planets", [])) if isinstance(rep["vargas"]["D9"].get("planets"), list) else rep["vargas"]["D9"].get("planets", {})
    nm = d9moon.get("Moon")
    out["pada"] = ((f"நட்சத்திரத்தின் நான்கு கால்களில் {ch['moon_pada']}ஆவது (ஒவ்வொன்றும் 3°20′). இது சந்திரனை நவாம்சத்தில் {R(nm)} ராசியில் வைக்கிறது; மனதின் உள் வலிமை அங்கிருந்து படிக்கப்படும்."
                    if ta else f"Quarter {ch['moon_pada']} of 4 (each 3°20′). It puts your Moon in {nm} in the navamsa (D9), where the mind's inner strength is read.")
                   if nm else "")
    sl = nak["lord"]
    out["star_lord"] = (f"{P(sl)} உங்கள் நட்சத்திரத்தை ஆள்வதால் வாழ்க்கை அதன் திசையில் தொடங்கியது. {P(sl)} குறிப்பது: {_w(TOPIC[sl], ta)}; உங்கள் ஜாதகத்தில் அது {pos[sl]['house_whole_sign']}ஆம் பாவத்தில்."
                        if ta else f"{sl} rules your star, so life opened in its period. {sl} stands for {_w(TOPIC[sl], ta)}; in your chart it sits in house {pos[sl]['house_whole_sign']}.")
    out["deity"] = ("வேத மரபில் உங்கள் நட்சத்திரத்தின் தெய்வம். சில குடும்பங்கள் ஜன்ம நட்சத்திர நாளில் வழிபடுவர்; தகவலாக மட்டும்."
                    if ta else "The Vedic deity of your star. Some families worship it on the birth star day; shown for information only.")
    out["symbol"] = ("அந்த நட்சத்திரக் கூட்டத்தின் பழைய உருவம்; நினைவில் கொள்ள உதவும் அடையாளம், கணக்கில் இல்லை."
                     if ta else "The old picture for this group of stars; a memory aid, not used in any calculation.")
    out["gana"] = (f"மரபு வாசிப்பு: {_w(GANA_FEEL[nak['gana']], ta)}. பொருத்தத்தில்: {_w(GANA_MATCH[nak['gana']], ta)}"
                   if ta else f"Tradition reads this as {GANA_FEEL[nak['gana']][0]}. In matching: {GANA_MATCH[nak['gana']][0]}")
    yo = nak["yoni"]
    enemy = next((b if a == yo else a for a, b in YONI_ENEMIES if yo in (a, b)), None)
    same = _stars_with("yoni", yo, lang, nak["en"])
    folk = _w(YONI_FOLK[yo], ta)
    if ta:
        out["yoni"] = (f"பொருத்தத்தில் இரு விலங்குகளும் ஒப்பிடப்படும்: ஒரே விலங்கு (எதிர் பாலினம்) சிறந்தது"
                       + (f"; {YONI_TA[yo]}க்கு இயற்கைப் பகை {YONI_TA[enemy]}, அந்த இணை பொருந்தாது" if enemy else "")
                       + (f". இதே விலங்குள்ள நட்சத்திரம்: {same}" if same else ". இந்த விலங்கு உள்ள ஒரே நட்சத்திரம் இதுதான்")
                       + f". நாட்டுப்புற வாசிப்பில் {YONI_TA[yo]}: {folk} (பழைய நூல்களில் இல்லை).")
    else:
        out["yoni"] = (f"In matching the two animals are compared: the same animal of the opposite sex is best"
                       + (f"; the {yo}'s natural enemy is the {enemy}, and that pairing fails" if enemy else "")
                       + (f". The other star with this animal: {same}" if same else ". It is the only star with this animal")
                       + f". Folk reading of the {yo}: {folk} (not from the classical texts).")
    rj = nak["rajju"]
    out["rajju"] = (f"உடலின் {_w(RAJJU_PART[rj], ta)} பகுதி. தமிழ்ப் பொருத்தத்தில் துணைக்கு இதே ரஜ்ஜு இருக்கக் கூடாது; பல குடும்பங்கள் இதையே முடிவாகக் கொள்கின்றன. இதே ரஜ்ஜு நட்சத்திரங்கள்: {_stars_with('rajju', rj, lang, nak['en'])}."
                    if ta else f"The {RAJJU_PART[rj][0]} part of the body. In Tamil matching a partner must not share it; many families treat this as deciding. Stars with the same rajju: {_stars_with('rajju', rj, lang, nak['en'])}.")
    nd = nak["nadi"]
    out["nadi"] = (f"ஒரே நாடித் துணை உடல்நலம், சந்ததி கருதித் தவிர்க்கப்படுகிறது. இதே நாடி நட்சத்திரங்கள்: {_stars_with('nadi', nd, lang, nak['en'])}."
                   if ta else f"A partner in the same nadi is traditionally avoided, with health and children in mind. Stars in your nadi: {_stars_with('nadi', nd, lang, nak['en'])}.")
    out["guna"] = (f"பழைய நூல்களின் இயல்பு விவரணை: {_w(GUNA_FEEL[nak['guna']], ta)}." if ta
                   else f"The old texts' word for temperament: {GUNA_FEEL[nak['guna']][0]}.")
    nt = nak["nature"]
    out["nature"] = (f"முகூர்த்தத்தில் இந்த வகை நட்சத்திர நாள் {_w(NATURE_USE[nt], ta)}க்கு ஏற்றது. நாட்டுப்புற வாசிப்பில் இவ்வகையில் பிறந்தவர்: {_w(NATURE_FEEL[nt], ta)}."
                     if ta else f"In muhurtha a day of this star type suits {NATURE_USE[nt][0]}. Folk reading of people born under it: {NATURE_FEEL[nt][0]}.")
    me = _RASI[moon_sign]["element"]
    out["element"] = (f"{ELEMENT[me][1]} தத்துவ ராசியில் சந்திரன்: மனம் {ELEMENT[me][3]} வழியில் இயங்கும் என்பது மரபு."
                      if ta else f"Moon in a {me} sign: tradition reads the mind as working through {ELEMENT[me][2]}.")
    return {k: v for k, v in out.items() if v}


# ---------------------------------------------------------------- a paragraph per planet and per house
def planet_meanings(rep: dict, lang: str) -> list[tuple[str, str]]:
    ta = lang == "ta"
    ch = rep["chart"]
    pos = {p["planet"]: p for p in ch["planets"]}
    digs = _digs(rep)
    lagna = ch["lagna"]["rasi"]
    waxing = _waxing(ch)
    rules: dict[str, list[int]] = {}
    for r in ch["lords"]:
        rules.setdefault(r["lord"], []).append(r["house"])
    P = lambda x: planet_label(x, lang)  # noqa: E731
    out = []
    for name in PLANET_ORDER:
        p = pos.get(name)
        if not p:
            continue
        h = p["house_whole_sign"]
        bits = []
        if ta:
            bits.append(f"{P(name)} குறிப்பது: {_w(TOPIC[name], ta)}. இது {h}ஆம் பாவத்தில் ({_house_topic(h, ta)}), {rasi_label(p['rasi'], lang)} ராசியில்.")
        else:
            bits.append(f"{name} stands for {TOPIC[name][0]}. It sits in house {h} ({_house_topic(h, ta)}), in {p['rasi']}.")
        if name in ("Rahu", "Ketu"):
            disp = _RASI[p["rasi"]]["lord"]
            bits.append(f"நிழல் கிரகம்; தான் இருக்கும் ராசியின் அதிபதி {P(disp)} ({pos[disp]['house_whole_sign']}ஆம் பாவம்) போலப் பலன் தரும் என்பது மரபு."
                        if ta else f"A shadow point; tradition says it gives results like the ruler of its sign, {disp}, which sits in house {pos[disp]['house_whole_sign']}.")
        else:
            dig = digs.get(name, {}).get("dignity", "neutral")
            bits.append((f"இங்கே {_w(SEAT.get(dig, SEAT['neutral']), ta)}." if ta else f"Here it is {SEAT.get(dig, SEAT['neutral'])[0]}."))
        grp = _group(h)
        gentle = _gentle(name, waxing)
        if grp != "other":
            bits.append((f"{h}ஆம் பாவம் {_w(GROUP[grp], ta)}." if ta else f"House {h} is {GROUP[grp][0]}."))
        if gentle is True and grp in ("kendra", "trikona"):
            bits.append("சுப கிரகம் இங்கு இருப்பது அந்தப் பாவத்துக்கு உதவும் என்பது மரபு." if ta else "A gentle planet here is read as a help to this house.")
        elif gentle is False and grp == "upachaya" or (gentle is False and h == 6):
            bits.append("கடின கிரகம் வளர்ச்சிப் பாவத்தில் நன்மை தரும் என்று நூல்கள் சொல்கின்றன." if ta else "Texts say a hard planet does well in a house of growth like this.")
        elif gentle is False and grp in ("kendra", "trikona"):
            bits.append("கடின கிரகம் என்பதால் இங்கு முயற்சியும் அழுத்தமும் கூடும் என்று படிக்கப்படுகிறது." if ta else "Being a hard planet, it is read as adding effort and pressure here.")
        own = sorted(rules.get(name, []))
        if own:
            tops = "; ".join(f"{x}: {_house_topic(x, ta)}" for x in own)
            fn = functional_nature(lagna, name)
            fnt = {"functional_benefic": ("so for your Lagna it is counted a friendly planet", "உங்கள் லக்னத்துக்கு இது நட்புக் கிரகம்"),
                   "functional_malefic": ("so for your Lagna it is counted a difficult ruler", "உங்கள் லக்னத்துக்கு இது சிரம அதிபதி"),
                   "mixed": ("so for your Lagna it gives mixed results", "உங்கள் லக்னத்துக்குக் கலவையான பலன்")}.get(fn)
            bits.append((f"இது {_join([str(x) for x in own], ta)}ஆம் பாவங்களை ஆள்கிறது ({tops}); அவற்றை {h}ஆம் பாவத்துடன் இணைக்கிறது" + (f", {fnt[1]}." if fnt else "."))
                        if ta else f"It rules house{'s' if len(own) > 1 else ''} {_join([str(x) for x in own], ta)} ({tops}) and links {'them' if len(own) > 1 else 'it'} with house {h}" + (f", {fnt[0]}." if fnt else "."))
        if name not in ("Rahu", "Ketu"):
            looks = [x for x in range(1, 13) if x != h and parashari_aspects(name, h, x)]
            if looks:
                bits.append((f"பார்வை: {_join([str(x) for x in looks], ta)}ஆம் {'பாவங்கள்' if len(looks) > 1 else 'பாவம்'}." if ta else f"It looks at house{'s' if len(looks) > 1 else ''} {_join([str(x) for x in looks], ta)}."))
            if p.get("retrograde"):
                bits.append("வக்ரம்: பூமியிலிருந்து பின்னோக்கிச் செல்வது போலத் தெரிந்தது; பராசர முறையில் இது சேஷ்டா பலம் தரும், செயல் உள்நோக்கியதாக இருக்கும் என்பது மரபு."
                            if ta else "Retrograde: it seemed to move backwards from Earth. BPHS counts this as strength of motion; tradition reads its work as more inward or repeated.")
            if digs.get(name, {}).get("combust"):
                bits.append("அஸ்தங்கம்: சூரியனுக்கு மிக அருகில்; அதன் காரகத்துவம் சற்று மறைக்கப்படும் என்பது மரபு."
                            if ta else "Combust: very close to the Sun, so tradition says its significations are partly overshadowed.")
        out.append((name, " ".join(bits)))
    return out


def house_meanings(rep: dict, lang: str) -> list[tuple[int, str]]:
    ta = lang == "ta"
    ch = rep["chart"]
    pos = {p["planet"]: p for p in ch["planets"]}
    waxing = _waxing(ch)
    P = lambda x: planet_label(x, lang)  # noqa: E731
    out = []
    for r in ch["lords"]:
        h, lord, lh = r["house"], r["lord"], r["lord_house"]
        here = [n for n in PLANET_ORDER if n in pos and pos[n]["house_whole_sign"] == h]
        seen = [n for n in PLANET_ORDER if n in pos and n not in ("Rahu", "Ketu") and pos[n]["house_whole_sign"] != h
                and parashari_aspects(n, pos[n]["house_whole_sign"], h)]
        help_ = [n for n in here + seen if _gentle(n, waxing) is True]
        press = [n for n in here + seen if _gentle(n, waxing) is False]
        k = BHAVA_KARAKA[h]
        if ta:
            s = [f"{h}ஆம் பாவம்: {_house_topic(h, ta)}. {rasi_label(r['rasi'], lang)} ராசி; அதிபதி {P(lord)} {lh}ஆம் பாவத்தில் ({_house_topic(lh, ta)})."]
            if lh == h:
                s.append("அதிபதி தன் வீட்டிலேயே இருப்பது அந்தப் பாவத்துக்கு வலு என்பது மரபு.")
            elif lh in (6, 8, 12):
                s.append("அதிபதி துஸ்தானத்தில் இருப்பதால் இந்தப் பாவத்தின் விஷயங்களுக்கு அதிக முயற்சி தேவை என்று படிக்கப்படுகிறது.")
            elif lh in (1, 4, 5, 7, 9, 10):
                s.append("அதிபதி கேந்திர அல்லது திரிகோணத்தில் இருப்பது இந்தப் பாவத்துக்கு நல்லது.")
            s.append(f"இங்குள்ள கிரகம்: {_join([P(x) for x in here], ta)}." if here else "இங்கு கிரகம் இல்லை; அதிபதியின் நிலையே முக்கியம்.")
            if help_:
                s.append(f"உதவுபவை (சுப கிரகம் இருப்பு அல்லது பார்வை): {_join([P(x) for x in help_], ta)}.")
            if press:
                s.append(f"அழுத்தம் தருபவை (கடின கிரகம்): {_join([P(x) for x in press], ta)}.")
            s.append(f"இந்தப் பாவத்தின் காரகர் {P(k)}, {pos[k]['house_whole_sign']}ஆம் பாவத்தில்.")
        else:
            s = [f"House {h} is about {_house_topic(h, ta)}. It is in {r['rasi']}; its ruler {lord} sits in house {lh} ({_house_topic(lh, ta)})."]
            if lh == h:
                s.append("A ruler in its own house is read as strengthening it.")
            elif lh in (6, 8, 12):
                s.append("With its ruler in a house of difficulty, these matters are read as needing more effort.")
            elif lh in (1, 4, 5, 7, 9, 10):
                s.append("A ruler in an angle or a house of fortune is read as good for this house.")
            s.append(f"Planets here: {_join(here, ta)}." if here else "No planet sits here, so its ruler's position matters most.")
            if help_:
                s.append(f"Helped by gentle planets (in it or looking at it): {_join(help_, ta)}.")
            if press:
                s.append(f"Pressure from hard planets: {_join(press, ta)}.")
            s.append(f"Its natural significator is {k}, in house {pos[k]['house_whole_sign']}.")
        out.append((h, " ".join(s)))
    return out


# ---------------------------------------------------------------- two people
def pair_notes(bride: dict, groom: dict, lang: str) -> dict[str, str]:
    """For the side by side table: what the two values mean together (bride first)."""
    ta = lang == "ta"
    bc, gc = bride["chart"], groom["chart"]
    nb, ng = NAKSHATRA_BY_EN[bc["moon_nakshatra"]], NAKSHATRA_BY_EN[gc["moon_nakshatra"]]
    out: dict[str, str] = {}
    c = count_rasis(bc["moon_rasi"], gc["moon_rasi"])
    if c == 7:
        r = ("மணமகன் ராசி மணமகளிடமிருந்து 7ஆவது (சம சப்தமம்): சிறந்த இணை." if ta else "The groom's Moon sign is 7th from the bride's (sama saptama), the best pairing.")
    elif c in (6, 8):
        r = (f"{c}ஆம் இடம் (சஷ்டாஷ்டகம்): ராசிப் பொருத்தம் இல்லை." if ta else f"The groom's sign is {_ord(c)} from the bride's (6/8, shashtashtaka): rasi porutham fails.")
    elif c in (2, 12):
        r = (f"{c}ஆம் இடம்: தமிழ் விதியில் பொருந்தாது; சில குடும்பங்கள் ஏற்கின்றன." if ta else f"The groom's sign is {_ord(c)} from the bride's: fails the Tamil rule, though some families accept 2/12.")
    elif c == 1:
        r = ("இருவரும் ஒரே ராசி: பொருந்தும்; நட்சத்திரம் வேறாக இருப்பது நல்லது." if ta else "Same Moon sign: it passes; different stars within it are preferred.")
    else:
        r = (f"மணமகன் ராசி மணமகளிடமிருந்து {c}ஆவது: ராசிப் பொருத்தம் உண்டு." if ta else f"The groom's sign is {_ord(c)} from the bride's: rasi porutham passes.")
    out["rasi"] = r
    lb, lg = _RASI[bc["moon_rasi"]]["lord"], _RASI[gc["moon_rasi"]]["lord"]
    if lb == lg:
        rel = ("ஒரே அதிபதி: மிக நல்லது.", "the same ruler: very good.")
    elif lg in NATURAL_FRIENDS.get(lb, []) and lb in NATURAL_FRIENDS.get(lg, []):
        rel = ("இருவரும் ஒருவருக்கொருவர் நண்பர்கள்: நல்லது.", "friends to each other: good.")
    elif lg in NATURAL_ENEMIES.get(lb, []) or lb in NATURAL_ENEMIES.get(lg, []):
        rel = ("பகை உறவு: ராசி அதிபதிப் பொருத்தம் பலவீனம்.", "enemies on one side at least: rasi adhipathi is weak.")
    else:
        rel = ("சம உறவு: பரவாயில்லை.", "neutral to each other: acceptable.")
    out["rasi_lord"] = (f"ராசி அதிபதிகள் {planet_label(lb, lang)}, {planet_label(lg, lang)}: {rel[0]}" if ta
                        else f"Moon sign rulers {lb} and {lg} are {rel[1]}")
    gb, gg = nb["gana"], ng["gana"]
    if gb == gg:
        gn = ("ஒரே கணம்: உத்தமம்.", "Same gana: the best grade.")
    elif {gb, gg} == {"Deva", "Manushya"}:
        gn = ("தேவ, மனித கணம்: மத்திமம், பொருந்தும்.", "Deva with Manushya: the middle grade, it passes.")
    elif gg == "Rakshasa":
        gn = ("ராட்சச கண மணமகன்: தமிழ் விதியில் பொருந்தும் (நூல்கள் வேறுபடலாம்).", "A Rakshasa groom: passes by the Tamil rule (sources differ).")
    else:
        gn = ("ராட்சச கண மணமகள், வேறு கண மணமகன்: பொருந்தாது.", "A Rakshasa bride with a non Rakshasa groom: it does not pass.")
    out["gana"] = gn[0] if ta else gn[1]
    yb, yg = nb["yoni"], ng["yoni"]
    if yb == yg:
        yn = (f"இருவருக்கும் {YONI_TA[yb]}: சிறந்தது.", f"Both {yb}: the best.")
    elif tuple(sorted((yb, yg))) in {tuple(sorted(p)) for p in YONI_ENEMIES}:
        yn = (f"{YONI_TA[yb]}, {YONI_TA[yg]} இயற்கைப் பகை: யோனிப் பொருத்தம் இல்லை.", f"{yb} and {yg} are natural enemies: yoni porutham fails.")
    else:
        yn = (f"{YONI_TA[yb]}, {YONI_TA[yg]}: பகை இல்லை, பொருந்தும்.", f"{yb} and {yg} are not enemies: it passes.")
    out["yoni"] = yn[0] if ta else yn[1]
    out["rajju"] = (("ஒரே ரஜ்ஜு: பல குடும்பங்கள் முடிவாகக் கொள்ளும் தடை." if ta else "Same rajju: the block many families treat as deciding.")
                    if nb["rajju"] == ng["rajju"] else ("வெவ்வேறு ரஜ்ஜு: பொருந்தும்." if ta else "Different rajju: it passes."))
    out["nadi"] = (("ஒரே நாடி: பாரம்பரியமாகத் தவிர்க்கப்படும்." if ta else "Same nadi: traditionally avoided.")
                   if nb["nadi"] == ng["nadi"] else ("வெவ்வேறு நாடி: பொருந்தும்." if ta else "Different nadi: it passes."))
    if nb["en"] == ng["en"]:
        out["star"] = ("ஒரே நட்சத்திரம்: பாதம் வேறாக இருந்தால் பல குடும்பங்கள் ஏற்கின்றன." if ta
                       else "Same birth star: many families accept it when the padas differ.")
    else:
        out["star"] = ("மேலே உள்ள பத்து பொருத்தங்களும் இந்த இரு நட்சத்திரங்களிலிருந்தே கணிக்கப்படுகின்றன." if ta
                       else "The ten checks above are all worked out from these two stars.")
    d7b, d7g = _nth(bc["lagna"]["rasi"], 7), _nth(gc["lagna"]["rasi"], 7)
    lagna_note = []
    if d7b == gc["lagna"]["rasi"] or d7b == gc["moon_rasi"]:
        lagna_note.append(("மணமகளின் 7ஆம் ராசி மணமகனின் லக்னம் அல்லது ராசி: நல்ல இணைப்பாகக் கருதப்படும்.",
                           "The bride's 7th sign is the groom's Lagna or Moon sign, read as a good link."))
    if d7g == bc["lagna"]["rasi"] or d7g == bc["moon_rasi"]:
        lagna_note.append(("மணமகனின் 7ஆம் ராசி மணமகளின் லக்னம் அல்லது ராசி: நல்ல இணைப்பாகக் கருதப்படும்.",
                           "The groom's 7th sign is the bride's Lagna or Moon sign, read as a good link."))
    if lagna_note:
        out["desc"] = " ".join(x[0] if ta else x[1] for x in lagna_note)
    return out


def short(text: str) -> str:
    """First sentence, for the narrow side by side cells."""
    for stop in (". ", "; "):
        i = text.find(stop)
        if 0 < i < 160:
            return text[:i + 1].rstrip(";") + ("" if text[i] == "." else ".")
    return text
