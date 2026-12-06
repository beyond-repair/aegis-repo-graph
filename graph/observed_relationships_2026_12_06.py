"""Observed typed relationship edges for high-value VSA substrate.

Evidence-based only. Does not mutate locked catalog.
Relationships use existing ALLOWED_REL_KINDS.
"""

from __future__ import annotations

from .model import Relationship

OBSERVED_ON = "2026-12-06"

# High-value VSA / cognitive-substrate edges.
# Evidence: README and CLAIM_STATUS of sunder-cleanroom-vsa-adapter explicitly documents name-only surface contract between sunder VSAMemory and sovereign-clean-room CleanRoomVSAEngine; closes Q-FUNC-002.
OBSERVED_RELATIONSHIPS: tuple[Relationship, ...] = (
    Relationship("CLUSTER_PEER", "repo:sovereign-clean-room", "repo:sunder"),
    Relationship("IMPLEMENTS", "repo:sunder", "repo:sovereign-clean-room"),
    Relationship("COMPATIBLE_WITH", "repo:sunder", "repo:sovereign-clean-room"),
    Relationship("COMPATIBLE_WITH", "repo:sunder-cleanroom-vsa-adapter", "repo:sovereign-clean-room"),
)

def observed_relationships() -> tuple[Relationship, ...]:
    return OBSERVED_RELATIONSHIPS
