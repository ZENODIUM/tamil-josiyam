"""Tables from the Brihat Jataka of Varahamihira, tr. N. Chidambaram Aiyar, 2nd ed., Madras 1905.

Read from the archive.org scan: https://archive.org/stream/brihatjataka00varaiala/brihatjataka00varaiala_djvu.txt

  ch. II st. 5, 12, 14   planet colour, deity, direction, metal, season, taste
  ch. X  st. 1 to 3      source of wealth and means of livelihood ("On Avocation")
  ch. XVI st. 1 to 14    births in each nakshatra
  ch. XVII st. 1 to 13   the Moon in each sign

The trait lists keep the text's meaning in plain modern words. Lines that are caste
based, sexual, criminal or about body defects are left out on purpose, and strict
warnings are kept as gentle "watch" points. The UI says so next to the readings.
"""

from __future__ import annotations

SOURCE = "Brihat Jataka (Varahamihira), tr. N. Chidambaram Aiyar, Madras 1905"
SOURCE_URL = "https://archive.org/stream/brihatjataka00varaiala/brihatjataka00varaiala_djvu.txt"

# ---------------------------------------------------------------- ch. XVI: birth star
# star: (stanza, good en, good ta, watch en, watch ta)
STAR_TRAITS: dict[str, tuple] = {
    "Ashwini": (1, ["likes to look good", "pleasant appearance", "popular", "skilled at work", "intelligent"],
                ["அழகாக இருக்க விரும்புவார்", "இனிய தோற்றம்", "பலருக்குப் பிடித்தவர்", "வேலையில் திறமை", "புத்திசாலி"], [], []),
    "Bharani": (1, ["finishes what they start", "truthful", "healthy", "capable", "not easily pulled down by grief"],
                ["எடுத்த வேலையை முடிப்பார்", "உண்மை பேசுபவர்", "நல்ல உடல்நலம்", "திறமையானவர்", "துக்கத்தில் எளிதில் விழாதவர்"], [], []),
    "Krittika": (2, ["bright presence", "becomes widely known", "enjoys good food"],
                 ["பிரகாசமான தோற்றம்", "பரவலான புகழ்", "நல்ல உணவை விரும்புவார்"], ["eating too much"], ["அதிகம் உண்பது"]),
    "Rohini": (2, ["truthful", "does not want what belongs to others", "clean habits", "sweet speech", "firm views", "pleasant appearance"],
               ["உண்மை பேசுபவர்", "பிறர் பொருளை விரும்பாதவர்", "சுத்தமான பழக்கம்", "இனிய பேச்சு", "உறுதியான கருத்து", "இனிய தோற்றம்"], [], []),
    "Mrigashira": (3, ["capable", "good speaker", "active", "can become well off"],
                   ["திறமையானவர்", "நன்றாகப் பேசுபவர்", "சுறுசுறுப்பு", "செல்வம் சேரும்"],
                   ["changing views often", "being timid"], ["கருத்தை அடிக்கடி மாற்றுவது", "தயக்கம்"]),
    "Ardra": (3, [], [],
              ["a quick temper", "keeping one's word", "remembering help received"],
              ["விரைவான கோபம்", "சொன்ன சொல்லைக் காப்பது", "பெற்ற உதவியை மறக்காமல் இருப்பது"]),
    "Punarvasu": (4, ["devout", "patient", "content with small things", "good natured", "calm", "lives comfortably"],
                  ["பக்தி உள்ளவர்", "பொறுமை", "சிறியதிலும் திருப்தி", "நல்ல குணம்", "அமைதி", "வசதியான வாழ்க்கை"],
                  ["health", "fixed or mistaken views"], ["உடல்நலம்", "பிடிவாதமான தவறான கருத்து"]),
    "Pushya": (5, ["self controlled", "liked by people", "learned", "well off", "charitable"],
               ["சுயக் கட்டுப்பாடு", "மக்களுக்குப் பிடித்தவர்", "கற்றவர்", "செல்வம்", "தான தர்மம்"], [], []),
    "Ashlesha": (5, [], [],
                 ["honesty in dealings", "caring about others' work", "being grateful"],
                 ["கொடுக்கல் வாங்கலில் நேர்மை", "பிறர் வேலையிலும் அக்கறை", "நன்றியுணர்வு"]),
    "Magha": (6, ["many helpers", "wealthy", "comfortable", "honours God and the ancestors", "takes up big work"],
              ["பல உதவியாளர்கள்", "செல்வந்தர்", "வசதி", "தெய்வம், முன்னோரை வணங்குபவர்", "பெரிய காரியங்களைச் செய்பவர்"], [], []),
    "Purva Phalguni": (6, ["sweet speech", "generous", "pleasant appearance", "likes to travel", "may serve the government or people in power"],
                       ["இனிய பேச்சு", "தாராள குணம்", "இனிய தோற்றம்", "பயணம் பிடிக்கும்", "அரசு அல்லது அதிகாரம் உள்ளவரிடம் பணி"], [], []),
    "Uttara Phalguni": (7, ["liked by people", "earns through learning", "comfortable life"],
                        ["மக்களுக்குப் பிடித்தவர்", "கல்வியால் சம்பாதிப்பவர்", "வசதியான வாழ்க்கை"], [], []),
    "Hasta": (7, ["active", "resourceful"], ["சுறுசுறுப்பு", "வழி கண்டுபிடிப்பவர்"],
              ["being too hard on others", "drinking"], ["பிறரிடம் கடுமை", "மதுப் பழக்கம்"]),
    "Chitra": (8, ["loves colourful clothes and flowers", "beautiful eyes", "good looks"],
               ["வண்ண உடை, பூக்கள் விருப்பம்", "அழகான கண்கள்", "அழகிய தோற்றம்"], [], []),
    "Swati": (8, ["gentle", "self controlled", "skilled in trade", "kind", "sweet speech", "charitable"],
              ["மென்மையானவர்", "சுயக் கட்டுப்பாடு", "வியாபாரத் திறமை", "இரக்கம்", "இனிய பேச்சு", "தான தர்மம்"], [], []),
    "Vishakha": (9, ["bright", "speaks clearly", "good at earning"], ["பிரகாசம்", "தெளிவான பேச்சு", "சம்பாதிக்கும் திறமை"],
                 ["envy", "being tight with money", "starting quarrels"], ["பொறாமை", "கஞ்சத்தனம்", "சண்டை மூட்டுவது"]),
    "Anuradha": (9, ["well off", "may live in another country", "likes to travel"],
                 ["செல்வம்", "வெளிநாட்டில் வாழலாம்", "பயணம் பிடிக்கும்"], ["going hungry is hard for them"], ["பசி தாங்க முடியாது"]),
    "Jyeshtha": (10, ["a few close friends", "very cheerful", "virtuous"], ["சில நெருங்கிய நண்பர்கள்", "மிக மகிழ்ச்சியானவர்", "நல்லொழுக்கம்"],
                 ["a quick temper"], ["விரைவான கோபம்"]),
    "Mula": (10, ["proud", "well off", "happy", "does not wish harm on others", "firm views", "enjoys comfort"],
             ["தன்மானம்", "செல்வம்", "மகிழ்ச்சி", "பிறருக்குத் தீங்கு நினைக்காதவர்", "உறுதியான கருத்து", "வசதியை விரும்புவார்"], [], []),
    "Purva Ashadha": (11, ["a pleasing spouse", "proud", "loyal to friends"],
                      ["இனிய வாழ்க்கைத் துணை", "தன்மானம்", "நண்பர்களிடம் பற்று"], [], []),
    "Uttara Ashadha": (11, ["humble", "knows right from wrong", "many friends", "grateful", "liked by people"],
                       ["பணிவு", "நன்மை தீமை அறிந்தவர்", "பல நண்பர்கள்", "நன்றியுணர்வு", "மக்களுக்குப் பிடித்தவர்"], [], []),
    "Shravana": (12, ["prosperous", "learned", "a generous minded spouse", "well off", "widely known"],
                 ["வளமான வாழ்க்கை", "கற்றவர்", "தாராள மனமுள்ள வாழ்க்கைத் துணை", "செல்வம்", "பரவலான புகழ்"], [], []),
    "Dhanishta": (12, ["generous", "well off", "brave", "loves music"], ["தாராள குணம்", "செல்வம்", "வீரம்", "இசை விருப்பம்"],
                  ["swinging to being tight with money"], ["சில நேரம் கஞ்சத்தனம்"]),
    "Shatabhisha": (13, ["truthful", "overcomes rivals", "independent ways"], ["உண்மை பேசுபவர்", "எதிரிகளை வெல்பவர்", "சுதந்திரமான வழி"],
                    ["harsh words", "acting without thinking", "sorrow"], ["கடும் சொல்", "யோசிக்காமல் செயல்படுவது", "துக்கம்"]),
    "Purva Bhadrapada": (13, ["speaks clearly", "trusts the spouse with money"], ["தெளிவான பேச்சு", "பணத்தை வாழ்க்கைத் துணையிடம் நம்பி ஒப்படைப்பவர்"],
                         ["sorrow", "being tight with money"], ["துக்கம்", "கஞ்சத்தனம்"]),
    "Uttara Bhadrapada": (14, ["good speaker", "happy", "children and grandchildren", "overcomes rivals", "virtuous"],
                          ["நன்றாகப் பேசுபவர்", "மகிழ்ச்சி", "பிள்ளைகள், பேரப்பிள்ளைகள்", "எதிரிகளை வெல்பவர்", "நல்லொழுக்கம்"], [], []),
    "Revati": (14, ["well formed", "liked by all", "brave", "does not want others' things", "well off"],
               ["நல்ல உடலமைப்பு", "எல்லோருக்கும் பிடித்தவர்", "வீரம்", "பிறர் பொருளை விரும்பாதவர்", "செல்வம்"], [], []),
}

# ---------------------------------------------------------------- ch. XVII: Moon sign
MOON_SIGN_TRAITS: dict[str, tuple] = {
    "Aries": (1, ["travels", "forgives quickly", "enjoys competition", "proud", "likes simple vegetable food"],
              ["பயணம்", "விரைவில் மன்னிப்பவர்", "போட்டியை விரும்புவார்", "தன்மானம்", "எளிய காய்கறி உணவு விருப்பம்"],
              ["money that does not stay", "weak knees"], ["நிலைக்காத செல்வம்", "முழங்கால் பலவீனம்"]),
    "Taurus": (2, ["pleasant appearance", "graceful walk", "generous", "has influence", "happier in middle and later life"],
               ["இனிய தோற்றம்", "அழகான நடை", "தாராள குணம்", "செல்வாக்கு", "நடுத்தர, முதிய வயதில் அதிக மகிழ்ச்சி"],
               ["a harder start in youth"], ["இளமையில் சற்றுக் கடினம்"]),
    "Gemini": (3, ["witty", "sweet speech", "learned", "a good go between", "loves music and dance"],
               ["நகைச்சுவை", "இனிய பேச்சு", "கற்றவர்", "நல்ல தூதுவர்", "இசை, நடனம் விருப்பம்"], [], []),
    "Cancer": (4, ["a good friend", "interest in astrology", "walks fast", "loves water and forests"],
               ["நல்ல நண்பர்", "ஜோதிட ஆர்வம்", "வேகமான நடை", "நீர், காடு விருப்பம்"],
               ["money that rises and falls like the Moon"], ["சந்திரனைப் போல ஏறி இறங்கும் செல்வம்"]),
    "Leo": (5, ["bold", "proud", "loves forests and hills", "close to the mother"],
            ["துணிச்சல்", "தன்மானம்", "காடு, மலை விருப்பம்", "தாயிடம் பற்று"], ["a quick temper"], ["விரைவான கோபம்"]),
    "Virgo": (6, ["modest", "soft speech", "truthful", "skilled in dance, music, painting and writing", "learned", "may live abroad"],
              ["அடக்கம்", "மென்மையான பேச்சு", "உண்மை பேசுபவர்", "நடனம், இசை, ஓவியம், எழுத்தில் திறமை", "கற்றவர்", "வெளிநாட்டில் வாழலாம்"], [], []),
    "Libra": (7, ["respects God and the learned", "intelligent", "does not covet", "travels", "good at trade", "well off"],
              ["தெய்வம், கற்றோரை மதிப்பவர்", "புத்திசாலி", "பேராசை இல்லாதவர்", "பயணம்", "வியாபாரத் திறமை", "செல்வம்"],
              ["health", "friction with relatives"], ["உடல்நலம்", "உறவினருடன் மனக்கசப்பு"]),
    "Scorpio": (8, ["respected by people in power", "keeps things private"], ["அதிகாரம் உள்ளவர்களால் மதிக்கப்படுவார்", "விஷயங்களை ரகசியமாக வைப்பவர்"],
                ["health in childhood", "distance from parents or teachers", "being straightforward"],
                ["சிறு வயதில் உடல்நலம்", "பெற்றோர், ஆசிரியரிடமிருந்து விலகல்", "நேர்மையாகப் பேசுவது"]),
    "Sagittarius": (9, ["inherits from the father", "generous", "a writer", "strong", "good speaker", "fine arts", "won over by kindness, not force"],
                    ["தந்தை சொத்து வரும்", "தாராள குணம்", "எழுத்தாளர்", "வலிமை", "நன்றாகப் பேசுபவர்", "நுண்கலை", "அன்புக்கு மட்டுமே பணிவார்"], [], []),
    "Capricorn": (10, ["devoted to spouse and children", "quick to understand", "a writer", "travels"],
                  ["வாழ்க்கைத் துணை, பிள்ளைகளிடம் பற்று", "விரைவில் புரிந்துகொள்பவர்", "எழுத்தாளர்", "பயணம்"],
                  ["slowness at work", "the cold", "being tight with money"], ["வேலையில் மெதுவு", "குளிர் தாங்காது", "கஞ்சத்தனம்"]),
    "Aquarius": (11, ["loyal to friends", "loves flowers and perfumes", "tall and strong"],
                 ["நண்பர்களிடம் பற்று", "பூ, வாசனைப் பொருள் விருப்பம்", "உயரம், வலிமை"],
                 ["wanting what others have"], ["பிறர் பொருளை விரும்புவது"]),
    "Pisces": (12, ["works with goods from the sea", "loves the spouse and good clothes", "pleasant looks", "finds hidden wealth", "well off", "learned"],
               ["கடல் பொருள் வியாபாரம்", "வாழ்க்கைத் துணை, நல்ல உடை விருப்பம்", "இனிய தோற்றம்", "மறைந்த செல்வம் கிடைக்கும்", "செல்வம்", "கற்றவர்"], [], []),
}

# ---------------------------------------------------------------- ch. X: livelihood
# planet: (text en, text ta, today en, today ta); st. 2 Sun to Mercury, st. 3 Jupiter to Saturn
LIVELIHOOD: dict[str, tuple] = {
    "Sun": ("perfumes, gold, woollen cloth, medicines and treating the sick",
            "வாசனைப் பொருள், தங்கம், கம்பளி, மருந்து, நோயாளிகளுக்குச் சிகிச்சை",
            "medicine and health care, government work, gold and jewellery",
            "மருத்துவம், அரசுப் பணி, தங்கம், நகை"),
    "Moon": ("farming, produce from water such as pearls, coral and conch, and work through women",
             "விவசாயம், முத்து, பவளம், சங்கு போன்ற நீர்ப் பொருள், பெண்கள் மூலம் வேலை",
             "farming and food, water related trade, hospitality, working with or for women",
             "விவசாயம், உணவு, நீர் சார்ந்த வியாபாரம், விருந்தோம்பல், பெண்களுடன் அல்லது பெண்களுக்கான வேலை"),
    "Mars": ("metals and minerals, fire, weapons and bold deeds",
             "உலோகம், கனிமம், நெருப்பு, ஆயுதம், துணிச்சலான செயல்",
             "engineering and machines, police or army, fire and energy work, mining",
             "பொறியியல், இயந்திரம், காவல் அல்லது ராணுவம், நெருப்பு, ஆற்றல் சார்ந்த வேலை, சுரங்கம்"),
    "Mercury": ("writing, accounts and various handicrafts",
                "எழுத்து, கணக்கு, பலவிதக் கைவினை",
                "writing, accounting, office and computer work, crafts",
                "எழுத்து, கணக்கியல், அலுவலகம், கணினி வேலை, கைவினை"),
    "Jupiter": ("the learned and the temples, mines, and good works",
                "கற்றோர், கோயில்கள், சுரங்கம், நற்காரியங்கள்",
                "teaching, religion, law and advice, charity and service",
                "கற்பித்தல், மதம், சட்டம், ஆலோசனை, தொண்டு"),
    "Venus": ("gems, silver and other metals, cows and buffaloes",
              "ரத்தினம், வெள்ளி முதலிய உலோகம், பசு, எருமை",
              "jewellery and luxury goods, dairy, beauty and the arts",
              "நகை, ஆடம்பரப் பொருள், பால் பண்ணை, அழகு, கலை"),
    "Saturn": ("hard physical work and carrying loads",
               "கடின உடல் உழைப்பு, சுமை தூக்குதல்",
               "construction, transport and logistics, labour heavy industries, steady service",
               "கட்டுமானம், போக்குவரத்து, உழைப்பு மிகுந்த தொழில், நிலையான சேவை"),
}

# ch. X st. 1: a planet in the 10th from Lagna or the Moon shows who the wealth comes through
WEALTH_FROM: dict[str, tuple[str, str]] = {
    "Sun": ("the father", "தந்தை"), "Moon": ("the mother", "தாய்"), "Mars": ("rivals and competition", "போட்டி, எதிரிகள்"),
    "Mercury": ("friends", "நண்பர்கள்"), "Jupiter": ("brothers", "சகோதரர்கள்"), "Venus": ("the spouse", "வாழ்க்கைத் துணை"),
    "Saturn": ("people who work under you", "உங்கள் கீழ் வேலை செய்பவர்கள்"),
}

# ---------------------------------------------------------------- ch. II: planet associations
# planet: colour (st. 5), deity (st. 5), direction (st. 5), metal (st. 12), season (st. 12), taste (st. 14)
PLANET_THINGS: dict[str, dict[str, tuple[str, str]]] = {
    "Sun": {"colour": ("copper red", "செம்பு நிறம்"), "deity": ("Agni", "அக்னி"), "direction": ("east", "கிழக்கு"),
            "metal": ("copper", "செம்பு"), "season": ("Greeshma, May to June", "கிரீஷ்ம ருது, மே முதல் ஜூன்"), "taste": ("pungent", "காரம்")},
    "Moon": {"colour": ("white", "வெள்ளை"), "deity": ("Varuna", "வருணன்"), "direction": ("north west", "வடமேற்கு"),
             "metal": ("gems", "ரத்தினம்"), "season": ("Varsha, July to August", "வர்ஷ ருது, ஜூலை முதல் ஆகஸ்ட்"), "taste": ("salt", "உப்பு")},
    "Mars": {"colour": ("red", "சிவப்பு"), "deity": ("Subrahmanya", "சுப்பிரமணியர்"), "direction": ("south", "தெற்கு"),
             "metal": ("gold", "தங்கம்"), "season": ("Greeshma, May to June", "கிரீஷ்ம ருது, மே முதல் ஜூன்"), "taste": ("astringent", "துவர்ப்பு")},
    "Mercury": {"colour": ("green, like young grass", "இளம் புல் போன்ற பச்சை"), "deity": ("Vishnu", "விஷ்ணு"), "direction": ("north", "வடக்கு"),
                "metal": ("brass", "பித்தளை"), "season": ("Sarat, September to October", "சரத் ருது, செப்டம்பர் முதல் அக்டோபர்"), "taste": ("mixed", "கலவை")},
    "Jupiter": {"colour": ("yellow, like molten gold", "உருகிய தங்கம் போன்ற மஞ்சள்"), "deity": ("Indra", "இந்திரன்"), "direction": ("north east", "வடகிழக்கு"),
                "metal": ("silver", "வெள்ளி"), "season": ("Hemanta, November to December", "ஹேமந்த ருது, நவம்பர் முதல் டிசம்பர்"), "taste": ("sweet", "இனிப்பு")},
    "Venus": {"colour": ("many colours mixed", "பல வண்ணக் கலவை"), "deity": ("Indrani", "இந்திராணி"), "direction": ("south east", "தென்கிழக்கு"),
              "metal": ("pearls", "முத்து"), "season": ("Vasanta, March to April", "வசந்த ருது, மார்ச் முதல் ஏப்ரல்"), "taste": ("sour", "புளிப்பு")},
    "Saturn": {"colour": ("black", "கருப்பு"), "deity": ("Brahma", "பிரம்மா"), "direction": ("west", "மேற்கு"),
               "metal": ("iron", "இரும்பு"), "season": ("Sisira, January to February", "சிசிர ருது, ஜனவரி முதல் பிப்ரவரி"), "taste": ("bitter", "கசப்பு")},
}

# The day each planet rules (vara). Standard weekday order; not from Brihat Jataka ch. II.
PLANET_DAY = {"Sun": ("Sunday", "ஞாயிறு"), "Moon": ("Monday", "திங்கள்"), "Mars": ("Tuesday", "செவ்வாய்"),
              "Mercury": ("Wednesday", "புதன்"), "Jupiter": ("Thursday", "வியாழன்"), "Venus": ("Friday", "வெள்ளி"),
              "Saturn": ("Saturday", "சனி")}
