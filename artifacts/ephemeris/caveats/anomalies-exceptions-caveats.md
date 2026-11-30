## Module: ephemeris
### Step: V1.1 sourced-table expansion
### Date: 2026-09-15

**Anomalies observed**
- [x] Skyfield DE421 + J2000 Lahiri polynomial. pyswisseph failed on Windows/MSVC.

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] - pyswisseph not compiled (MSVC). Arcminute drift vs Swiss/JHora is an open item.
- Pre-IST local mean time not reconstructed.
- Polar / high-latitude houses: Placidus → Porphyry fallback (KP module).


**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] - pyswisseph not compiled (MSVC). Arcminute drift vs Swiss/JHora is an open item.
- Pre-IST local mean time not reconstructed.
- Polar / high-latitude houses: Placidus → Porphyry fallback (KP module).


**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
