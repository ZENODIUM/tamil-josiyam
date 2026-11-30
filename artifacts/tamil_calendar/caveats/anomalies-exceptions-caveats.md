## Module: tamil_calendar
### Step: V1.1 sourced-table expansion
### Date: 2026-09-15

**Anomalies observed**
- [x] Solar month = sidereal Sun rasi. 60-year cycle Prabhava (Puthandu 1987) → Akshaya.

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] Surya Siddhanta historically started the 60-year list at Vijaya — do not mix epochs.

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] Surya Siddhanta historically started the 60-year list at Vijaya — do not mix epochs.

**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
