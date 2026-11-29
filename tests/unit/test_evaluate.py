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
Unit tests for EvaluateBlockchainTool.

AC-223: Verify EvaluateBlockchainTool class exists, accepts BlockchainArchitectAgent
Test Case IDs: UT-13, IT-4

Validates:
- FR-223: EvaluateBlockchainTool class exists
- E-4: Blockchain does not meet minimum requirements (ERR_004)
- E-9: LLM provider returned error (ERR_009)
"""

from unittest.mock import MagicMock

import pytest

from src.agent import LLMError, BlockchainArchitectAgent

# Import for mocking the pipeline
from src.pipeline import (
    BlockchainEvaluation,
    BlockchainPipeline,
)
from src.schemas.design import BlockchainDesign
from src.schemas.enums import BlockchainStyle

# Import the tool class and related components
from fastmcp.exceptions import ToolError

from src.tools.evaluate import (
    ERROR_LLM_PROVIDER,
    EvaluateBlockchainOutput,
    EvaluateBlockchainTool,
    evaluate_blockchain_tool,
)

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
    return pipeline


@pytest.fixture
def sample_blockchain_design():
    """Create a sample BlockchainDesign for testing."""
    return {
        "overview": {
            "style": "state-channel",
            "category": "l2-scaling",
            "principles": ["principle1"],
            "constraints": []
        },
        "components": [
            {
                "id": "lock-mint-bridge",
                "name": "API Gateway",
                "type": "gateway",
                "description": "API Gateway for routing requests",
                "responsibilities": ["routing", "authentication"]
            },
            {
                "id": "user-service",
                "name": "User Service",
                "type": "service",
                "description": "User management service",
                "responsibilities": ["user CRUD", "authentication"]
            }
        ],
        "relationships": [
            {"from": "lock-mint-bridge", "to": "user-service", "type": "http"}
        ],
        "quality_attributes": {"scalability": "high", "maintainability": "medium"},
        "api_contracts": [],
        "shared_data_models": [],
        "event_contracts": [],
    }


@pytest.fixture
def sample_blockchain_evaluation():
    """Create a sample BlockchainEvaluation for testing."""
    from src.schemas.evaluation import EvaluationSummary, MetricResult
    return BlockchainEvaluation(
        summary=EvaluationSummary(
            overall_score=79.0,
            strengths=["Good scalability score: 9.0/10", "Good security score: 8.0/10"],
            weaknesses=["Low performance score: 7.0/10"],
            critical_findings=["Risk: API Gateway: API exposure risk"],
        ),
        metrics=[
            MetricResult(name="maintainability", score=80.0, description="Maintainability metric"),
            MetricResult(name="scalability", score=90.0, description="Scalability metric"),
            MetricResult(name="reliability", score=75.0, description="Reliability metric"),
            MetricResult(name="security", score=80.0, description="Security metric"),
            MetricResult(name="performance", score=70.0, description="Performance metric"),
            MetricResult(name="overall_quality", score=79.0, description="Overall quality"),
        ],
        recommendations={
            "general": [
                "Address: API Gateway: API exposure risk - ensure proper auth and rate limiting",
                "Consider patterns with better criteria alignment: microservices-blockchain"
            ]
        }
    )


@pytest.fixture
def sample_blockchain_design_object():
    """Create a sample BlockchainDesign object for testing."""
    return BlockchainDesign(
        overview={
            "style": "state-channel",
            "category": "l2-scaling",
            "principles": ["test principle"],
            "constraints": []
        },
        components=[
            {
                "id": "lock-mint-bridge",
                "name": "API Gateway",
                "type": "gateway",
                "description": "API Gateway for routing requests",
                "responsibilities": ["routing"]
            }
        ],
        relationships=[],
        quality_attributes={},
        api_contracts=[],
        shared_data_models=[],
        event_contracts=[],
    )


# AC-223: Verify EvaluateBlockchainTool class exists, accepts BlockchainArchitectAgent

class TestEvaluateBlockchainToolInit:
    """Test suite for EvaluateBlockchainTool initialization."""

    def test_tool_initialization_with_agent_and_pipeline(self, mock_agent, mock_pipeline):
        """
        AC-223: Verify EvaluateBlockchainTool class exists, accepts BlockchainArchitectAgent
        
        given_precondition: BlockchainArchitectAgent initialized
        when_action: System creates EvaluateBlockchainTool instance
        then_outcome: EvaluateBlockchainTool class exists with proper initialization
        """
        # When: Creating EvaluateBlockchainTool with agent and pipeline
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # Then: Tool should be initialized properly
        assert tool is not None
        assert isinstance(tool, EvaluateBlockchainTool)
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
        tool = evaluate_blockchain_tool(agent=mock_agent, pipeline=mock_pipeline)

        # Then: Should return properly initialized tool
        assert tool is not None
        assert isinstance(tool, EvaluateBlockchainTool)
        assert tool._agent is mock_agent
        assert tool._pipeline is mock_pipeline


class TestEvaluateBlockchainOutput:
    """Test suite for EvaluateBlockchainOutput model."""

    def test_output_model_with_all_fields(self, sample_blockchain_evaluation):
        """
        ENT-13: BlockchainEvaluation with summary, metrics, recommendations
        
        given_precondition: BlockchainEvaluation data available
        when_action: Creating output model
        then_outcome: All fields are properly set
        """
        metrics_dict = {m.name: m.score / 10.0 for m in sample_blockchain_evaluation.metrics}
        recommendations_list = []
        for recs in sample_blockchain_evaluation.recommendations.values():
            recommendations_list.extend(recs)

        # When: Creating output with all fields
        output = EvaluateBlockchainOutput(
            summary=f"Overall score: {sample_blockchain_evaluation.summary.overall_score:.1f}/100",
            metrics=metrics_dict,
            recommendations=recommendations_list
        )

        # Then: All fields should be set correctly
        assert output.summary == f"Overall score: {sample_blockchain_evaluation.summary.overall_score:.1f}/100"
        assert output.metrics == metrics_dict
        assert len(output.recommendations) == 2

    def test_output_model_default_values(self):
        """
        given_precondition: None
        when_action: Creating output with defaults
        then_outcome: Default values are set correctly
        """
        # When: Creating output with minimal data
        output = EvaluateBlockchainOutput()

        # Then: Default values should be set
        assert output.summary == ""
        assert output.metrics == {}
        assert output.recommendations == []


class TestEvaluateBlockchainToolEvaluate:
    """Test suite for EvaluateBlockchainTool.evaluate() method."""

    @pytest.mark.asyncio
    async def test_evaluate_returns_output_successfully(
        self,
        mock_agent,
        mock_pipeline,
        sample_blockchain_design,
        sample_blockchain_evaluation
    ):
        """
        FR-223: EvaluateBlockchainTool class evaluates blockchain designs
        
        given_precondition: Pipeline configured with evaluation result
        when_action: evaluate() is called with blockchain, criteria, and domain
        then_outcome: dict is returned with evaluation
        """
        # Given: Pipeline returns sample evaluation
        mock_pipeline.evaluate.return_value = sample_blockchain_evaluation

        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When: Calling evaluate with blockchain, criteria, and domain
        output = await tool.evaluate(
            blockchain=sample_blockchain_design,
            criteria="quality,maintainability,scalability",
            domain="zk-rollup"
        )

        # Then: Should return properly formatted output
        assert isinstance(output, dict)
        assert output['summary'] == f"Overall score: {sample_blockchain_evaluation.summary.overall_score:.1f}/100"
        expected_metrics = {m.name: m.score / 10.0 for m in sample_blockchain_evaluation.metrics}
        assert output['metrics'] == expected_metrics
        assert len(output['recommendations']) == 2

    @pytest.mark.asyncio
    async def test_evaluate_delegates_to_pipeline(
        self,
        mock_agent,
        mock_pipeline,
        sample_blockchain_design,
        sample_blockchain_evaluation
    ):
        """
        DF-4: Flow - MCP Client -> EvaluateBlockchainTool.evaluate()
              -> BlockchainPipeline.evaluate()
        
        given_precondition: Pipeline configured
        when_action: evaluate() is called
        then_outcome: Pipeline.evaluate is called with correct parameters
        """
        # Given: Pipeline returns sample evaluation
        mock_pipeline.evaluate.return_value = sample_blockchain_evaluation

        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When: Calling evaluate
        await tool.evaluate(
            blockchain=sample_blockchain_design,
            criteria="quality,maintainability",
            domain="zk-rollup"
        )

        # Then: Pipeline.evaluate should be called once with correct parameters
        mock_pipeline.evaluate.assert_called_once()
        call_args = mock_pipeline.evaluate.call_args
        assert call_args.kwargs["criteria"] == "quality,maintainability"
        assert call_args.kwargs["domain"] == "zk-rollup"

    @pytest.mark.asyncio
    async def test_evaluate_converts_blockchain_dict_to_design(
        self,
        mock_agent,
        mock_pipeline,
        sample_blockchain_design,
        sample_blockchain_evaluation
    ):
        """
        CF-4: RPARAM-9 - blockchain parameter (valid BlockchainDesign structure)
        
        given_precondition: Pipeline configured
        when_action: evaluate() is called with blockchain dict
        then_outcome: BlockchainDesign object is passed to pipeline
        """
        # Given: Pipeline returns sample evaluation
        mock_pipeline.evaluate.return_value = sample_blockchain_evaluation

        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When: Calling evaluate
        await tool.evaluate(
            blockchain=sample_blockchain_design,
            criteria="quality",
            domain="zk-rollup"
        )

        # Then: Pipeline should receive BlockchainDesign object
        call_args = mock_pipeline.evaluate.call_args
        blockchain_arg = call_args.kwargs["blockchain"]
        assert isinstance(blockchain_arg, BlockchainDesign)
        assert blockchain_arg.overview.style == BlockchainStyle.STATE_CHANNEL


class TestEvaluateBlockchainErrorHandling:
    """Test suite for EvaluateBlockchainTool error handling."""

    @pytest.mark.asyncio
    async def test_minimum_requirements_not_met_raises_error(
        self,
        mock_agent,
        mock_pipeline
    ):
        """
        E-4: ERR_004 - Blockchain does not meet minimum requirements (HTTP 400, severity: warn)

        given_precondition: Blockchain has no components or overview
        when_action: evaluate() is called
        then_outcome: ToolError is raised (validation or minimum requirements error)
        """
        # Given: Blockchain with no components (fails minimum requirements)
        # Note: overview must be valid to reach the minimum-requirements check
        invalid_blockchain = {
            "overview": {"style": "state-channel", "category": "l2-scaling", "principles": ["p1"]},
            "components": []
        }

        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When/Then: Should raise ToolError
        with pytest.raises(ToolError) as exc_info:
            await tool.evaluate(
                blockchain=invalid_blockchain,
                criteria="quality",
                domain="zk-rollup"
            )

        error_msg = str(exc_info.value)
        assert "ERR_004" in error_msg or "ERR_009" in error_msg

    @pytest.mark.asyncio
    async def test_llm_error_raises_evaluate_blockchain_error(self, mock_agent, mock_pipeline):
        """
        E-9: ERR_009 - LLM provider returned error (HTTP 502, severity: error)
        
        given_precondition: LLM provider returns error
        when_action: evaluate() is called
        then_outcome: ToolError is raised with ERR_009
        """
        # Given: Pipeline raises LLMError
        mock_pipeline.evaluate.side_effect = LLMError(
            provider="openai",
            error=ERROR_LLM_PROVIDER,
            provider_message="API rate limit exceeded"
        )

        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        blockchain_dict = {
            "overview": {"style": "state-channel", "category": "l2-scaling", "principles": ["p1"]},
            "components": [{"id": "c1", "name": "Component 1", "type": "service", "description": "A component", "responsibilities": ["test"]}]
        }

        # When/Then: Should raise ToolError
        with pytest.raises(ToolError) as exc_info:
            await tool.evaluate(
                blockchain=blockchain_dict,
                criteria="quality",
                domain="zk-rollup"
            )

        error_msg = str(exc_info.value)
        assert ERROR_LLM_PROVIDER in error_msg

    @pytest.mark.asyncio
    async def test_empty_blockchain_components_raises_error(self, mock_agent, mock_pipeline):
        """
        E-4: ERR_004 - Blockchain must have at least one component

        given_precondition: Blockchain has overview but no components
        when_action: evaluate() is called
        then_outcome: ToolError is raised (validation or minimum requirements error)
        """
        # Given: Blockchain with overview but no components
        partial_blockchain = {
            "overview": {"style": "state-channel", "category": "l2-scaling", "principles": ["p1"]},
            "components": []
        }

        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When/Then: Should raise ToolError
        with pytest.raises(ToolError) as exc_info:
            await tool.evaluate(
                blockchain=partial_blockchain,
                criteria="quality",
                domain="zk-rollup"
            )

        error_msg = str(exc_info.value)
        assert "ERR_004" in error_msg or "ERR_009" in error_msg or "ERR_012" in error_msg

    @pytest.mark.asyncio
    async def test_empty_blockchain_overview_raises_error(self, mock_agent, mock_pipeline):
        """
        E-4: ERR_004 - Blockchain must have an overview

        given_precondition: Blockchain has components but no overview
        when_action: evaluate() is called
        then_outcome: ToolError is raised (validation or minimum requirements error)
        """
        # Given: Blockchain with components but no overview
        partial_blockchain = {
            "overview": {},
            "components": [{"id": "c1", "name": "Component 1", "type": "service", "description": "A component", "responsibilities": ["test"]}]
        }

        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When/Then: Should raise ToolError
        with pytest.raises(ToolError) as exc_info:
            await tool.evaluate(
                blockchain=partial_blockchain,
                criteria="quality",
                domain="zk-rollup"
            )

        error_msg = str(exc_info.value)
        assert "ERR_004" in error_msg or "ERR_009" in error_msg or "ERR_012" in error_msg


class TestEvaluateBlockchainCheckMinimumRequirements:
    """Test suite for _check_minimum_requirements method."""

    def test_valid_blockchain_passes_check(self, mock_agent, mock_pipeline, sample_blockchain_design_object):
        """
        given_precondition: Valid BlockchainDesign
        when_action: _check_minimum_requirements() is called
        then_outcome: Returns True
        """
        # Given: Tool is initialized
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When: Checking valid blockchain
        result = tool._check_minimum_requirements(sample_blockchain_design_object)

        # Then: Should return True
        assert result is True

    def test_blockchain_with_no_components_fails_check(self, mock_agent, mock_pipeline, sample_blockchain_design_object):
        """
        given_precondition: BlockchainDesign with no components
        when_action: _check_minimum_requirements() is called
        then_outcome: Returns False
        """
        # Given: BlockchainDesign with no components
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)
        sample_blockchain_design_object.components = []

        # When: Checking blockchain
        result = tool._check_minimum_requirements(sample_blockchain_design_object)

        # Then: Should return False
        assert result is False

    def test_blockchain_with_no_overview_fails_check(self, mock_agent, mock_pipeline, sample_blockchain_design_object):
        """
        given_precondition: BlockchainDesign with no overview
        when_action: _check_minimum_requirements() is called
        then_outcome: Returns False
        """
        # Given: BlockchainDesign with no overview
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)
        sample_blockchain_design_object.overview = {}

        # When: Checking blockchain
        result = tool._check_minimum_requirements(sample_blockchain_design_object)

        # Then: Should return False
        assert result is False


class TestEvaluateBlockchainConvertToDesign:
    """Test suite for _convert_to_blockchain_design method."""

    def test_convert_dict_to_design_object(self, mock_agent, mock_pipeline, sample_blockchain_design):
        """
        given_precondition: Blockchain dict with all fields
        when_action: _convert_to_blockchain_design() is called
        then_outcome: Returns BlockchainDesign object with all fields
        """
        # Given: Tool is initialized
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When: Converting dict to design object
        design = tool._convert_to_blockchain_design(sample_blockchain_design)

        # Then: Should return BlockchainDesign with all fields
        assert isinstance(design, BlockchainDesign)
        assert design.overview.style == BlockchainStyle.STATE_CHANNEL
        assert len(design.components) == 2
        assert design.components[0].id == "lock-mint-bridge"
        assert len(design.relationships) == 1

    def test_convert_dict_with_missing_fields(self, mock_agent, mock_pipeline):
        """
        given_precondition: Blockchain dict with missing optional fields
        when_action: _convert_to_blockchain_design() is called
        then_outcome: Returns BlockchainDesign with defaults for missing fields
        """
        # Given: Tool is initialized
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When: Converting incomplete dict
        incomplete_blockchain = {
            "overview": {"style": "state-channel", "category": "l2-scaling", "principles": ["p1"]},
            "components": [{"id": "c1", "name": "Single", "type": "service", "description": "One component", "responsibilities": ["test"]}]
        }

        design = tool._convert_to_blockchain_design(incomplete_blockchain)

        # Then: Should return BlockchainDesign with defaults
        assert isinstance(design, BlockchainDesign)
        assert design.overview.style == BlockchainStyle.STATE_CHANNEL
        assert len(design.components) == 1
        assert design.relationships == []


class TestEvaluateBlockchainMapToOutput:
    """Test suite for _map_to_output method."""

    def test_map_evaluation_to_output(self, mock_agent, mock_pipeline, sample_blockchain_evaluation):
        """
        ENT-13: BlockchainEvaluation mapped to EvaluateBlockchainOutput
        
        given_precondition: BlockchainEvaluation from pipeline
        when_action: _map_to_output() is called
        then_outcome: Returns EvaluateBlockchainOutput with all fields
        """
        # Given: Tool is initialized
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)

        # When: Mapping evaluation to output
        output = tool._map_to_output(sample_blockchain_evaluation)

        # Then: Should return output with all fields mapped
        assert isinstance(output, EvaluateBlockchainOutput)
        assert output.summary == f"Overall score: {sample_blockchain_evaluation.summary.overall_score:.1f}/100"
        expected_metrics = {m.name: m.score / 10.0 for m in sample_blockchain_evaluation.metrics}
        assert output.metrics == expected_metrics
        expected_recs = []
        for recs in sample_blockchain_evaluation.recommendations.values():
            expected_recs.extend(recs)
        assert output.recommendations == expected_recs


class TestEvaluateBlockchainIntegrityFindings:
    """Caller-authored designs keep their transport contract (soft DIV findings)."""

    @pytest.mark.asyncio
    async def test_dangling_reference_succeeds_and_is_reported_as_finding(
        self, mock_agent, mock_pipeline, sample_blockchain_evaluation
    ):
        # Given: a caller-supplied design whose relationship target is undeclared
        mock_pipeline.evaluate.return_value = sample_blockchain_evaluation
        tool = EvaluateBlockchainTool(agent=mock_agent, pipeline=mock_pipeline)
        blockchain = {
            "overview": {
                "style": "state-channel",
                "category": "l2-scaling",
                "principles": ["p1"],
                "constraints": [],
            },
            "components": [
                {
                    "id": "lock-mint-bridge",
                    "name": "API Gateway",
                    "type": "gateway",
                    "description": "Gateway component",
                    "responsibilities": ["routing"],
                }
            ],
            "relationships": [
                {
                    "source": "lock-mint-bridge",
                    "target": "ghost",
                    "type": "http",
                    "description": "calls",
                }
            ],
        }

        # When: evaluating (must not raise at the transport level)
        output = await tool.evaluate(
            blockchain=blockchain,
            criteria="quality",
            domain="zk-rollup",
        )

        # Then: the evaluation ran and the violation is reported as a finding
        mock_pipeline.evaluate.assert_called_once()
        assert output["integrity_findings"] == [
            "DIV-3: relationships[0].target: unresolved component id 'ghost'"
        ]
