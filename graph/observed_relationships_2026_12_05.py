"""Observed typed relationship edges for high-value VSA substrate.

Evidence-based only. Does not mutate locked catalog.
Relationships use existing ALLOWED_REL_KINDS.
"""

from __future__ import annotations

from .model import Relationship

OBSERVED_ON = "2026-12-05"

# High-value VSA / cognitive-substrate edges.
# Evidence: catalog properties, CLAIM_STATUS patterns, adapter presence in ADL-Nexus (observation).
OBSERVED_RELATIONSHIPS: tuple[Relationship, ...] = (
    Relationship("CLUSTER_PEER", "repo:sovereign-clean-room", "repo:sunder"),
    Relationship("IMPLEMENTS", "repo:sunder", "repo:sovereign-clean-room"),
    Relationship("COMPATIBLE_WITH", "repo:sunder", "repo:sovereign-clean-room"),
)

def observed_relationships() -> tuple[Relationship, ...]:
    return OBSERVED_RELATIONSHIPS
