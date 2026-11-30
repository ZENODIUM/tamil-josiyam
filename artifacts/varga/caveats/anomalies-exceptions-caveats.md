## Module: varga
### Step: V1.1 sourced-table expansion
### Date: 2026-09-15

**Anomalies observed**
- [x] Parashara D9 movable-from-self / fixed-from-9th / dual-from-5th.

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] Higher vargas without exact time are labelled low confidence.

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] Higher vargas without exact time are labelled low confidence.

**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
