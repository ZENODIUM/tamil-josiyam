"""Tamil Josiyam Engine — deterministic calculation layer.

No LLM is used for positions, scores, dates, or rule firings.
Every numeric claim must come from this package.
"""

__version__ = "1.0.0"
TAXONOMY = {
    "jyotisha": "Tamil Jyotisha (core, deterministic-first)",
    "nadi_tradition": "Tamil Nadi Tradition (educational/reference only)",
    "related": "Related Tamil/Hindu systems (not blended into Jyotisha rules)",
}
