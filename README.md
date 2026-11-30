# Tamil Josiyam Engine

Deterministic Tamil Jyotisha calculation engine (Python) with a Streamlit UI.

**LLM does not compute positions, dasas, scores, or dates.** Those always come from this engine. Every yoga/dosha/porutham/muhurtham claim carries a `rule_id` with source provenance.

## Run

```bash
pip install -r requirements.txt
python -m pytest tests/ -v
streamlit run tamil_josiyam_app.py
```

First Skyfield run downloads `de421.bsp` (~17 MB, JPL).

## Architecture (spec §0 / §2.1)

1. **Calculation engine** — Skyfield DE421 + documented Lahiri ayanamsa, whole-sign Parashari charts, Placidus for KP, Vimshottari, panchangam, yogas, doshas with bhanga, versioned porutham, muhurtham, Panchapakshi, Jaimini karakas/arudha, Ashtakavarga, V1 Shadbala.
2. **Intent router** — terminology aliases, no LLM required.
3. **Explainer** — templates that cite `rule_id` + source. Does not invent numbers.
4. **RAG/LLM layer** — not wired in this V1 (spec: build calc first).

`pyswisseph` is the spec-preferred binding; it could not be compiled on this Windows host (MSVC). The engine uses JPL DE421 instead and prints that on every chart.

## Taxonomy (never blended)

- `tamil_josiyam/` — Jyotisha rules
- Nadi Jothidam — educational module only (never simulates a leaf)
- `related.py` — numerology + vastu, separate namespace

## Artifacts

See `artifacts/MASTER-CAVEATS-INDEX.md` and `artifacts/VERIFICATION-LOG.md` (six full verification passes).
