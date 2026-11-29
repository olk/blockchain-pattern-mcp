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
Schema package — Pydantic v2 models for MCP blockchain pattern system.

Exports the schema symbols imported through this package for FastMCP tool I/O
boundaries and validation; the Modules list below maps the package layout
(import a submodule directly for symbols not re-exported here).

Modules:
- enums: PatternCategory, BlockchainDomain, BlockchainStyle
- quality: QualityMetrics
- contracts: ApiEndpoint, ApiContract, ModelField, DataModel, EventContract
- components: Component, Relationship
- deployment: (removed)
- evaluation: MetricResult, EvaluationSummary, BlockchainEvaluation, PipelineResult
- patterns: Pattern
- design: BlockchainOverview, BlockchainDesign
- analysis: AnalysisResult, RequirementWeights, QUALITY_ATTRIBUTE_KEYS
- blockchain: BlockchainOverviewWire (LLM-facing overview, reasoning required)
              BlockchainDesignResponse (LLM wire schema — dict-based, lax validation)
              BlockchainDesignResponseWire (lean wire schema for generation)
"""

from src.schemas.analysis import AnalysisResult
from src.schemas.contracts import (
    ApiContract,
    ApiEndpoint,
    DataModel,
    EventContract,
    ModelField,
)
from src.schemas.components import Component, Relationship

from src.schemas.design import BlockchainDesign, BlockchainOverview
from src.schemas.enums import BlockchainStyle, PatternCategory
from src.schemas.evaluation import (
    BlockchainEvaluation,
    EvaluationSummary,
    MetricResult,
    PipelineResult,
)
from src.schemas.patterns import Pattern
from src.schemas.quality import QualityMetrics

__all__ = [
    # enums
    "BlockchainStyle",
    "PatternCategory",
    # quality
    "QualityMetrics",
    # contracts
    "ApiContract",
    "ApiEndpoint",
    "DataModel",
    "EventContract",
    "ModelField",
    # components
    "Component",
    "Relationship",
    # evaluation
    "BlockchainEvaluation",
    "EvaluationSummary",
    "MetricResult",
    "PipelineResult",
    # patterns
    "Pattern",
    # design
    "BlockchainDesign",
    "BlockchainOverview",
    # analysis
    "AnalysisResult",
]
