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
Unit tests for the pattern catalog access tools.

Covers:
- ListBlockchainPatternsTool
- GetBlockchainPatternTool
"""

from __future__ import annotations

import pytest
from fastmcp.exceptions import ToolError
from unittest.mock import patch

from src.patterns.loader import PatternLoader
from src.tools.patterns import (
    ERROR_PATTERN_CATALOG,
    GetBlockchainPatternTool,
    ListBlockchainPatternsTool,
    get_blockchain_pattern_tool,
    list_blockchain_patterns_tool,
)


@pytest.fixture
def loader():
    """Load patterns from the bundled pattern/ directory."""
    return PatternLoader()


@pytest.fixture
def list_tool(loader):
    return ListBlockchainPatternsTool(loader)


@pytest.fixture
def get_tool(loader):
    return GetBlockchainPatternTool(loader)


@pytest.mark.asyncio
async def test_list_patterns_returns_all(list_tool):
    """list_blockchain_patterns returns entries for all bundled patterns."""
    result = await list_tool.list_blockchain_patterns()
    assert isinstance(result, list)
    MIN_PATTERNS = 30
    assert len(result) >= MIN_PATTERNS, f"Expected {MIN_PATTERNS}+ patterns, got {len(result)}"


@pytest.mark.asyncio
async def test_list_patterns_entries_have_name_and_description(list_tool):
    """Each entry has 'name' and 'description' keys only (minimal output)."""
    result = await list_tool.list_blockchain_patterns()
    assert result
    for entry in result:
        assert set(entry.keys()) == {"name", "description"}, (
            f"Entry should have only 'name' and 'description', got: {entry.keys()}"
        )
        assert isinstance(entry["name"], str)
        assert entry["name"]
        assert isinstance(entry["description"], str)


@pytest.mark.asyncio
async def test_list_patterns_minimal_output_no_uri(list_tool):
    """The 'uri' field from the resource format must not leak into tool output."""
    result = await list_tool.list_blockchain_patterns()
    assert result
    for entry in result:
        assert "uri" not in entry, "tool output must not include 'uri'"


@pytest.mark.asyncio
async def test_list_patterns_category_filter_l2_scaling(list_tool):
    """category='l2-scaling' returns only l2-scaling patterns."""
    result = await list_tool.list_blockchain_patterns(category="l2-scaling")
    assert result
    assert all(isinstance(e["name"], str) for e in result)
    names = {e["name"] for e in result}
    assert "zk-rollup" in names
    assert "state-channel" in names


@pytest.mark.asyncio
async def test_list_patterns_category_filter_bridge(list_tool):
    """category='bridge' returns only bridge patterns (e.g. lock-mint-bridge)."""
    result = await list_tool.list_blockchain_patterns(category="bridge")
    assert result
    names = {e["name"] for e in result}
    assert "lock-mint-bridge" in names


@pytest.mark.asyncio
async def test_list_patterns_category_unknown_returns_empty(list_tool):
    """Unknown category returns empty list (graceful, not error)."""
    result = await list_tool.list_blockchain_patterns(category="not-a-real-category")
    assert result == []


@pytest.mark.asyncio
async def test_list_patterns_domain_filter(list_tool):
    """domain filter matches against category/layer."""
    result = await list_tool.list_blockchain_patterns(domain="bridge")
    assert isinstance(result, list)
    unfiltered = await list_tool.list_blockchain_patterns()
    assert len(result) <= len(unfiltered)


@pytest.mark.asyncio
async def test_get_pattern_returns_full_json(get_tool):
    """get_blockchain_pattern returns the complete pattern dict."""
    result = await get_tool.get_blockchain_pattern(name="zk-rollup")
    assert isinstance(result, dict)
    assert result["name"] == "zk-rollup"
    for field in ("category", "context", "benefits", "tradeoffs", "quality_attributes"):
        assert field in result, f"Missing required field: {field}"


@pytest.mark.asyncio
async def test_get_pattern_unknown_raises_tool_error(get_tool):
    """Unknown pattern name raises ToolError."""
    with pytest.raises(ToolError, match="Pattern not found"):
        await get_tool.get_blockchain_pattern(name="does-not-exist-xyz")


@pytest.mark.asyncio
async def test_get_pattern_pipe_and_filter(get_tool):
    """Spot-check: state-channel pattern is retrievable."""
    result = await get_tool.get_blockchain_pattern(name="state-channel")
    assert result["name"] == "state-channel"
    assert result["category"] == "l2-scaling"


def test_factory_functions_return_instances(loader):
    """Factory functions return correctly-typed instances."""
    list_inst = list_blockchain_patterns_tool(loader)
    get_inst = get_blockchain_pattern_tool(loader)
    assert isinstance(list_inst, ListBlockchainPatternsTool)
    assert isinstance(get_inst, GetBlockchainPatternTool)


@pytest.mark.asyncio
async def test_list_patterns_wraps_loader_errors(list_tool):
    """Loader exception surfaces as ToolError with ERROR_PATTERN_CATALOG prefix."""
    with patch.object(list_tool._pattern_resource._loader, "load_all", side_effect=RuntimeError("disk on fire")):
        with pytest.raises(ToolError) as exc_info:
            await list_tool.list_blockchain_patterns()

    assert ERROR_PATTERN_CATALOG in str(exc_info.value)
    assert "disk on fire" in str(exc_info.value)


@pytest.mark.asyncio
async def test_get_pattern_wraps_loader_errors_but_preserves_not_found(get_tool):
    """Loader exception → ToolError with ERR_013; not-found ToolError passes through."""
    # Unexpected loader failure path
    with patch.object(get_tool._pattern_resource._loader, "get_by_name", side_effect=RuntimeError("disk on fire")):
        with pytest.raises(ToolError) as exc_info:
            await get_tool.get_blockchain_pattern(name="zk-rollup")
    assert ERROR_PATTERN_CATALOG in str(exc_info.value)
    assert "disk on fire" in str(exc_info.value)

    # Not-found path — original ToolError must survive unmodified
    with patch.object(get_tool._pattern_resource._loader, "get_by_name", return_value=None):
        with pytest.raises(ToolError) as exc_info:
            await get_tool.get_blockchain_pattern(name="does-not-exist-xyz")
    assert ERROR_PATTERN_CATALOG not in str(exc_info.value)
    assert "Pattern not found" in str(exc_info.value)
