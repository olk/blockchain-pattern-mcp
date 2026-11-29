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
Tool factory functions for MCP tools.

DP-4: Factory Pattern - Consistent tool creation with proper initialization
DP-5: Dependency Injection - Constructor injection of dependencies

Each factory function creates a tool instance with the appropriate dependencies.
"""

import asyncio

from src.agent import BlockchainArchitectAgent
from src.config import TasksConfig
from src.patterns.loader import PatternLoader
from src.pipeline import BlockchainPipeline, CancellationToken
from src.tools.analyze import analyze_blockchain_tool
from src.tools.cancel_blockchain_design import cancel_blockchain_design_tool
from src.tools.design import design_blockchain_tool
from src.tools.evaluate import evaluate_blockchain_tool
from src.tools.generate import generate_blockchain_tool
from src.tools.get_blockchain_design_status import get_blockchain_design_status_tool
from src.tools.patterns import (
    get_blockchain_pattern_tool,
    list_blockchain_patterns_tool,
)
from src.tools.submit_blockchain_design import (
    submit_blockchain_design_job_tool,
)


def create_all_tools(
    agent: BlockchainArchitectAgent,
    pipeline: BlockchainPipeline,
    pattern_loader: PatternLoader,
    tasks_config: TasksConfig | None = None,
    *,
    job_tasks: dict[str, tuple[asyncio.Task[None], CancellationToken]] | None = None,
) -> dict[str, object]:
    """
    Factory function to create all MCP tool instances.

    DP-4: Factory Pattern - Consistent tool creation with proper dependencies

    Args:
        agent: BlockchainArchitectAgent instance for LLM interactions.
        pipeline: BlockchainPipeline instance for orchestrating design pipeline.
        pattern_loader: PatternLoader instance for direct pattern catalog access.
        tasks_config: TasksConfig instance for heartbeat settings (None = defaults applied).
        job_tasks: Shared {job_id: (task, cancellation_token)} registry for
                   the submit/get_status/cancel tool trio.

    Returns:
        dict: Dictionary mapping tool names to tool instances.
    """
    jt = job_tasks if job_tasks is not None else {}
    return {
        "design_blockchain": design_blockchain_tool(agent, pipeline, tasks_config=tasks_config),
        "analyze_blockchain": analyze_blockchain_tool(agent, pipeline, tasks_config=tasks_config),
        "generate_blockchain": generate_blockchain_tool(agent, pipeline, tasks_config=tasks_config),
        "evaluate_blockchain": evaluate_blockchain_tool(agent, pipeline, tasks_config=tasks_config),
        "list_blockchain_patterns": list_blockchain_patterns_tool(pattern_loader),
        "get_blockchain_pattern": get_blockchain_pattern_tool(pattern_loader),
        "submit_blockchain_design_job": submit_blockchain_design_job_tool(agent, pipeline, job_tasks=jt),
        "get_blockchain_design_status": get_blockchain_design_status_tool(),
        "cancel_blockchain_design": cancel_blockchain_design_tool(job_tasks=jt),
    }
