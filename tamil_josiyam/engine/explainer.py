"""Template explainer: Tamil/English/Tanglish from rule firings. No invented numbers."""

from __future__ import annotations

from tamil_josiyam.data.rules_catalog import RULES


def explain_firings(firings: list, lang: str = "en") -> list[dict]:
    out = []
    for f in firings:
        rid = f["rule_id"] if isinstance(f, dict) else f.rule_id
        fired = f["fired"] if isinstance(f, dict) else f.fired
        details = f["details"] if isinstance(f, dict) else f.details
        cancelled = f.get("cancelled", False) if isinstance(f, dict) else f.cancelled
        rule = RULES.get(rid)
        if not rule:
            out.append({"rule_id": rid, "text": f"Rule {rid} fired={fired}.", "citation": rid})
            continue
        if lang == "ta":
            text = (
                f"{'விதி இயங்கியது' if fired else 'விதி இயங்கவில்லை'}: {rule.interpretation} "
                f"(ஆதாரம்: {rule.source})."
            )
        elif lang == "tanglish":
            text = (
                f"{'Rule fired' if fired else 'Rule did not fire'}: {rule.interpretation} "
                f"— source {rule.source}, confidence {rule.confidence}."
            )
        else:
            text = (
                f"{'Fired' if fired else 'Not fired'}: {rule.interpretation} "
                f"[source: {rule.source} / {rule.source_passage}; confidence: {rule.confidence}]"
            )
        if cancelled:
            text += " CANCELLED by a cancellation clause — do not report as active."
        out.append({
            "rule_id": rid,
            "fired": fired,
            "cancelled": cancelled,
            "text": text,
            "confidence": rule.confidence,
            "source": rule.source,
            "details": details,
        })
    return out


DISCLAIMER_EN = (
    "Traditional Tamil Jyotisha interpretation, not scientifically validated prediction. "
    "Not medical, legal, or financial advice. Health output must never override professional care."
)
DISCLAIMER_TA = (
    "இது பாரம்பரிய தமிழ் ஜோதிட விளக்கம்; அறிவியல் ரீதியாக நிரூபிக்கப்பட்ட எதிர்காலக் கணிப்பு அல்ல. "
    "மருத்துவ/சட்ட/நிதி ஆலோசனை அல்ல."
)
