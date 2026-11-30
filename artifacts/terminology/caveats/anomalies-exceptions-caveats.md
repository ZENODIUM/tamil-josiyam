## Module: terminology
### Step: V1.1 sourced-table expansion
### Date: 2026-09-15

**Anomalies observed**
- [x] Canonical IDs + Tamil/English/Tanglish aliases. Intent router is classification only.

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] Substring folding can over-match short tokens — review if false positives appear.

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] Substring folding can over-match short tokens — review if false positives appear.

**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
