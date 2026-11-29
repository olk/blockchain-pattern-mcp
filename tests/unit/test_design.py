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
Unit tests for DesignBlockchainTool.

AC-224: Verify DesignBlockchainTool class exists and delegates to pipeline.run
Test Case IDs: UT-14, IT-1

Validates:
- FR-224: DesignBlockchainTool class exists
- E-1: Requirements validation fails handling (ERR_001)
- E-9: LLM provider returned error handling (ERR_009)
"""

from unittest.mock import AsyncMock, MagicMock

import pytest

from src.agent import BlockchainArchitectAgent

from src.pipeline import BlockchainPipeline
from src.schemas.contracts import ApiContract, ApiEndpoint, EventContract

from src.schemas.design import BlockchainDesign, BlockchainOverview
from src.schemas.components import Component, Relationship
from src.schemas.enums import BlockchainStyle, PatternCategory
from src.schemas.evaluation import BlockchainEvaluation, EvaluationSummary, MetricResult, PipelineResult

# Import the tool class and related components
from src.tools.design import (
    ERROR_LLM_PROVIDER,
    DesignBlockchainOutput,
    DesignBlockchainTool,
    design_blockchain_tool,
)

from src.errors import ERROR_REQUIREMENTS_VALIDATION

# Test fixtures

@pytest.fixture
def mock_agent():
    """Create a mock BlockchainArchitectAgent."""
    agent = MagicMock(spec=BlockchainArchitectAgent)
    agent._config = MagicMock()
    agent._config.llm_provider = "openai"
    agent._config.llm_model = "gpt-4"
    return agent


@pytest.fixture
def mock_pipeline():
    """Create a mock BlockchainPipeline."""
    pipeline = MagicMock(spec=BlockchainPipeline)
    pipeline.run_design = AsyncMock()
    return pipeline


@pytest.fixture
def sample_refined_blockchain():
    """Create a sample RefinedBlockchain for testing."""
    design = BlockchainDesign(
        overview=BlockchainOverview(
            style=BlockchainStyle.ZK_ROLLUP,
            category=PatternCategory.L2_SCALING,
            principles=["principle1", "principle2"],
        ),
        components=[
            Component(id="lock-mint-bridge", name="API Gateway", type="gateway", description="API Gateway component", responsibilities=["routing"]),
            Component(id="user-service", name="User Service", type="service", description="User Service component", responsibilities=["user management"]),
            Component(id="order-service", name="Order Service", type="service", description="Order Service component", responsibilities=["order management"]),
        ],
        relationships=[
            Relationship(source="lock-mint-bridge", target="user-service", type="http", description=""),
            Relationship(source="lock-mint-bridge", target="order-service", type="http", description=""),
        ],
        quality_attributes={"scalability": "high", "maintainability": "high"},
        api_contracts=[
            ApiContract(
                component_id="user-service",
                base_path="/api/users",
                endpoints=[ApiEndpoint(method="GET", path="/users", summary="", request_schema=None, response_schema=None, auth_required=True, tags=[])],
                description="User API",
            ),
        ],
        shared_data_models=[],
        event_contracts=[
            EventContract(
                event_name="UserCreated",
                payload_schema={"user_id": "string"},
                published_by="user-service",
                consumed_by=[],
                description="",
            ),
        ],
    )

    evaluation = BlockchainEvaluation(
        summary=EvaluationSummary(
            overall_score=85.5,
            strengths=["Good blockchain design"],
            weaknesses=["Consider additional monitoring"],
            critical_findings=["None"]
        ),
        metrics=[
            MetricResult(name="overall_quality", score=85.5, description="Overall quality", findings=[], recommendations=[])
        ],
        recommendations={}
    )

    return PipelineResult(
        design=design,
        evaluation=evaluation,
        attempts=2,
        final_style="state-channel",
        final_quality_score=85.5
    )


@pytest.fixture
def sample_blockchain_design():
    """Create a sample BlockchainDesign for testing."""
    return BlockchainDesign(
        overview=BlockchainOverview(
            style=BlockchainStyle.ZK_ROLLUP,
            category=PatternCategory.L2_SCALING,
            principles=["principle1"],
        ),
        components=[
            Component(id="lock-mint-bridge", name="API Gateway", type="gateway", description="API Gateway component", responsibilities=["routing"]),
            Component(id="user-service", name="User Service", type="service", description="User Service component", responsibilities=["user management"]),
        ],
        relationships=[
            Relationship(source="lock-mint-bridge", target="user-service", type="http", description=""),
        ],
        quality_attributes={"scalability": "high"},
        api_contracts=[],
        shared_data_models=[],
        event_contracts=[],
    )


# AC-224: Verify DesignBlockchainTool class exists, accepts BlockchainArchitectAgent

class TestDesignBlockchainToolInit:
    """Test suite for DesignBlockchainTool initialization."""

    def test_tool_initialization_with_agent_and_pipeline(self, mock_agent, mock_pipeline):
        """
        AC-224: Verify DesignBlockchainTool class exists, accepts BlockchainArchitectAgent
        
        given_precondition: BlockchainArchitectAgent initialized
        when_action: System creates DesignBlockchainTool instance
        then_outcome: DesignBlockchainTool class exists with proper initialization
        """
        # When: Creating DesignBlockchainTool with agent and pipeline
        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # Then: Tool should be initialized properly
        assert tool is not None
        assert isinstance(tool, DesignBlockchainTool)
        assert tool._agent is mock_agent
        assert tool._pipeline is mock_pipeline

    def test_factory_function_creates_tool(self, mock_agent, mock_pipeline):
        """
        DP-4: Factory Pattern - Consistent tool initialization
        
        given_precondition: agent and pipeline available
        when_action: Factory function is called
        then_outcome: Properly initialized tool is returned
        """
        # When: Using factory function to create tool
        tool = design_blockchain_tool(agent=mock_agent, pipeline=mock_pipeline)

        # Then: Should return properly initialized tool
        assert tool is not None
        assert isinstance(tool, DesignBlockchainTool)
        assert tool._agent is mock_agent
        assert tool._pipeline is mock_pipeline


class TestDesignBlockchainOutput:
    """Test suite for DesignBlockchainOutput model."""

    def test_output_model_with_all_fields(self, sample_refined_blockchain):
        """
        FR-224: Returns PipelineResult combining BlockchainDesign and BlockchainEvaluation
        ENT-12: BlockchainDesign with overview, components, relationships, patterns, etc.
        
        given_precondition: RefinedBlockchain data available
        when_action: Creating output model
        then_outcome: All fields are properly set
        """
        # When: Creating output with all fields
        output = DesignBlockchainOutput(
            design={
                "overview": {"title": "Test Blockchain"},
                "components": [{"id": "test", "name": "Test Component"}],
                "relationships": [],
                "patterns": [],
                "quality_attributes": {},
                "api_contracts": [],
                "shared_data_models": [],
                "event_contracts": [],
            },
            attempts=2,
            final_quality_score=85.5
        )

        # Then: All fields should be set correctly
        assert "overview" in output.design
        assert output.attempts == 2
        assert output.final_quality_score == 85.5

    def test_output_model_default_values(self):
        """
        given_precondition: None
        when_action: Creating output with defaults
        then_outcome: Default values are set correctly
        """
        # When: Creating output with minimal data
        output = DesignBlockchainOutput()

        # Then: Default values should be set
        assert output.design == {}
        assert output.attempts == 1
        assert output.final_quality_score == 0.0

    def test_output_model_alternative_styles_default_empty(self):
        """alternative_styles defaults to empty list."""
        output = DesignBlockchainOutput()
        assert output.alternative_styles == []

    def test_pipeline_result_to_output_maps_alternative_styles(self, sample_refined_blockchain):
        """pipeline_result_to_output serializes alternative_styles as list of {name, score} dicts."""
        from src.schemas.evaluation import StyleCandidate
        from src.tools.design import pipeline_result_to_output

        sample_refined_blockchain.alternative_styles = [
            StyleCandidate(name="pipe-and-filter", score=80.0),
            StyleCandidate(name="zk-rollup", score=70.0),
        ]
        output = pipeline_result_to_output(sample_refined_blockchain)
        dump = output.model_dump()

        assert dump["alternative_styles"] == [
            {"name": "pipe-and-filter", "score": 80.0},
            {"name": "zk-rollup", "score": 70.0},
        ]

    def test_overview_score_default_none(self):
        """BlockchainOverview.score defaults to None."""
        overview = BlockchainOverview(
            style=BlockchainStyle.ZK_ROLLUP,
            category=PatternCategory.L2_SCALING,
            principles=["p1"],
        )
        assert overview.score is None
        assert "score" in overview.model_dump()

    def test_output_model_has_no_final_style_score(self):
        """final_style_score was removed; selection score lives in design.overview.score."""
        output = DesignBlockchainOutput()
        assert not hasattr(output, "final_style_score")


class TestDesignBlockchainToolDesign:
    """Test suite for DesignBlockchainTool.design() method."""

    @pytest.mark.asyncio
    async def test_design_returns_output_successfully(
        self,
        mock_agent,
        mock_pipeline,
        sample_refined_blockchain
    ):
        """
        FR-224: DesignBlockchainTool class delegates to pipeline.run
        
        given_precondition: Pipeline configured with patterns
        when_action: design() is called with requirements and domain
        then_outcome: dict is returned with complete design
        """
        mock_pipeline.run_design.return_value = sample_refined_blockchain

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        output = await tool.design(
            requirements="System needs high scalability",
            domain="zk-rollup"
        )

        assert isinstance(output, dict)
        assert "design" in output
        assert output["attempts"] == 2
        assert output["final_quality_score"] == 85.5

    @pytest.mark.asyncio
    async def test_design_with_override_style(
        self,
        mock_agent,
        mock_pipeline,
        sample_refined_blockchain
    ):
        """
        CF-1: OPARAM-1 (override_style) parameter
        
        given_precondition: Pipeline configured
        when_action: design() is called with override_style
        then_outcome: Pipeline.run is called with override_style as style
        """
        mock_pipeline.run_design.return_value = sample_refined_blockchain

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        await tool.design(
            requirements="System needs high scalability",
            domain="zk-rollup",
            override_style="optimistic-rollup"
        )

        mock_pipeline.run_design.assert_called_once_with(
            requirements="System needs high scalability",
            domain="zk-rollup",
            style="optimistic-rollup"
        )

    @pytest.mark.asyncio
    async def test_design_delegates_to_pipeline(
        self,
        mock_agent,
        mock_pipeline,
        sample_refined_blockchain
    ):
        """
        DF-1: Flow - MCP Client -> DesignBlockchainTool.design()
              -> BlockchainPipeline.run()
        
        given_precondition: Pipeline configured
        when_action: design() is called
        then_outcome: Pipeline.run is called with correct parameters
        """
        mock_pipeline.run_design.return_value = sample_refined_blockchain

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        await tool.design(
            requirements="System needs high scalability",
            domain="zk-rollup"
        )

        mock_pipeline.run_design.assert_called_once_with(
            requirements="System needs high scalability",
            domain="zk-rollup",
            style=None
        )

    @pytest.mark.asyncio
    async def test_design_maps_design_correctly(
        self,
        mock_agent,
        mock_pipeline,
        sample_refined_blockchain
    ):
        """
        ENT-12: BlockchainDesign - Complete blockchain design
        
        given_precondition: RefinedBlockchain with BlockchainDesign
        when_action: design() is called
        then_outcome: BlockchainDesign is properly mapped to dict
        """
        mock_pipeline.run_design.return_value = sample_refined_blockchain

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        output = await tool.design(
            requirements="System needs high scalability",
            domain="zk-rollup"
        )

        design = output["design"]
        assert "overview" in design
        assert "components" in design
        assert "relationships" in design
        assert len(design["components"]) == 3

    @pytest.mark.asyncio
    async def test_design_preserves_populated_contracts(
        self,
        mock_agent,
        mock_pipeline,
        sample_refined_blockchain
    ):
        """
        api_contracts, shared_data_models, and event_contracts from PipelineResult
        are preserved verbatim in the tool's output dict.
        """
        mock_pipeline.run_design.return_value = sample_refined_blockchain

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        output = await tool.design(
            requirements="System needs high scalability",
            domain="zk-rollup"
        )

        design = output["design"]
        assert len(design["api_contracts"]) == 1
        assert design["api_contracts"][0]["component_id"] == "user-service"
        assert design["api_contracts"][0]["base_path"] == "/api/users"
        assert len(design["shared_data_models"]) == 0
        assert len(design["event_contracts"]) == 1
        assert design["event_contracts"][0]["event_name"] == "UserCreated"


class TestDesignBlockchainErrorHandling:
    """Test suite for DesignBlockchainTool error handling."""

    @pytest.mark.asyncio
    async def test_empty_requirements_raises_error(self, mock_agent, mock_pipeline):
        """
        E-1: ERR_001 - Requirements validation fails (HTTP 400, severity: warn)
        
        given_precondition: Empty requirements provided
        when_action: design() is called
        then_outcome: ToolError is raised with ERR_001
        """
        from fastmcp.exceptions import ToolError

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        with pytest.raises(ToolError) as exc_info:
            await tool.design(
                requirements="",
                domain="zk-rollup"
            )

        assert ERROR_REQUIREMENTS_VALIDATION in str(exc_info.value)

    @pytest.mark.asyncio
    async def test_empty_domain_raises_error(self, mock_agent, mock_pipeline):
        """
        E-1: ERR_001 - Requirements validation fails (HTTP 400, severity: warn)
        
        given_precondition: Empty domain provided
        when_action: design() is called
        then_outcome: ToolError is raised with ERR_001
        """
        from fastmcp.exceptions import ToolError

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        with pytest.raises(ToolError) as exc_info:
            await tool.design(
                requirements="Valid requirements",
                domain=""
            )

        assert ERROR_REQUIREMENTS_VALIDATION in str(exc_info.value)

    @pytest.mark.asyncio
    async def test_whitespace_only_requirements_raises_error(self, mock_agent, mock_pipeline):
        """
        E-1: ERR_001 - Requirements validation fails (HTTP 400, severity: warn)

        given_precondition: Whitespace-only requirements provided
        when_action: design() is called
        then_outcome: ToolError is raised with ERR_001
        """
        from fastmcp.exceptions import ToolError

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        with pytest.raises(ToolError) as exc_info:
            await tool.design(
                requirements="   ",
                domain="zk-rollup"
            )

        assert ERROR_REQUIREMENTS_VALIDATION in str(exc_info.value)

    @pytest.mark.parametrize(
        ("bad_value", "bad_field"),
        [
            ("\t\t", "requirements"),
            (" \t \n ", "requirements"),
            ("\u200b\u200c", "requirements"),
            ("\ufeff", "requirements"),
            ("\x00", "requirements"),
            ("", "domain"),
            ("   ", "domain"),
            ("\t", "domain"),
            ("\u200b", "domain"),
        ],
    )
    @pytest.mark.asyncio
    async def test_invalid_text_rejected_before_pipeline(
        self, mock_agent, mock_pipeline, bad_value: str, bad_field: str
    ) -> None:
        """ERR_001 validation fails for tab-only, mixed-whitespace, zero-width, control chars."""
        from fastmcp.exceptions import ToolError

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)
        mock_pipeline.run_design = AsyncMock()  # ensure not called

        kwargs = {"requirements": "valid blockchain requirements", "domain": "zk-rollup"}
        kwargs[bad_field] = bad_value

        with pytest.raises(ToolError) as exc_info:
            await tool.design(**kwargs)

        assert ERROR_REQUIREMENTS_VALIDATION in str(exc_info.value)
        mock_pipeline.run_design.assert_not_awaited()

    @pytest.mark.asyncio
    async def test_llm_error_raises_tool_error(self, mock_agent, mock_pipeline):
        """
        E-9: ERR_009 - LLM provider returned error (HTTP 502, severity: error)
        
        given_precondition: LLM provider returns error
        when_action: design() is called
        then_outcome: ToolError is raised with ERR_009
        """
        from fastmcp.exceptions import ToolError
        from src.agent import LLMError

        mock_pipeline.run_design.side_effect = LLMError(
            provider="openai",
            error=ERROR_LLM_PROVIDER,
            provider_message="API rate limit exceeded"
        )

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        with pytest.raises(ToolError) as exc_info:
            await tool.design(
                requirements="System needs high scalability",
                domain="zk-rollup"
            )

        assert ERROR_LLM_PROVIDER in str(exc_info.value)

    def test_is_llm_error_detects_llm_errors(self, mock_agent, mock_pipeline):
        """
        E-9: Error detection helper method
        
        given_precondition: LLMError instance
        when_action: _is_llm_error() is called
        then_outcome: Returns True for LLMError instances
        """
        from src.agent import LLMError

        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)
        error = LLMError(provider="openai", error="ERR_009", provider_message="test")

        assert tool._is_llm_error(error) is True

    def test_is_llm_error_rejects_non_llm_errors(self, mock_agent, mock_pipeline):
        """
        E-9: Error detection helper method
        
        given_precondition: Non-LLM error instance
        when_action: _is_llm_error() is called
        then_outcome: Returns False for non-LLMError instances
        """
        tool = DesignBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)
        error = ValueError("Invalid input")

        assert tool._is_llm_error(error) is False



