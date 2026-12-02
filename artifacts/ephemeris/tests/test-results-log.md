# Test results — ephemeris

Hooks: `tests/test_astronomy_golden.py` (precision), `tests/test_engine.py::test_india_independence_chart_signs`.

## 2026-11-30 audit calibration

Candidate ayanamsa models compared against Drik Panchang (New Delhi/Chennai, IST):

| Model | Sankranti error (9 events, 2024–2026) | Nakshatra end error |
|---|---|---|
| SE Lahiri (23.245525° @1956) + nutation | 4–11 min early | ≤1 min |
| SE Lahiri mean, no nutation | 8–10 min early | ≤1 min |
| Spica at 180° (true Chitra, catalog star) | 21–37 min early | ~2 min |
| **ICRC 23°15′00″ @1956 + IAU 1976 precession + nutation (default `lahiri`)** | **0–4 min** | **≤1 min** |

Tithi end times (ayanamsa-independent) matched Drik within 1 min, which confirms the
DE421 + Skyfield apparent-position pipeline itself.

Drik's displayed "Lahiri Ayanamsha" (e.g. 24.203049° on 14 Apr 2024) is ~13″ above the default
model's value at the same instant; event times still agree, so the display likely refers to a
different instant or convention. Not resolved.
