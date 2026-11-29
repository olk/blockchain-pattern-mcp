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

"""Example payloads included in LLM prompts to demonstrate schema shape and usage.

If you modify a Pydantic schema, you MUST update the corresponding example here.
"""

from pydantic import BaseModel

from src.schemas.analysis import AnalysisResult, RequirementWeights
from src.schemas.blockchain import (
    BlockchainDesignResponse,
    BlockchainOverviewWire,
)
from src.schemas.components import Component, Relationship
from src.schemas.contracts import ApiContract, ApiEndpoint, DataModel, ModelField
from src.schemas.evaluation import BlockchainEvaluation, EvaluationSummary, MetricResult
from src.schemas.enums import BlockchainStyle, PatternCategory, PatternLayer
from src.schemas.patterns import ScoredPattern
from src.schemas.quality import QualityMetrics


def _fmt(label: str, obj: BaseModel) -> str:
    """Format a Pydantic model as a readable JSON code block."""
    return f"{label}:\n```json\n{obj.model_dump_json(indent=2)}\n```"


# ─── BlockchainDesignResponse ─────────────────────────────────────────────
# Full design derived from pattern/zk-rollup.json: sequencer, prover,
# l1-rollup-contract, bridge, rpc-gateway. Demonstrates schema shape,
# cross-reference integrity, and honest quality scoring.
# The GENERATE system prompt instructs the model to adapt — not copy — it.

BLOCKCHAIN_DESIGN_EXAMPLE = _fmt(
    "Example blockchain design response",
    BlockchainDesignResponse(
        overview=BlockchainOverviewWire(
            reasoning=(
                "Requirements need an EVM L2 with fast finality and no challenge "
                "window. A ZK-rollup fits: sequencer orders, prover proves, L1 "
                "contract finalizes; batch data stays published. Trade-off: "
                "proving cost for cryptographic finality."
            ),
            style=BlockchainStyle.ZK_ROLLUP,
            category=PatternCategory.L2_SCALING,
            principles=[
                "no root without a valid proof",
                "batch data stays published",
            ],
            constraints=["EVM execution", "L1 finality"],
        ),
        components=[
            Component(
                id="sequencer",
                name="Sequencer",
                type="sequencer",
                description="Ordering",
                responsibilities=[
                    "order transactions",
                    "propose the next state root",
                ],
                interfaces=["RPC"],
                technology_stack=["Solidity"],
                api_contract=ApiContract(
                    component_id="sequencer",
                    base_path="/v1",
                    description="Sequencer API",
                    endpoints=[
                        ApiEndpoint(
                            method="POST",
                            path="/submit",
                            auth_required=False,
                        ),
                    ],
                ),
                data_models=[],
                config_requirements=["SEQUENCER_KEY"],
            ),
            Component(
                id="prover",
                name="Prover",
                type="off-chain-worker",
                description="Proves batches",
                responsibilities=[
                    "generate batch proofs",
                ],
                interfaces=["RPC"],
                technology_stack=["Foundry"],
                api_contract=None,
                data_models=[],
                config_requirements=["PROVER_KEY"],
            ),
            Component(
                id="l1-rollup-contract",
                name="L1 Rollup Contract",
                type="smart-contract",
                description="Finalizes roots on L1",
                responsibilities=[
                    "verify proofs",
                ],
                interfaces=["EVM"],
                technology_stack=["Solidity"],
                api_contract=None,
                data_models=[],
                config_requirements=["L1_RPC_URL"],
            ),
            Component(
                id="bridge",
                name="Bridge",
                type="bridge",
                description="Bridging",
                responsibilities=[
                    "lock deposits",
                ],
                interfaces=["EVM"],
                technology_stack=["Solidity"],
                api_contract=None,
                data_models=[],
                config_requirements=["L1_RPC_URL"],
            ),
            Component(
                id="rpc-gateway",
                name="RPC Gateway",
                type="api-service",
                description="Wallet/dapp gateway",
                responsibilities=[
                    "serve JSON-RPC",
                ],
                interfaces=["RPC"],
                technology_stack=["viem"],
                api_contract=None,
                data_models=[],
                config_requirements=["GATEWAY_PORT"],
            ),
        ],
        relationships=[
            Relationship(
                source="sequencer",
                target="prover",
                type="data-flow",
                description="Batches to prover",
            ),
            Relationship(
                source="prover",
                target="l1-rollup-contract",
                type="write",
                description="Proof submission",
            ),
            Relationship(
                source="bridge",
                target="l1-rollup-contract",
                type="read",
                description="Root-gated withdrawals",
            ),
            Relationship(
                source="rpc-gateway",
                target="sequencer",
                type="data-flow",
                description="Tx forwarding",
            ),
        ],
        quality_attributes={
            "security": "8/10",
            "cost_efficiency": "6/10",
            "scalability": "8/10",
            "decentralization": "6/10",
            "composability": "9/10",
            "liquidity": "8/10",
            "simplicity": "4/10",
            "privacy": "6/10",
        },
        api_contracts=[],
        shared_data_models=[
            DataModel(
                name="Batch",
                description="Executed batch shared by sequencer, prover, and L1 contract",
                is_shared=True,
                fields=[
                    ModelField(name="batch_id", type="string", required=True),
                    ModelField(name="post_state_root", type="string", required=True),
                ],
            ),
        ],
        event_contracts=[],
    ),
)


# ─── BlockchainEvaluation ─────────────────────────────────────────────────
# Evaluation of the ZK-rollup design above (8 quality dimensions)

BLOCKCHAIN_EVALUATION_EXAMPLE = _fmt(
    "Example evaluation response",
    BlockchainEvaluation(
        summary=EvaluationSummary(
            overall_score=78.5,
            strengths=[
                "Cryptographic finality via validity proofs — no challenge window",
                "Batch data publication keeps state independently reconstructible",
                "Explicit trust assumptions per component",
            ],
            weaknesses=[
                "Proving cost centralizes proving — liveness depends on few operators",
                "No forced-inclusion path — sequencer can censor",
                "Trusted setup (Groth16) adds ceremony risk",
            ],
            critical_findings=[
                "Prover unavailability stalls the chain — no fallback prover configured",
                "Sequencer has no forced-inclusion mechanism — censorship risk",
                "No proof replay protection across roots described",
            ],
        ),
        metrics=[
            MetricResult(
                name="security",
                score=82.0,
                description="Validity proofs enforce state correctness",
                reasoning=(
                    "Checked: (1) state root accepted only with valid proof — "
                    "L1 verifier enforces it; (2) proof bound to pre/post roots — "
                    "present in circuit inputs; (3) circuit-execution equivalence — "
                    "not audited, deviation risk; (4) trusted setup — Groth16 "
                    "ceremony assumed. Three of four checks pass; docked for "
                    "unaudited circuit equivalence."
                ),
                findings=["Proof-gated state updates", "Bound public inputs"],
                recommendations=["Audit circuit against execution semantics", "Document ceremony transcript"],
            ),
            MetricResult(
                name="cost_efficiency",
                score=65.0,
                description="Proving and verification costs are substantial",
                reasoning=(
                    "Checked: (1) proving amortized over batches — yes; "
                    "(2) verification gas per batch — ~500k gas, substantial; "
                    "(3) data publication cost — blobs used, efficient; "
                    "(4) prover hardware capex — high, centralized. Strong "
                    "amortization; docked for verification overhead."
                ),
                findings=["Batch amortization effective", "Blob data publication"],
                recommendations=["Aggregate proofs recursively", "Tune batch size to gas price"],
            ),
            MetricResult(
                name="scalability",
                score=85.0,
                description="Off-chain execution scales throughput",
                reasoning=(
                    "Checked: (1) execution off-chain — sequencer handles load; "
                    "(2) proving throughput — single prover is the bottleneck; "
                    "(3) data throughput — blobs scale with L1; (4) withdrawal "
                    "latency — minutes, not days. Strong baseline; docked for "
                    "single-prover bottleneck."
                ),
                findings=["Off-chain execution headroom", "Fast withdrawals"],
                recommendations=["Add parallel provers", "Monitor prover queue depth"],
            ),
            MetricResult(
                name="decentralization",
                score=60.0,
                description="Single sequencer and prover concentrate power",
                reasoning=(
                    "Checked: (1) sequencer set — single operator; "
                    "(2) prover set — single prover; (3) forced inclusion — "
                    "absent; (4) upgrade keys — multisig, acceptable. Invalid "
                    "states are impossible, but liveness and censorship rest on "
                    "one operator each."
                ),
                findings=["Cryptographic safety despite centralization", "Multisig upgrades"],
                recommendations=["Decentralize sequencer set", "Add forced inclusion"],
            ),
            MetricResult(
                name="composability",
                score=88.0,
                description="Fast finality composes with L1 DeFi",
                reasoning=(
                    "Checked: (1) finality latency — minutes, composable; "
                    "(2) EVM equivalence — type-3, minor deviations; "
                    "(3) bridge finality gating — reads finalized roots; "
                    "(4) RPC compatibility — standard JSON-RPC. Strong; docked "
                    "for zkEVM type deviations."
                ),
                findings=["Minute-scale finality", "Standard RPC surface"],
                recommendations=["Document semantic deviations", "Test L1 composition paths"],
            ),
            MetricResult(
                name="liquidity",
                score=80.0,
                description="Fast withdrawals keep capital productive",
                reasoning=(
                    "Checked: (1) withdrawal delay — minutes vs seven days; "
                    "(2) bridge liquidity — single bridge, concentration; "
                    "(3) exit under prover stall — delayed but not rolled back; "
                    "(4) fee market — stable. Strong; docked for single-bridge "
                    "concentration."
                ),
                findings=["Fast exits", "No rollback of finalized state"],
                recommendations=["Add a second bridge path", "Publish exit-time SLOs"],
            ),
            MetricResult(
                name="simplicity",
                score=45.0,
                description="Circuits and proving add deep complexity",
                reasoning=(
                    "Checked: (1) contract surface — verifier plus rollup logic, "
                    "moderate; (2) circuit artefact — large, hard to audit; "
                    "(3) operator skill — specialized proving hardware; "
                    "(4) user mental model — safe-but-not-final states confuse. "
                    "Complexity is inherent to the pattern."
                ),
                findings=["Large circuit artefact", "Specialized operators needed"],
                recommendations=["Isolate circuit changes behind audits", "Simplify user finality states"],
            ),
            MetricResult(
                name="privacy",
                score=62.0,
                description="Public batches leak transaction graph",
                reasoning=(
                    "Checked: (1) data publication — full batches public; "
                    "(2) proof hiding — proofs hide execution internals only; "
                    "(3) sender graph — linkable on L1; (4) private bridging — "
                    "absent. No privacy mechanism beyond proof compression."
                ),
                findings=["Public batch data", "Linkable senders"],
                recommendations=["Add private transfer option", "Document privacy limits"],
            ),
            MetricResult(
                name="overall_quality",
                score=78.5,
                description="Weighted average across all quality dimensions",
                reasoning=(
                    "Aggregation: security (82) and composability (88) are strengths "
                    "backed by proofs and fast finality; decentralization (60) and "
                    "simplicity (45) cap the score — centralization and circuit "
                    "complexity are production risks. Weighted toward the blockers: 78.5."
                ),
                findings=["Centralization gaps cap the overall score"],
                recommendations=["Address critical findings before mainnet launch"],
            ),
        ],
        recommendations={
            "decentralization": [
                "Decentralize the sequencer set with rotation",
                "Add forced-inclusion path for censored users",
            ],
            "simplicity": [
                "Pin circuit versions and audit every change",
                "Hide safe-but-not-final states behind clear UX",
            ],
            "cost_efficiency": [
                "Aggregate proofs recursively to cut verification gas",
            ],
        },
    ),
)


# ─── AnalysisResult ─────────────────────────────────────────────────────
# Analysis for bridge domain with ZK-rollup requirements

ANALYSIS_RESULT_EXAMPLE = _fmt(
    "Example analysis response",
    AnalysisResult(
        strengths=[
            "Strong fit with ZK-rollup pattern — cryptographic finality removes the challenge window",
            "Clear component boundaries align with rollup roles (sequencer, prover, verifier)",
            "Batch data publication keeps state independently reconstructible",
        ],
        weaknesses=[
            "Proving cost centralizes proving — liveness depends on few operators",
            "Circuit-execution equivalence not yet audited",
            "No forced-inclusion path for censored users",
        ],
        recommendations=[
            "Add a second prover to remove the single-prover liveness dependency",
            "Audit the circuit against execution semantics before mainnet",
            "Implement forced inclusion before first production deployment",
            "Publish batch data via blobs to control L1 costs",
        ],
        quality_metrics=QualityMetrics(
            security=8.0,
            cost_efficiency=6.0,
            scalability=8.0,
            decentralization=6.0,
            composability=9.0,
            liquidity=8.0,
            simplicity=4.0,
            privacy=6.0,
        ),
        recommended_style="zk-rollup",
        selected_patterns=[
            ScoredPattern(
                analysis_score=86.5,
                fusion_score=0.0333,
                name="zk-rollup",
                context="L2 needing fast finality without a challenge window",
                category=PatternCategory.L2_SCALING,
                layer=PatternLayer.SCALING_L2,
                benefits=[
                    "No challenge period for withdrawals",
                    "Invalid state transitions cryptographically impossible",
                    "Fast finality composes with L1 DeFi",
                ],
                tradeoffs=[
                    "Proving is expensive and hardware-intensive",
                    "zkEVM equivalence is hard to achieve",
                    "Per-batch proof verification gas overhead",
                ],
                quality_attributes={
                    "security": 8.0,
                    "cost_efficiency": 6.0,
                    "scalability": 8.0,
                    "decentralization": 6.0,
                    "composability": 9.0,
                    "liquidity": 8.0,
                    "simplicity": 4.0,
                    "privacy": 6.0,
                },
                best_practices=[
                    "Publish batch data for reconstruction",
                    "Pin circuit versions behind audits",
                    "Keep trust assumptions explicit",
                ],
                design_principles=[
                    "Validity over economics",
                    "Reconstructibility first",
                ],
                anti_patterns=[
                    "Accepting roots without proofs",
                    "Silent circuit upgrades",
                ],
            ),
        ],
    ),
)


# ─── RequirementWeights ─────────────────────────────────────────────────────
# Four contrasting examples for the ANALYZE-phase weight-extraction prompt:
# peaked priorities / sparse low-signal / explicit anti-requirement /
# conflict resolution (concrete numeric SLO dominates vague adjective).
# Validated at import time via Pydantic instantiation — schema drift fails CI.
# Rendered in the ANALYZE system prompt via model_dump_json (no markdown
# fences, so the LLM never echoes fences into its structured output).
# Invariant: the maximum weight equals 1.0 in every example, mirroring the
# normalisation hard constraint in the prompt.

REQUIREMENT_WEIGHTS_EXAMPLE_PEAKED = RequirementWeights(
    security=1.0,
    cost_efficiency=0.3,
    scalability=0.9,
    decentralization=0.9,
    composability=0.7,
    liquidity=0.5,
    simplicity=0.4,
    privacy=0.6,
)

REQUIREMENT_WEIGHTS_EXAMPLE_SPARSE = RequirementWeights(
    security=0.2,
    cost_efficiency=0.3,
    scalability=0.2,
    decentralization=0.2,
    composability=0.2,
    liquidity=0.2,
    simplicity=1.0,
    privacy=0.2,
)

REQUIREMENT_WEIGHTS_EXAMPLE_NEGATIVE = RequirementWeights(
    security=0.0,
    cost_efficiency=0.4,
    scalability=0.3,
    decentralization=0.3,
    composability=0.3,
    liquidity=0.3,
    simplicity=1.0,
    privacy=0.3,
)

# Conflict resolution: a concrete numeric SLO wins over a vague adjective.
# Requirements excerpt: "Cross-chain token bridge handling $10M daily volume,
# fraud-proof settlement required, sub-minute finality. Small team of 4
# engineers; ship MVP in 3 months."
# Rationale: security carries hard numeric signals ("$10M daily volume",
# "fraud-proof settlement"); simplicity carries only vague signals
# ("small team", "ship in 3 months"). Per the conflict rule, the concrete
# signal dominates: security peaks at 1.0 and simplicity drops to the
# baseline despite being mentioned. The design phase reconciles the tension
# (e.g. audited bridge contracts, managed relayers) — the weights must not blur it.
REQUIREMENT_WEIGHTS_EXAMPLE_CONFLICT = RequirementWeights(
    security=1.0,
    cost_efficiency=0.2,
    scalability=0.3,
    decentralization=0.2,
    composability=0.3,
    liquidity=0.7,
    simplicity=0.2,
    privacy=0.2,
)
