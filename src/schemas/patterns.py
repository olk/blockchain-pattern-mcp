# Copyright (c) 2026 Oliver Kowalke
# SPDX-License-Identifier: MIT
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""
Blockchain pattern schema.

Defines the structure of a single blockchain pattern (e.g. zk-rollup, state-channel).
"""

import logging

from pydantic import BaseModel, Field, model_validator

from src.schemas.enums import BlockchainStyle, PatternCategory, PatternLayer

logger = logging.getLogger(__name__)

_WARNED_RELATED_REFS: set[str] = set()


class Pattern(BaseModel):
    """
    Blockchain pattern definition.

    Describes a named blockchain pattern with its on-chain mechanism, safety
    invariants, participants, adversarial surface, and audit checklist.

    Pattern JSON files in pattern/ are validated against this schema
    (docs/pattern-schema.json).
    """

    name: str = Field(
        ...,
        description="Blockchain pattern name, e.g. 'zk-rollup', 'state-channel'"
    )
    aliases: list[str] = Field(
        default_factory=list,
        description="Alternative names an agent or user might search for"
    )
    context: str = Field(
        ...,
        description="When to use this pattern — problem context and forces"
    )
    category: PatternCategory = Field(
        ...,
        description="Primary problem domain from PatternCategory enum"
    )
    layer: PatternLayer = Field(
        ...,
        description="Chain-stack layer from PatternLayer enum"
    )
    mechanism: str = Field(
        default="",
        description="How the pattern works on-chain: contracts, calls, state transitions"
    )
    invariants: list[str] = Field(
        default_factory=list,
        description="Safety invariants that must hold for the pattern"
    )
    participants: list[dict[str, str]] = Field(
        default_factory=list,
        description="Protocol participants ({role, responsibility} entries)"
    )
    benefits: list[str] = Field(
        default_factory=list,
        description="Positive outcomes and advantages this pattern provides"
    )
    tradeoffs: list[str] = Field(
        default_factory=list,
        description="Concrete costs, risks, and disadvantages this pattern introduces"
    )
    quality_attributes: dict[str, float] = Field(
        default_factory=dict,
        description="Quality metric scores (0-10), e.g. {'security': 8, 'scalability': 8}"
    )
    known_attacks: list[str] = Field(
        default_factory=list,
        description="Known attacks against this pattern"
    )
    mitigations: list[str] = Field(
        default_factory=list,
        description="Mitigations for the known attacks"
    )
    audit_checklist: list[str] = Field(
        default_factory=list,
        description="Audit checklist items for this pattern"
    )
    use_cases: list[str] = Field(
        default_factory=list,
        description="Concrete scenarios when to use this pattern"
    )
    avoid_when: list[str] = Field(
        default_factory=list,
        description="Concrete scenarios when to avoid this pattern"
    )
    ecosystem: list[str] = Field(
        default_factory=list,
        description="Ecosystem projects/protocols using this pattern"
    )
    references: list[str] = Field(
        default_factory=list,
        description="Reference sources (papers, specs, audits)"
    )
    anti_patterns: list[str] = Field(
        default_factory=list,
        description="Common mistakes with this pattern"
    )
    related_patterns: list[str] = Field(
        default_factory=list,
        description=(
            "Conceptually related patterns in the catalog (canonical "
            "BlockchainStyle names, resolvable via get_blockchain_pattern)"
        )
    )
    design_principles: list[str] = Field(
        default_factory=list,
        description="Core design principles (e.g. ['Single Responsibility: Each service does one thing well'])"
    )
    best_practices: list[str] = Field(
        default_factory=list,
        description="Best practices (e.g. ['Service Decomposition: Design services around business capabilities'])"
    )
    version: str | None = Field(
        default=None,
        description="Pattern catalog version, e.g. '1.0.0'"
    )

    @model_validator(mode="after")
    def _warn_on_external_related_refs(self) -> "Pattern":
        """
        Warn (but don't fail) when related-pattern refs look malformed.

        Warns for any ref that is:
        - not a canonical catalog name (BlockchainStyle), AND
        - looks like a malformed slug (contains spaces, uppercase letters, or special chars)

        This catches typos and inconsistent formatting without maintaining a large allowlist.
        Well-formed hyphenated-lowercase external refs are silently allowed —
        they are intentional non-pattern descriptors.
        """
        import re

        catalog = {item.value for item in BlockchainStyle}

        values: list[str] = self.related_patterns or []
        for ref in values:
            key = f"related_patterns:{ref}"
            if ref not in catalog and key not in _WARNED_RELATED_REFS:
                # Malformed slug indicator: has spaces, uppercase, or commas
                is_malformed = bool(
                    re.search(r"[\sA-Z,]", ref)
                )
                if is_malformed:
                    _WARNED_RELATED_REFS.add(key)
                    logger.warning(
                        f"Pattern '{self.name}' has related_patterns entry '{ref}' "
                        f"that is not a canonical catalog name and looks malformed "
                        f"(contains spaces, uppercase, or commas)."
                    )
        return self


class ScoredPattern(Pattern):
    """Pattern enriched with two-stage analyze scores (response boundary only).

    Used only in AnalysisResult.selected_patterns to preserve score metadata
    that the pipeline injects but the base Pattern catalogue-validator rejects.
    """

    analysis_score: float | None = Field(
        default=None,
        ge=0,
        le=100,
        description="Requirements-aware score from two-stage analyze (0-100)",
    )
    fusion_score: float | None = Field(
        default=None,
        ge=0,
        description="Stage-1 hybrid fusion score (RRF, from recall)",
    )
    fusion_score_normalized: float | None = Field(
        default=None, ge=0, le=100,
        description="Stage-1 fusion score min-max-normalized to 0-100 within the recall set",
    )
    blended_score: float | None = Field(
        default=None, ge=0, le=100,
        description="Convex blend of analysis_score and fusion_score_normalized (selection key)",
    )
    rerank_logit: float | None = Field(
        default=None,
        description=(
            "Cross-encoder rerank logit for this pattern's source slug.  "
            "None when reranking did not run (e.g. single-candidate path)."
        ),
    )
