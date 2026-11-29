"""Offline wiring: stub retrieval legs + scripted agent over the real pipeline/catalog.

Offline mode exercises the REAL analyze/scoring/fusion path of
:class:`~src.pipeline.BlockchainPipeline` with two seams replaced:

- **Retrieval legs** — both ``_dense_retriever`` and ``_bm25_retriever`` are stub legs that
  return a fixed, domain-slug-ordered ``NodeWithScore`` list (primary slug first, sibling
  second, then two safe decoys resolving to no acceptable pattern); the stubs ignore the
  query, so the scenario's authored ``domain`` never reaches them. Real RR fusion +
  ``filter_by_domain`` pattern resolution + requirements-weighted scoring then produce the
  ranking; ``SafeTEIReranker`` is patched with a pass-through double (offline has no TEI).
- **Agent** — ``generate_structured`` answers ``RequirementWeights`` from the scenario's
  seed weights, ``BlockchainDesignResponse`` from the style named in the generate prompt,
  and ``BlockchainEvaluation`` with a fixed 85.0 ``overall_quality`` metric.

``--flip`` swaps the leg order so the sibling slug outranks the primary slug; the fused
normalized score (and therefore the blended selection score) follows the rank, and the run
misses exactly the flipped scenario.

Rerank latency is not attributable offline (the production reranker is built inside the
retriever, not injected); it lands in the request residual alongside harness overhead.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, cast

from llama_index.core.schema import NodeWithScore, TextNode

from src.agent import BlockchainArchitectAgent
from src.config import EmbedderConfig, EmbedderInnerConfig, ServerConfig
from src.patterns.loader import PatternLoader
from src.pipeline import BlockchainPipeline
from src.schemas.analysis import RequirementWeights
from src.schemas.blockchain import BlockchainDesignResponse
from src.schemas.evaluation import BlockchainEvaluation, EvaluationSummary, MetricResult

from .config import Scenario
from .probes import AgentTimingProxy, StageRecorder, SyncLegTimingProxy

#: Stub slugs per scenario: [primary-unique, sibling/neutral, decoy, decoy].
#: Every slug is verified: slug 1 resolves to exactly the primary pattern, slug 2 to at most
#: the sibling (never a higher-scoring foreign pattern), slugs 3-4 resolve to no acceptable
#: pattern. Leg order encodes the fusion outcome, so ``--flip`` deterministically reverses it.
SLUG_MAP: dict[str, list[str]] = {
    "dex-constant-product": [
        "defi-trading", "defi-primitive",
        "bridge", "mev",
    ],
    "dex-intent-auction": [
        "defi-trading", "bridge",
        "nft", "mev",
    ],
    "bridge-lock-mint": [
        "bridge", "defi-trading",
        "nft", "mev",
    ],
    "bridge-light-client": [
        "bridge", "governance",
        "nft", "mev",
    ],
    "nft-royalties": [
        "nft", "token-standard",
        "bridge", "mev",
    ],
    "nft-smart-account": [
        "nft", "account-abstraction",
        "bridge", "mev",
    ],
    "gov-timelock": [
        "governance", "defi-primitive",
        "nft", "mev",
    ],
    "gov-snapshot": [
        "governance", "bridge",
        "nft", "mev",
    ],
    "wallet-nonce": [
        "account-abstraction", "identity",
        "bridge", "mev",
    ],
    "wallet-session-keys": [
        "account-abstraction", "privacy",
        "bridge", "mev",
    ],
    "rwa-treasury": [
        "token-standard", "defi-primitive",
        "bridge", "mev",
    ],
    "rwa-collectible": [
        "token-standard", "nft",
        "bridge", "mev",
    ],
    "staking-ve": [
        "defi-primitive", "governance",
        "bridge", "mev",
    ],
    "staking-rates": [
        "defi-primitive", "defi-trading",
        "bridge", "mev",
    ],
    "mev-boost": [
        "mev", "defi-primitive",
        "bridge", "nft",
    ],
    "mev-share": [
        "mev", "privacy",
        "bridge", "nft",
    ],
}

#: The generate prompt's style sentence: "Design a <style> blockchain ...".
_STYLE_RE = re.compile(r"Design a ([a-z0-9-]+) blockchain")

#: Fixed EVALUATE score the scripted agent returns (clean production runs early-stop here).
_SCRIPTED_EVALUATION_SCORE = 85.0


@dataclass(frozen=True)
class _StubLeg:
    """One scripted retrieval leg: fixed slugs at descending scores."""

    slugs: tuple[str, ...]

    def retrieve(self, query_bundle: Any) -> list[NodeWithScore]:
        return [
            NodeWithScore(
                node=TextNode(id_=slug, text=slug, metadata={"slug": slug}),
                score=round(1.0 - 0.02 * index, 6),
            )
            for index, slug in enumerate(self.slugs)
        ]


class _DummyReranker:
    """Pass-through reranker double installed for offline runs (no TEI sidecar)."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.top_n = 10
        self.keep_retrieval_score = True

    def postprocess_nodes(self, nodes: Any, query_bundle: Any = None) -> list[Any]:
        return list(nodes)


class _ScriptedAgent:
    """Scripted ``generate_structured`` dispatching by ``response_schema.__name__``."""

    def __init__(self, weights: dict[str, float] | None, category: str = "bridge") -> None:
        self._weights = weights or {}
        self._category = category

    async def generate_structured(
        self, system_prompt: str, user_prompt: str, response_schema: Any
    ) -> Any:
        name = getattr(response_schema, "__name__", "")
        if name == "RequirementWeights":
            return RequirementWeights(
                security=self._weights.get("security", 0.0),
                cost_efficiency=self._weights.get("cost_efficiency", 0.0),
                scalability=self._weights.get("scalability", 0.0),
                decentralization=self._weights.get("decentralization", 0.0),
                composability=self._weights.get("composability", 0.0),
                liquidity=self._weights.get("liquidity", 0.0),
                simplicity=self._weights.get("simplicity", 0.0),
                privacy=self._weights.get("privacy", 0.0),
            )
        if name in ("BlockchainDesignResponse", "BlockchainDesignResponseWire"):
            match = _STYLE_RE.search(user_prompt)
            if match is None:
                raise ValueError(
                    f"scripted agent: no style sentence in generate prompt: {user_prompt[:160]!r}"
                )
            style = match.group(1)
            return BlockchainDesignResponse.model_validate(
                {
                    "overview": {
                        "reasoning": "scripted offline design rationale",
                        "style": style,
                        "category": self._category,
                        "principles": ["scripted principle"],
                        "constraints": ["scripted constraint"],
                    },
                    "components": [
                        {
                            "id": "core",
                            "name": "core",
                            "type": "service",
                            "description": "scripted core service",
                            "responsibilities": ["scripted responsibility"],
                        }
                    ],
                }
            )
        if name == "BlockchainEvaluation":
            return BlockchainEvaluation(
                summary=EvaluationSummary(overall_score=_SCRIPTED_EVALUATION_SCORE),
                metrics=[
                    MetricResult(
                        name="overall_quality",
                        score=_SCRIPTED_EVALUATION_SCORE,
                        description="scripted offline evaluation",
                    )
                ],
                recommendations={"quality": ["scripted recommendation"]},
            )
        raise ValueError(f"scripted agent: unexpected response schema {name!r}")


@dataclass(frozen=True)
class OfflineScript:
    """One scenario's scripted seams plus the provenance of the stub pool."""

    slugs: tuple[str, ...]
    flip: bool

    def describe(self) -> dict[str, Any]:
        """Compact provenance block for the run record."""
        return {"slugs": list(self.slugs), "flip": self.flip}


def build_script(scenario: Scenario, catalog: PatternLoader, *, flip: bool) -> OfflineScript:
    """Build the scripted seams for ``scenario`` (label order, or demoted primary when flipped).

    Flipping demotes the primary slug from rank 1 to last rank (fused score 0) while a decoy
    pattern takes rank 1. Mere sibling promotion is insufficient: the sibling is itself in
    ``acceptable_primary``, so a sibling-first pool would still count as a hit, and strongly
    weighted scenarios (e.g. ``simplicity``-heavy cloud-elastic-functions) can out-score the
    fusion deficit and keep the primary on top. With the primary at fusion rank 4 and a
    non-acceptable decoy at rank 1, the recommended style leaves ``acceptable_primary`` for
    every scenario.
    """
    slugs = SLUG_MAP.get(scenario.scenario_id)
    if slugs is None:
        raise ValueError(
            f"scenario {scenario.scenario_id!r}: no offline slug map entry; "
            "extend OfflineScript.SLUG_MAP for new scenarios"
        )
    if flip and len(slugs) >= 4:
        ordered = [slugs[2], slugs[1], slugs[3], slugs[0]]
    else:
        ordered = list(slugs)
    return OfflineScript(slugs=tuple(ordered), flip=flip)


def build_pipeline(
    script: OfflineScript,
    scenario: Scenario,
    *,
    config: ServerConfig,
    catalog: PatternLoader,
    recorder: StageRecorder,
) -> BlockchainPipeline:
    """A real :class:`BlockchainPipeline` over the scripted seams.

    The stub legs go straight onto the pipeline's retriever attributes (the same seams
    ``_build_retrievers`` would fill), wrapped in timing proxies; the agent is wrapped in the
    LLM dispatch proxy. ``SafeTEIReranker`` is patched before any retrieval runs so offline
    never dials a TEI sidecar.
    """
    import src.patterns.retriever as retriever_module

    # Both codes needed: implicit re-import (attr-defined) + class replacement (assignment).
    retriever_module.SafeTEIReranker = _DummyReranker  # type: ignore[attr-defined,assignment]

    agent = _ScriptedAgent(scenario.weights, scenario.category)
    pipeline = BlockchainPipeline(
        agent=cast("BlockchainArchitectAgent", agent),  # duck-typed: only generate_structured is called
        pattern_loader=catalog,
        embedder_config=EmbedderConfig(provider="none", config=EmbedderInnerConfig()),
    )
    leg_kwargs: dict[str, Any] = {"recorder": recorder}
    pipeline._dense_retriever = SyncLegTimingProxy(  # type: ignore[assignment]
        _StubLeg(script.slugs), stage="retrieval.dense", **leg_kwargs
    )
    pipeline._bm25_retriever = SyncLegTimingProxy(  # type: ignore[assignment]
        _StubLeg(script.slugs), stage="retrieval.bm25", **leg_kwargs
    )
    pipeline._retrieval_corpus_size = len(script.slugs)
    pipeline._agent = AgentTimingProxy(agent, recorder)  # type: ignore[assignment]
    return pipeline
