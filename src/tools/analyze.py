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
AnalyzeBlockchainTool - MCP tool for analyzing requirements and deriving blockchain recommendations.

FR-221: The system SHALL provide an AnalyzeBlockchainTool class
API-2: /tools/analyze_blockchain endpoint (POST) for analyzing requirements
CF-2: analyze_blockchain function with requirements and domain parameters
DF-2: Analyze with PatternLoader filtering flow

Error Handling:
- E-2: ERR_002 - No patterns found for domain (HTTP 404, severity: info)
- E-9: ERR_009 - LLM provider returned error (HTTP 502, severity: error)

Implementation Notes:
- Uses FastMCP @tool decorator for MCP protocol
- Pydantic v2 for input validation
- Delegates to BlockchainPipeline for pattern selection and LLM analysis
- Factory Pattern (DP-4) for consistent tool initialization

Blockchain:
- ADR-1: Python 3.12+ with FastMCP for MCP Protocol Implementation
- ADR-3: MCP Tool-Based API with Four Core Tools
- DP-7: Adapter Pattern for protocol interface adaptation
"""

import asyncio
import contextlib
import logging
from typing import Annotated, Any

from pydantic import BaseModel, Field

from fastmcp import Context
from fastmcp.exceptions import ToolError
from fastmcp.tools import tool
from mcp.types import ToolAnnotations

from src.agent import ERROR_LLM_PROVIDER, BlockchainArchitectAgent
from src.config import TasksConfig
from src.errors import ERROR_REQUIREMENTS_VALIDATION
from src.patterns.retriever import DEFAULT_FALLBACK_PATTERN_NAME
from src.pipeline import AnalysisResult, BlockchainPipeline
from src.schemas.analysis import RequirementWeights

from src.text_validation import DomainName, PrintableText, ensure_printable_text

logger = logging.getLogger(__name__)


class AnalyzeBlockchainOutput(BaseModel):
    """
    Output schema for AnalyzeBlockchainTool.

    ENT-4: AnalysisResult with strengths, weaknesses, recommendations,
           quality_metrics, recommended_style, selected_patterns

    Attributes:
        strengths: List of identified blockchain strengths
        weaknesses: List of identified blockchain weaknesses
        recommendations: List of blockchain recommendations
        recommended_style: Recommended blockchain style
        selected_patterns: List of selected blockchain patterns
        quality_metrics: Aggregate 0-10 quality profile of the selected patterns
    """

    strengths: list[str] = Field(
        default_factory=list,
        description="Identified blockchain strengths"
    )

    weaknesses: list[str] = Field(
        default_factory=list,
        description="Identified blockchain weaknesses"
    )

    recommendations: list[str] = Field(
        default_factory=list,
        description="Blockchain recommendations"
    )

    recommended_style: str = Field(
        default="",
        description="Recommended blockchain style"
    )

    selected_patterns: list[dict[str, Any]] = Field(
        default_factory=list,
        description="Selected blockchain patterns"
    )

    quality_metrics: dict[str, Any] | None = Field(
        default=None,
        description="Aggregate 0-10 quality profile of the selected patterns (mean of their quality_attributes)"
    )
    matched_domains: list[dict[str, Any]] = Field(
        default_factory=list,
        description="Top matched BlockchainDomain slugs from BM25+FAISS retrieval with fusion scores"
    )
    is_fallback: bool = Field(
        default=False,
        description="True when no real domain match was found and the fallback state-channel pattern was used"
    )
    requirement_weights: RequirementWeights | None = Field(
        default=None,
        description="Requirement priority weights (0.0-1.0 per quality attribute) extracted from the requirements; these drove the deterministic pattern scoring"
    )
    style_fallback: bool = Field(
        default=False,
        description="True when recommended_style is the state-channel fallback rather than the top-scored selected pattern (top analysis_score below style_score_threshold, or empty selection)"
    )


class AnalyzeBlockchainTool:
    """
    MCP tool for analyzing requirements and deriving blockchain recommendations.
    
    FR-221: The system SHALL provide an AnalyzeBlockchainTool class
    AC-221: Verify AnalyzeBlockchainTool class exists, accepts BlockchainArchitectAgent
    
    This tool analyzes requirements and derives blockchain recommendations with
    pattern filtering. It uses BlockchainArchitectAgent for LLM interactions and
    delegates to BlockchainPipeline for pattern selection.
    
    Attributes:
        _agent: BlockchainArchitectAgent instance for LLM interactions
        _pipeline: BlockchainPipeline instance for orchestrating analysis
    
    Error Handling:
        E-2 (ERR_002): No patterns found for domain - logged with domain context
        E-9 (ERR_009): LLM provider returned error - logged with provider context
    
    # DP-4: Factory Pattern - Tool creation with consistent initialization
    # DP-7: Adapter Pattern - Adapts FastMCP protocol to internal implementation
    """

    def __init__(
        self,
        agent: BlockchainArchitectAgent,
        pipeline: BlockchainPipeline,
        tasks_config: TasksConfig | None = None,
    ) -> None:
        """
        Initialize AnalyzeBlockchainTool.

        AC-221: Verify AnalyzeBlockchainTool class exists, accepts BlockchainArchitectAgent

        Args:
            agent: BlockchainArchitectAgent instance for LLM interactions
            pipeline: BlockchainPipeline instance for orchestrating analysis
            tasks_config: TasksConfig for heartbeat settings (None = defaults applied)
        """
        self._agent = agent
        self._pipeline = pipeline
        self._tasks_config = tasks_config

        logger.debug(
            "AnalyzeBlockchainTool initialized",
            extra={
                "agent_type": type(agent).__name__,
                "pipeline_type": type(pipeline).__name__
            }
        )

    @tool(
        name="analyze_blockchain",
        description=(
            "Analyze requirements and derive blockchain recommendations for coding agents that write "
            "their own code: recommended style, selected pattern cards with requirements-weighted "
            "analysis scores, the selected patterns' aggregate 0-10 quality profile, matched "
            "domains, requirement weights, and a style_fallback flag when the recommended style "
            "is the threshold-substituted state-channel default — no generated design. One "
            "lightweight LLM call (~1 minute). Gate on `is_fallback` and `style_fallback`: when "
            "either is true `recommended_style` is not actionable — do not code against it; ask "
            "for a real style. Do NOT use "
            "this when the caller wants the finished design artifact — use design_blockchain for "
            "components, relationships, API contracts, data models, and event contracts."
        ),
        tags={"blockchain", "analysis"},
        annotations=ToolAnnotations(
            title="Analyze Blockchain",
            read_only_hint=True,
            destructive_hint=False,
            idempotent_hint=False,  # non-idempotent: each run triggers a fresh LLM analysis
            open_world_hint=False,
        ),
    )
    async def analyze(
        self,
        requirements: Annotated[PrintableText, Field(description="Blockchain requirements description (1-100000 chars, must contain visible text)")],
        domain: Annotated[DomainName, Field(description="Target blockchain domain (1-200 chars, must contain visible text)")],
        ctx: Context | None = None,
    ) -> dict[str, Any]:
        """
        Analyze requirements and derive blockchain recommendations.
        
        FR-221: AnalyzeBlockchainTool class analyzes requirements
        CF-2: analyze_blockchain function with requirements and domain
        API-2: /tools/analyze_blockchain endpoint
        
        DF-2: Flow - MCP Client -> MCPBlockchainServer -> AnalyzeBlockchainTool.analyze()
              -> BlockchainPipeline.analyze() -> PatternLoader.filter_by_domain()
        
        This method:
        1. Validates inputs
        2. Delegates to BlockchainPipeline.analyze()
        3. Maps AnalysisResult to output dict
        4. Handles E-2 and E-9 errors appropriately
        
        Args:
            requirements: Blockchain requirements description
            domain: Target blockchain domain
            ctx: FastMCP context for logging and progress reporting
            
        Returns:
            dict with analysis results
            
        Error Responses:
            E-2: No patterns found for domain (returns empty result)
            E-9: LLM provider returned error (raised as ToolError)
        """
        if ctx is not None:
            await ctx.info(f"analyze_blockchain: domain={domain}, req_len={len(requirements)}")

        try:
            try:
                requirements = ensure_printable_text(requirements, field="requirements")
            except ValueError as e:
                raise ToolError(f"{ERROR_REQUIREMENTS_VALIDATION}: {e}") from e

            try:
                domain = ensure_printable_text(domain, field="domain", allow_line_breaks=False)
            except ValueError as e:
                raise ToolError(f"{ERROR_REQUIREMENTS_VALIDATION}: {e}") from e

            hb = self._start_heartbeat(ctx, "analyze_blockchain")
            try:
                analysis_result = await self._pipeline.analyze(
                    requirements=requirements,
                    domain=domain
                )
            finally:
                if hb is not None:
                    hb.cancel()

            output = self._map_to_output(analysis_result)

            if ctx is not None:
                await ctx.info(
                    f"analyze_blockchain completed: strengths={len(output.strengths)}, "
                    f"patterns={len(output.selected_patterns)}"
                )

            return output.model_dump()

        except Exception as e:
            error_msg = str(e)

            if self._is_llm_error(e):
                if ctx is not None:
                    await ctx.error(f"LLM provider error during analysis: {error_msg}")
                raise ToolError(f"{ERROR_LLM_PROVIDER}: LLM provider returned error: {error_msg}") from e

            if self._is_no_patterns_error(e):
                if ctx is not None:
                    await ctx.info(f"No patterns found for domain: {domain}")
                return AnalyzeBlockchainOutput(
                    strengths=[],
                    weaknesses=["No patterns found for specified domain"],
                    recommendations=[f"Consider alternative domain or expand pattern database for: {domain}"],
                    recommended_style=DEFAULT_FALLBACK_PATTERN_NAME,
                    selected_patterns=[],
                    quality_metrics=None,
                    matched_domains=[],
                    is_fallback=True,
                    requirement_weights=None,
                    style_fallback=True,
                ).model_dump()

            if ctx is not None:
                await ctx.error(f"Unexpected error during analysis: {error_msg}")
            raise

    def _map_to_output(self, analysis_result: AnalysisResult) -> AnalyzeBlockchainOutput:
        """
        Map AnalysisResult from pipeline to AnalyzeBlockchainOutput.

        Delegates to ``analysis_to_pydantic`` which validates into ``ScoredPattern``
        so that ``analysis_score`` and ``fusion_score`` survive the boundary.
        """
        from src.tools._adapters import analysis_to_pydantic
        pd_result = analysis_to_pydantic(analysis_result)
        return AnalyzeBlockchainOutput(
            strengths=pd_result.strengths,
            weaknesses=pd_result.weaknesses,
            recommendations=pd_result.recommendations,
            recommended_style=pd_result.recommended_style,
            selected_patterns=[p.model_dump() for p in pd_result.selected_patterns],
            quality_metrics=pd_result.quality_metrics.model_dump() if pd_result.quality_metrics else None,
            matched_domains=[m.model_dump() for m in pd_result.matched_domains],
            is_fallback=pd_result.is_fallback,
            requirement_weights=analysis_result.requirement_weights,
            style_fallback=(not pd_result.selected_patterns)
            or (pd_result.recommended_style != pd_result.selected_patterns[0].name),
        )

    def _start_heartbeat(
        self, ctx: Context | None, label: str
    ) -> asyncio.Task[None] | None:
        """Start a parallel heartbeat that emits progress notifications.

        Keeps client HTTP/stdio idle timers alive during long synchronous calls.
        Silently no-ops when ctx is None, heartbeat is disabled, or ctx.report_progress
        is not supported by the client transport.
        """
        cfg = self._tasks_config
        if ctx is None or cfg is None or not cfg.heartbeat_enabled:
            return None

        async def _hb() -> None:
            step = 0
            try:
                while True:
                    await asyncio.sleep(cfg.heartbeat_interval_seconds)
                    step += 1
                    with contextlib.suppress(Exception):
                        await ctx.report_progress(progress=step, message=f"{label} in progress")
            except asyncio.CancelledError:
                pass

        return asyncio.create_task(_hb())

    def _is_llm_error(self, error: Exception) -> bool:
        """
        Check if error is an LLM provider error.
        
        E-9: ERR_009 - LLM provider returned error
        
        Args:
            error: Exception to check
            
        Returns:
            True if error is LLM-related
        """
        # Import LLMError from agent module
        from src.agent import LLMError
        return isinstance(error, LLMError)

    def _is_no_patterns_error(self, error: Exception) -> bool:
        """
        Check if error indicates no patterns found for domain.
        
        E-2: ERR_002 - No patterns found for domain
        
        This checks for common error messages indicating no patterns found.
        
        Args:
            error: Exception to check
            
        Returns:
            True if error indicates no patterns found
        """
        error_msg = str(error).lower()
        no_patterns_indicators = [
            "no patterns",
            "no pattern",
            "pattern not found",
            "empty result",
            "no matching"
        ]
        return any(indicator in error_msg for indicator in no_patterns_indicators)


# MCP Tool definition function
# ADR-3: MCP Tool-Based API - FastMCP @tool decorator
def analyze_blockchain_tool(
    agent: BlockchainArchitectAgent,
    pipeline: BlockchainPipeline,
    tasks_config: TasksConfig | None = None,
) -> AnalyzeBlockchainTool:
    """
    Factory function to create AnalyzeBlockchainTool instance.

    DP-4: Factory Pattern - Consistent tool initialization with proper dependencies

    Args:
        agent: BlockchainArchitectAgent instance for LLM interactions
        pipeline: BlockchainPipeline instance for orchestrating analysis
        tasks_config: TasksConfig for heartbeat settings (None = defaults applied)

    Returns:
        AnalyzeBlockchainTool instance ready for MCP tool registration
    """
    return AnalyzeBlockchainTool(agent=agent, pipeline=pipeline, tasks_config=tasks_config)
