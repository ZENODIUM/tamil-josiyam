## Module: chart
### Step: V1.1 sourced-table expansion
### Date: 2026-09-15

**Anomalies observed**
- [x] Whole-sign Parashari. Placidus stored for KP/Bhava Chalit. South Indian SVG sign-fixed.

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] Birth-time unknown: still compute but flag.

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] Birth-time unknown: still compute but flag.

**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
