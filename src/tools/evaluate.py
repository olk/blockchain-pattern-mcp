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
EvaluateBlockchainTool - MCP tool for evaluating blockchain designs against criteria.

FR-223: The system SHALL provide an EvaluateBlockchainTool class
API-4: /tools/evaluate_blockchain endpoint (POST) for evaluating blockchain designs
CF-4: evaluate_blockchain function with blockchain, criteria, and domain parameters
DF-4: Evaluate with pattern benchmarking flow

Error Handling:
- E-4: ERR_004 - Blockchain does not meet minimum requirements (HTTP 400, severity: warn)
- E-9: ERR_009 - LLM provider returned error (HTTP 502, severity: error)
- E-12: ERR_012 - Malformed blockchain overview at I/O boundary (HTTP 400, severity: warn)

Implementation Notes:
- Uses FastMCP @tool decorator for MCP protocol
- Pydantic v2 for input validation
- Delegates to BlockchainPipeline for evaluation with pattern benchmarking
- Factory Pattern (DP-4) for consistent tool initialization

Blockchain:
- ADR-1: Python 3.12+ with FastMCP for MCP Protocol Implementation
- ADR-3: MCP Tool-Based API with Four Core Tools
- DP-7: Adapter Pattern for protocol interface adaptation
"""

import asyncio
import contextlib
import logging
from collections.abc import Sequence
from typing import Annotated, Any

from pydantic import BaseModel, Field

from fastmcp import Context
from src.schemas.design import BlockchainDesign
from fastmcp.exceptions import ToolError
from fastmcp.tools import tool
from mcp.types import ToolAnnotations

from src.agent import ERROR_LLM_PROVIDER, LLMError, BlockchainArchitectAgent
from src.config import TasksConfig
from src.errors import ERROR_INVALID_BLOCKCHAIN, ERROR_REQUIREMENTS_VALIDATION, MalformedBlockchainOverviewError
from src.pipeline import BlockchainPipeline
from src.schemas.evaluation import BlockchainEvaluation
from src.text_validation import DomainName, PrintableText, ensure_printable_text

logger = logging.getLogger(__name__)


# Error codes for E-4, E-9, and E-12
ERROR_MIN_REQUIREMENTS = "ERR_004"


class EvaluateBlockchainOutput(BaseModel):
    """
    Output schema for EvaluateBlockchainTool.
    
    ENT-13: BlockchainEvaluation with summary, metrics, recommendations
    
    Attributes:
        summary: Evaluation summary text
        metrics: Quality metrics dictionary (e.g., security, cost_efficiency, scalability, decentralization)
        recommendations: List of blockchain recommendations
        integrity_findings: Advisory DIV-2..5 cross-reference violations found in
            the caller-supplied design (empty when the reference graph is closed).
            Findings never block the evaluation — caller-authored designs keep
            their transport contract.
    """

    # ENT-13: BlockchainEvaluation summary attribute
    summary: str = Field(
        default="",
        description="Evaluation summary text"
    )

    # ENT-13: BlockchainEvaluation metrics attribute
    metrics: dict[str, float] = Field(
        default_factory=dict,
        description="Quality metrics (security, cost_efficiency, scalability, decentralization, ...)"
    )

    # ENT-13: BlockchainEvaluation recommendations attribute
    recommendations: list[str] = Field(
        default_factory=list,
        description="Blockchain recommendations"
    )

    integrity_findings: list[str] = Field(
        default_factory=list,
        description=(
            "Advisory cross-reference integrity violations of the supplied design "
            "(dangling relationship endpoints, duplicate component ids, "
            "producer/consumer or api_contract references to undeclared "
            "components), rendered as 'DIV-N: path: message'"
        )
    )


class EvaluateBlockchainTool:
    """
    MCP tool for evaluating blockchain designs against specified criteria and domain.
    
    FR-223: The system SHALL provide an EvaluateBlockchainTool class
    AC-223: Verify EvaluateBlockchainTool class exists, accepts BlockchainArchitectAgent
    
    This tool evaluates blockchain designs using BlockchainArchitectAgent for LLM-based
    evaluation and delegates to BlockchainPipeline for pattern benchmarking.
    
    Attributes:
        _agent: BlockchainArchitectAgent instance for LLM interactions
        _pipeline: BlockchainPipeline instance for orchestrating evaluation
    
    Error Handling:
        E-4 (ERR_004): Blockchain does not meet minimum requirements - logged with blockchain context
        E-9 (ERR_009): LLM provider returned error - logged with provider context
    
    DP-4: Factory Pattern - Tool creation with consistent initialization
    DP-7: Adapter Pattern - Adapts FastMCP protocol to internal implementation
    """

    def __init__(
        self,
        agent: BlockchainArchitectAgent,
        pipeline: BlockchainPipeline,
        tasks_config: TasksConfig | None = None,
    ) -> None:
        """
        Initialize EvaluateBlockchainTool.

        AC-223: Verify EvaluateBlockchainTool class exists, accepts BlockchainArchitectAgent

        Args:
            agent: BlockchainArchitectAgent instance for LLM interactions
            pipeline: BlockchainPipeline instance for orchestrating evaluation
            tasks_config: TasksConfig for heartbeat settings (None = defaults applied)
        """
        self._agent = agent
        self._pipeline = pipeline
        self._tasks_config = tasks_config

        logger.debug(
            "EvaluateBlockchainTool initialized",
            extra={
                "agent_type": type(agent).__name__,
                "pipeline_type": type(pipeline).__name__
            }
        )

    @tool(
        name="evaluate_blockchain",
        description="Evaluate an blockchain design against specified criteria and domain using pattern benchmarking.",
        tags={"blockchain", "evaluation"},
        annotations=ToolAnnotations(
            title="Evaluate Blockchain",
            read_only_hint=True,
            destructive_hint=False,
            idempotent_hint=False,  # non-idempotent: each run triggers a fresh LLM evaluation
            open_world_hint=False,
        ),
    )
    async def evaluate(  # noqa: PLR0912
        self,
        blockchain: Annotated[dict[str, Any], Field(description="Blockchain design as dictionary")],
        criteria: Annotated[PrintableText, Field(description="Evaluation criteria description (1-100000 chars, must contain visible text)")],
        domain: Annotated[DomainName, Field(description="Target blockchain domain (1-200 chars, must contain visible text)")],
        ctx: Context | None = None,
    ) -> dict[str, Any]:
        """
        Evaluate an blockchain design against specified criteria and domain.
        
        FR-223: EvaluateBlockchainTool class evaluates blockchain designs
        CF-4: evaluate_blockchain function with blockchain, criteria, domain
        API-4: /tools/evaluate_blockchain endpoint
        
        DF-4: Flow - MCP Client -> MCPBlockchainServer -> EvaluateBlockchainTool.evaluate()
              -> BlockchainPipeline.evaluate() -> pattern benchmarking
        
        This method:
        1. Converts blockchain dict to BlockchainDesign
        2. Checks minimum requirements (E-4)
        3. Delegates to BlockchainPipeline.evaluate() for pattern benchmarking
        4. Maps BlockchainEvaluation to output dict
        5. Handles E-4 and E-9 errors appropriately
        
        Args:
            blockchain: Blockchain design as dictionary
            criteria: Evaluation criteria description
            domain: Target blockchain domain
            ctx: FastMCP context for logging and progress reporting
            
        Returns:
            dict with evaluation results
            
        Error Responses:
            E-4: Blockchain does not meet minimum requirements (raised as ToolError)
            E-9: LLM provider returned error (raised as ToolError)
        """
        if ctx is not None:
            await ctx.info(
                f"evaluate_blockchain: domain={domain}, criteria_len={len(criteria)}, "
                f"arch_keys={list(blockchain.keys()) if blockchain else []}"
            )

        try:
            try:
                criteria = ensure_printable_text(criteria, field="criteria")
            except ValueError as e:
                raise ToolError(f"{ERROR_REQUIREMENTS_VALIDATION}: {e}") from e

            try:
                domain = ensure_printable_text(domain, field="domain", allow_line_breaks=False)
            except ValueError as e:
                raise ToolError(f"{ERROR_REQUIREMENTS_VALIDATION}: {e}") from e

            blockchain_design = self._convert_to_blockchain_design(blockchain)

            from src.tools._adapters import design_integrity_findings

            integrity_findings = design_integrity_findings(blockchain_design)
            if integrity_findings:
                logger.warning(
                    "evaluate_blockchain: caller-supplied design has %d "
                    "cross-reference violation(s): %s",
                    len(integrity_findings),
                    "; ".join(integrity_findings),
                )

            if not self._check_minimum_requirements(blockchain_design):
                if ctx is not None:
                    await ctx.error("Blockchain does not meet minimum requirements")
                raise ToolError(
                    f"{ERROR_MIN_REQUIREMENTS}: Blockchain does not meet minimum requirements"
                )

            hb = self._start_heartbeat(ctx, "evaluate_blockchain")
            try:
                evaluation = await self._pipeline.evaluate(
                    blockchain=blockchain_design,
                    criteria=criteria,
                    domain=domain,
                )
            finally:
                if hb is not None:
                    hb.cancel()

            output = self._map_to_output(evaluation, integrity_findings=integrity_findings)

            if ctx is not None:
                await ctx.info(
                    f"evaluate_blockchain completed: summary_len={len(output.summary)}, "
                    f"metrics={len(output.metrics)}, "
                    f"integrity_findings={len(output.integrity_findings)}"
                )

            return output.model_dump()

        except LLMError as e:
            if ctx is not None:
                await ctx.error(f"LLM provider error during evaluation: {e.provider_message}")
            raise ToolError(
                f"{ERROR_LLM_PROVIDER}: LLM provider returned error: {e.provider_message}"
            ) from e

        except ToolError:
            raise

        except MalformedBlockchainOverviewError as exc:
            if ctx is not None:
                await ctx.error(f"Malformed blockchain overview: {exc.locator} failed validation")
            raise ToolError(
                f"{ERROR_INVALID_BLOCKCHAIN}: {exc.locator} failed validation"
            ) from exc

        except Exception as e:
            error_msg = str(e)
            if ctx is not None:
                await ctx.error(f"Unexpected error during evaluation: {error_msg}")
            raise ToolError(f"{ERROR_LLM_PROVIDER}: Evaluation failed: {error_msg}") from e

    def _convert_to_blockchain_design(self, blockchain: dict[str, Any]) -> BlockchainDesign:
        """
        Convert blockchain dictionary to BlockchainDesign instance.

        Args:
            blockchain: Blockchain design as dictionary

        Returns:
            BlockchainDesign instance
        """
        from src.tools._adapters import design_from_dict
        return design_from_dict(blockchain)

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

    def _check_minimum_requirements(self, blockchain: BlockchainDesign) -> bool:
        """
        Check if blockchain meets minimum requirements.
        
        E-4: ERR_004 - Blockchain does not meet minimum requirements
        
        Minimum requirements:
        - Must have at least one component
        - Must have an overview
        
        Args:
            blockchain: BlockchainDesign to check
            
        Returns:
            True if blockchain meets minimum requirements
        """
        if not blockchain.components:
            return False

        if not blockchain.overview:
            return False

        return True

    def _map_to_output(
        self,
        evaluation: BlockchainEvaluation,
        *,
        integrity_findings: Sequence[str] = (),
    ) -> EvaluateBlockchainOutput:
        """
        Map BlockchainEvaluation from pipeline to EvaluateBlockchainOutput.
        
        Args:
            evaluation: BlockchainEvaluation from BlockchainPipeline.evaluate()
            integrity_findings: Advisory DIV-2..5 violations of the supplied design
                (see design_integrity_findings); forwarded verbatim.
            
        Returns:
            EvaluateBlockchainOutput mapped from evaluation
        """
        metrics_dict = {m.name: m.score / 10.0 for m in evaluation.metrics}
        recommendations_list = []
        for recs in evaluation.recommendations.values():
            recommendations_list.extend(recs)

        return EvaluateBlockchainOutput(
            summary=f"Overall score: {evaluation.summary.overall_score:.1f}/100",
            metrics=metrics_dict,
            recommendations=recommendations_list,
            integrity_findings=list(integrity_findings),
        )


# MCP Tool definition function
# ADR-3: MCP Tool-Based API - FastMCP @tool decorator
def evaluate_blockchain_tool(
    agent: BlockchainArchitectAgent,
    pipeline: BlockchainPipeline,
    tasks_config: TasksConfig | None = None,
) -> EvaluateBlockchainTool:
    """
    Factory function to create EvaluateBlockchainTool instance.

    DP-4: Factory Pattern - Consistent tool initialization with proper dependencies

    Args:
        agent: BlockchainArchitectAgent instance for LLM interactions
        pipeline: BlockchainPipeline instance for orchestrating evaluation
        tasks_config: TasksConfig for heartbeat settings (None = defaults applied)

    Returns:
        EvaluateBlockchainTool instance ready for MCP tool registration
    """
    return EvaluateBlockchainTool(agent=agent, pipeline=pipeline, tasks_config=tasks_config)
