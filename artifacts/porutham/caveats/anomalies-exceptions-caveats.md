## Module: porutham
### Step: V1.1 sourced-table expansion
### Date: 2026-09-15

**Anomalies observed**
- [x] Versioned tamil_10_standard_v1 vs extended_12_v1. 7th rasi is a match. Vasya Raman default + Tamil table.

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] MarriageLife.in adds Virgo under Libra (closer to Raman) — stored as TAMIL_VASYA_LIBRA_INCLUDES_VIRGO, not default Tamil table.

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] MarriageLife.in adds Virgo under Libra (closer to Raman) — stored as TAMIL_VASYA_LIBRA_INCLUDES_VIRGO, not default Tamil table.

**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
