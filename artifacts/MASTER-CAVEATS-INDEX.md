# Master caveats index

Every module below has `research/`, `decisions/`, `tests/`, and `caveats/` as required by spec §7. This index is the platform-wide entry point.

See also [DATA-INVENTORY.md](DATA-INVENTORY.md) and [SOURCE-REGISTRY.md](SOURCE-REGISTRY.md) for the V1.1 table expansion.

| Module | Caveat log | Highest-severity open item |
|---|---|---|
| [ephemeris](ephemeris/caveats/anomalies-exceptions-caveats.md) | pyswisseph not built on this Windows host; DE421 + Lahiri polynomial | Swiss-vs-Lahiri-polynomial arcminutes |
| [nakshatra](nakshatra/caveats/anomalies-exceptions-caveats.md) | Gana/yoni/nadi/rajju tables compared; Rajju is the Tamil gate | Regional syllable variants |
| [grah_maitri](grah_maitri/caveats/anomalies-exceptions-caveats.md) | BPHS natural table; Rahu/Ketu omitted classically | Node friendship undefined |
| [panchangam](panchangam/caveats/anomalies-exceptions-caveats.md) | Sunrise-anchored five limbs; Tamil month = Sun rasi | Vakya vs Tirukanitha panchangam |
| [tamil_calendar](tamil_calendar/caveats/anomalies-exceptions-caveats.md) | 60 names from Kadavul/Wikipedia list; modern cycle starts Prabhava | Surya Siddhanta historically started Vijaya |
| [dasa](dasa/caveats/anomalies-exceptions-caveats.md) | Vimshottari 120y; year length 365.2422d | Balance MD must clip ADs, not rescale |
| [yoga](yoga/caveats/anomalies-exceptions-caveats.md) | Whole-sign association; bhanga checked | Neecha-bhanga clause lists vary |
| [dosha](dosha/caveats/anomalies-exceptions-caveats.md) | Chevvai bhanga from ≥3 traditions; Kaal Sarpa post-classical | Age-28 folk rule NOT applied |
| [porutham](porutham/caveats/anomalies-exceptions-caveats.md) | Versioned 10 vs 12 schema; Nadi Porutham ≠ Nadi Jothidam | 7th rasi is a **match**; Raman vasya default vs Tamil Libra/Scorpio split |
| [muhurtham](muhurtham/caveats/anomalies-exceptions-caveats.md) | Tarabalam + Chandrabalam; Aadi = cultural | Amrita Monday is **Mrigashira** (Revati is a stored variant); Sarvartha = Prokerala/Shubh cluster |
| [gochara](gochara/caveats/anomalies-exceptions-caveats.md) | Sade Sati 12/1/2 from natal Moon | Kandaka 7th variant not default |
| [kp](kp/caveats/anomalies-exceptions-caveats.md) | Placidus + Vimshottari subs; KP ayanamsa = Lahiri−6′ approx | Not commercial KP ayanamsa tables |
| [panchapakshi](panchapakshi/caveats/anomalies-exceptions-caveats.md) | Birth bird IJAMTES/Clickastro; hours reconstructed | AstroBhava bird map conflicts |
| [ashtakavarga](ashtakavarga/caveats/anomalies-exceptions-caveats.md) | Raman/BPHS tables; SAV always 337 | Patel/Aiyar recension not default |
| [shadbala](shadbala/caveats/anomalies-exceptions-caveats.md) | Six components V1; hora sub-angas incomplete | Not JHora-identical |
| [jaimini](jaimini/caveats/anomalies-exceptions-caveats.md) | 7-karaka default; 1/7 arudha exception applied | 8-karaka Rahu exception optional |
| [namakaranam](namakaranam/caveats/anomalies-exceptions-caveats.md) | Drik/common 108 syllables | Uttara Ashadha pada 1 **Be** (Drik) vs **Bhe** (Tempora variant) |
| [pariharam](pariharam/caveats/anomalies-exceptions-caveats.md) | Navagraha temple graph; gems only for functional benefics | Costly-remedy caveat mandatory |
| [nadi_tradition](nadi_tradition/caveats/anomalies-exceptions-caveats.md) | Educational only | **Never simulate a leaf** |
| [numerology](numerology/caveats/anomalies-exceptions-caveats.md) | Separate namespace | Do not blend with dasa |
| [vastu](vastu/caveats/anomalies-exceptions-caveats.md) | Separate namespace | Do not retrieve for jathagam |
| [varga](varga/caveats/anomalies-exceptions-caveats.md) | Parashara D2–D60 | Higher vargas need exact birth time |
| [terminology](terminology/caveats/anomalies-exceptions-caveats.md) | Alias table | Extend as new phrasings appear |
| [chart](chart/caveats/anomalies-exceptions-caveats.md) | Whole-sign Parashari; Placidus KP | High-latitude Placidus → Porphyry |

**User-facing platform caveats (always on):**

- Traditional interpretation, not scientifically validated prediction.
- Not medical, legal, or financial advice.
- Dosha schools disagree; cancellation is part of the rule, not an afterthought.
- Nadi Jothidam cannot be computed.
