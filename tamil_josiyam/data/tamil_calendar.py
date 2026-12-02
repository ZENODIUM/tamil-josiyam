"""Tamil solar calendar, 60-year Samvatsara, weekdays, tithi/yoga/karana names.

Sources:
- Wikipedia Tamil calendar (Kadavul Hindu Panchangam / Subramuniyaswami list)
- Tirukanitha Panchangam year-name list
- Surya Siddhanta sexagenary cycle (note: SS historically started at Vijaya, modern Tamil starts Prabhava)
- Calendar Reform Committee / Rashtriya Panchang for solar-month = Sun-in-rasi
- Classical panchanga: tithi = (Moon-Sun)/12°, yoga = (Sun+Moon)/13°20', karana = half-tithi
"""

from __future__ import annotations

TAMIL_WEEKDAYS = [
    {"en": "Monday", "ta": "திங்கட்கிழமை", "lord": "Moon"},
    {"en": "Tuesday", "ta": "செவ்வாய்க்கிழமை", "lord": "Mars"},
    {"en": "Wednesday", "ta": "புதன்கிழமை", "lord": "Mercury"},
    {"en": "Thursday", "ta": "வியாழக்கிழமை", "lord": "Jupiter"},
    {"en": "Friday", "ta": "வெள்ளிக்கிழமை", "lord": "Venus"},
    {"en": "Saturday", "ta": "சனிக்கிழமை", "lord": "Saturn"},
    {"en": "Sunday", "ta": "ஞாயிற்றுக்கிழமை", "lord": "Sun"},
]

# Prabhava cycle year 1 = Tamil year beginning ~14 Apr 1987
SAMVATSARA = [
    ("பிரபவ", "Prabhava"), ("விபவ", "Vibhava"), ("சுக்ல", "Sukla"),
    ("பிரமோதூத", "Pramoduta"), ("பிரசோற்பத்தி", "Prajotpatti"), ("ஆங்கீரச", "Angirasa"),
    ("ஸ்ரீமுக", "Srimukha"), ("பவ", "Bhava"), ("யுவ", "Yuva"), ("தாது", "Dhatu"),
    ("ஈஸ்வர", "Ishvara"), ("வெகுதானிய", "Vehudanya"), ("பிரமாதி", "Pramadi"),
    ("விக்ரம", "Vikrama"), ("விஷு", "Vishu"), ("சித்திரபானு", "Chitrabhanu"),
    ("சுபானு", "Subhanu"), ("தாரண", "Tarana"), ("பார்த்திப", "Parthiba"),
    ("விய", "Viya"), ("சர்வஜித்", "Sarvajit"), ("சர்வதாரி", "Sarvadhari"),
    ("விரோதி", "Virodhi"), ("விக்ருதி", "Vikruti"), ("கர", "Khara"),
    ("நந்தன", "Nandana"), ("விஜய", "Vijaya"), ("ஜய", "Jaya"),
    ("மன்மத", "Manmatha"), ("துன்முகி", "Dunmuki"), ("ஹேவிளம்பி", "Hevilambi"),
    ("விளம்பி", "Vilambi"), ("விகாரி", "Vikari"), ("சார்வரி", "Sarvari"),
    ("பிலவ", "Plava"), ("சுபகிருது", "Subhakrit"), ("சோபகிருது", "Sobhakrit"),
    ("க்ரோதி", "Krodhi"), ("விசுவாவசு", "Visvavasu"), ("பராபவ", "Parabhava"),
    ("பிலவங்க", "Plavanga"), ("கீலக", "Kilaka"), ("சௌம்ய", "Saumya"),
    ("சாதாரண", "Sadharana"), ("விரோதிகிருது", "Virodhikrit"), ("பரிதாபி", "Paritapi"),
    ("பிரமாதீச", "Pramadisa"), ("ஆனந்த", "Ananda"), ("ராக்ஷச", "Rakshasa"),
    ("நள", "Nala"), ("பிங்கள", "Pingala"), ("காளயுக்தி", "Kalayukti"),
    ("சித்தார்த்தி", "Siddharthi"), ("ரௌத்திரி", "Raudri"), ("துன்மதி", "Dunmati"),
    ("துந்துபி", "Dundubhi"), ("ருத்ரோத்காரி", "Rudhrodgari"), ("ரக்தாட்சி", "Raktakshi"),
    ("க்ரோதன", "Krodhana"), ("அட்சய", "Akshaya"),
]

# Epoch: Tamil year whose Puthandu is 14 Apr 1987 = Prabhava (index 0)
PRABHAVA_GREGORIAN = 1987

TITHI_NAMES = [
    "Prathama", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashthi",
    "Saptami", "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi",
    "Trayodashi", "Chaturdashi", "Purnima/Amavasya",
]
TITHI_TAMIL = [
    "பிரதமை", "துவிதியை", "திருதியை", "சதுர்த்தி", "பஞ்சமி", "ஷஷ்டி",
    "சப்தமி", "அஷ்டமி", "நவமி", "தசமி", "ஏகாதசி", "துவாதசி",
    "திரயோதசி", "சதுர்த்தசி", "பௌர்ணமி/அமாவாசை",
]
RIKTA_TITHIS = {4, 9, 14}  # Chaturthi, Navami, Chaturdashi

YOGA_NAMES = [
    "Vishkambha", "Priti", "Ayushman", "Saubhagya", "Shobhana", "Atiganda",
    "Sukarma", "Dhriti", "Shula", "Ganda", "Vriddhi", "Dhruva", "Vyaghata",
    "Harshana", "Vajra", "Siddhi", "Vyatipata", "Variyan", "Parigha", "Shiva",
    "Siddha", "Sadhya", "Shubha", "Shukla", "Brahma", "Indra", "Vaidhriti",
]
INAUSPICIOUS_YOGAS = {
    "Vyatipata", "Vaidhriti", "Parigha", "Vajra", "Vyaghata",
    "Shula", "Ganda", "Atiganda", "Vishkambha",
}

KARANA_SEQUENCE = [
    "Bava", "Balava", "Kaulava", "Taitila", "Garija", "Vanija", "Vishti",
]  # repeating for tithis 1-14; tithi 15/30 special
KARANA_FIXED_KRISHNA15 = ["Shakuni", "Chatushpada", "Naga"]  # last three of dark fortnight
KARANA_FIXED_SHUKLA1 = ["Kimstughna"]  # first of bright fortnight
VISHTI_BHADRA = "Vishti"

# Tamil names as printed in Tamil panchangams.
YOGA_TAMIL = dict(zip(YOGA_NAMES, [
    "விஷ்கம்பம்", "ப்ரீதி", "ஆயுஷ்மான்", "சௌபாக்கியம்", "சோபனம்", "அதிகண்டம்",
    "சுகர்மம்", "திருதி", "சூலம்", "கண்டம்", "விருத்தி", "துருவம்", "வியாகாதம்",
    "ஹர்ஷணம்", "வஜ்ரம்", "சித்தி", "வியதீபாதம்", "வரியான்", "பரிகம்", "சிவம்",
    "சித்தம்", "சாத்தியம்", "சுபம்", "சுக்லம்", "பிரம்மம்", "ஐந்திரம்", "வைதிருதி",
]))
KARANA_TAMIL = {
    "Bava": "பவம்", "Balava": "பாலவம்", "Kaulava": "கௌலவம்", "Taitila": "தைதுலம்",
    "Garija": "கரசை", "Vanija": "வணிசை", "Vishti": "பத்திரை (விஷ்டி)", "Shakuni": "சகுனி",
    "Chatushpada": "சதுஷ்பாதம்", "Naga": "நாகவம்", "Kimstughna": "கிம்ஸ்துக்னம்",
}

# Daylight eighths (1-indexed). Sources: Drik Panchang, PanchangTime, Tamil panchangam.
RAHU_KALAM_PART = {6: 8, 0: 2, 1: 7, 2: 5, 3: 6, 4: 4, 5: 3}  # weekday() -> part
YAMAGANDAM_PART = {6: 5, 0: 4, 1: 3, 2: 2, 3: 1, 4: 7, 5: 6}
GULIKA_PART = {6: 7, 0: 6, 1: 5, 2: 4, 3: 3, 4: 2, 5: 1}

CULTURAL_MONTH_NOTES = {
    "Aadi": {
        "label": "cultural_convention",
        "text_en": "Weddings are commonly avoided in Aadi month in Tamil Nadu; this is a community convention, not a single classical shastra verse.",
        "text_ta": "ஆடி மாதத்தில் திருமணம் தவிர்க்கும் வழக்கம் தமிழகத்தில் பரவலாக உள்ளது; இது சமூக வழக்கம்.",
    },
    "Margazhi": {
        "label": "cultural_convention",
        "text_en": "Margazhi is favoured for devotion (Andal Tiruppavai, Vaikuntha Ekadasi) rather than worldly auspicious starts in many Tamil households.",
        "text_ta": "மார்கழி பக்திக்கு உகந்ததாகக் கருதப்படுகிறது.",
    },
    "Panguni": {
        "label": "cultural_convention",
        "text_en": "Panguni Uthiram is a preferred marriage/divine wedding festival period in many Tamil traditions.",
        "text_ta": "பங்குனி உத்திரம் திருமண/திருக் கல்யாணத்திற்கு உகந்த நாளாகக் கொண்டாடப்படுகிறது.",
    },
    "Karthigai": {
        "label": "cultural_convention",
        "text_en": "Karthigai Deepam is a major Tamil festival month; Karthigai pournami is widely observed.",
        "text_ta": "கார்த்திகை தீபம் முக்கியத் திருவிழா.",
    },
    "Thai": {
        "label": "cultural_convention",
        "text_en": "Thai Pongal / harvest; Thai is generally treated as auspicious for new beginnings.",
        "text_ta": "தை பொங்கல்; புதிய தொடக்கங்களுக்கு உகந்ததாகக் கருதப்படுகிறது.",
    },
}

SEASONS = [
    ("இளவேனில்", "Ila-venil", ["Chithirai", "Vaikasi"]),
    ("முதுவேனில்", "Mudhu-venil", ["Aani", "Aadi"]),
    ("கார்", "Kar", ["Avani", "Purattasi"]),
    ("குளிர்", "Kulir", ["Aippasi", "Karthigai"]),
    ("முன்பனி", "Mun-pani", ["Margazhi", "Thai"]),
    ("பின்பனி", "Pin-pani", ["Maasi", "Panguni"]),
]


def samvatsara_for_tamil_year_start(gregorian_year_of_puthandu: int) -> dict:
    idx = (gregorian_year_of_puthandu - PRABHAVA_GREGORIAN) % 60
    ta, en = SAMVATSARA[idx]
    return {"index": idx + 1, "tamil": ta, "en": en, "puthandu_year": gregorian_year_of_puthandu}
