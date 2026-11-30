"""Rule provenance schema (spec §2.2) and shared result types."""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any, Literal

Confidence = Literal["high", "medium", "low"]
TaxonomyBranch = Literal["jyotisha", "nadi_tradition", "related"]


@dataclass
class Rule:
    rule_id: str
    domain: str
    tradition: str
    conditions: list[str]
    interpretation: str
    source: str
    source_passage: str
    confidence: Confidence
    version: str = "1.0"
    last_reviewed: str = "2026-09-15"
    exceptions: list[str] = field(default_factory=list)
    cancellation_conditions: list[str] = field(default_factory=list)
    strength_conditions: list[str] = field(default_factory=list)
    taxonomy: TaxonomyBranch = "jyotisha"
    variants: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class RuleFiring:
    rule_id: str
    fired: bool
    details: dict[str, Any]
    strength: str = "n/a"
    cancelled: bool = False
    cancellation_rule_id: str | None = None
    caveats: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Caveat:
    module: str
    kind: Literal["anomaly", "exception", "user_facing", "unresolved"]
    text: str
    sources: list[str] = field(default_factory=list)
