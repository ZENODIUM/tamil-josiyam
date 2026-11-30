## Module: panchangam
### Step: V1.1 sourced-table expansion
### Date: 2026-09-15

**Anomalies observed**
- [x] Five limbs sunrise-anchored. Tithi=(Moon−Sun)/12°. Yoga=(Sun+Moon)/13°20′. Karana=half-tithi.

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] Vakya panchangam still used in some Tamil households; numbers will differ by minutes. Not a bug in this engine.

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] Vakya panchangam still used in some Tamil households; numbers will differ by minutes. Not a bug in this engine.

**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
