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
Pattern access tools - MCP tools for listing and retrieving blockchain patterns.

These tools provide direct access to the pattern catalog without going through the
LLM-based pipeline. They are reliable alternatives to the MCP Resources, especially
in clients that have trouble with custom URI schemes (e.g. OpenCode's @-mention
handling of pattern:// URIs, see opencode#30928).

Blockchain:
- DP-4: Factory Pattern - Consistent tool initialization
- DP-5: Dependency Injection - Constructor injection of PatternLoader
"""

from __future__ import annotations

import logging
from typing import Annotated, Any

from fastmcp.exceptions import ToolError
from fastmcp.tools import tool
from mcp.types import ToolAnnotations
from pydantic import Field

from src.patterns.loader import _normalize_domain_slug
from src.resources.patterns import PatternResource
from src.text_validation import PatternName

logger = logging.getLogger(__name__)


ERROR_PATTERN_CATALOG = "ERR_013"

_VALID_CATEGORIES = (
    "account-abstraction",
    "bridge",
    "defi-primitive",
    "defi-trading",
    "developer-tooling",
    "governance",
    "identity",
    "l2-scaling",
    "lifecycle",
    "mev",
    "nft",
    "oracle",
    "privacy",
    "security",
    "storage",
    "token-standard",
)


class ListBlockchainPatternsTool:
    """
    MCP tool that lists blockchain patterns known to the server.

    Returns a minimal view (name + description) of each pattern, optionally
    filtered by category and/or domain. This is a read-only, low-latency
    alternative to the ``pattern://`` MCP resource that works reliably in all
    MCP clients (including OpenCode, where custom URI scheme @-mentions may
    fail due to opencode#30928).
    """

    def __init__(self, pattern_loader: Any) -> None:
        self._pattern_resource = PatternResource(pattern_loader)
        logger.debug("ListBlockchainPatternsTool initialized")

    @tool(
        name="list_blockchain_patterns",
        description=(
            "List all available blockchain patterns known to the server. "
            "Returns a minimal view with 'name' and 'description' for each pattern. "
            "Optional filters: 'category' (16 blockchain categories) and "
            "'domain' (matches against pattern category/layer)."
        ),
        tags={"blockchain", "patterns", "read"},
        annotations=ToolAnnotations(
            title="List Blockchain Patterns",
            read_only_hint=True,
            destructive_hint=False,
            idempotent_hint=True,
            open_world_hint=False,
        ),
    )
    async def list_blockchain_patterns(
        self,
        category: Annotated[
            str | None,
            Field(
                description=(
                    "Optional category filter. Valid values: "
                    + ", ".join(_VALID_CATEGORIES)
                    + ". Unknown values return an empty list."
                ),
            ),
        ] = None,
        domain: Annotated[
            str | None,
            Field(description="Optional domain filter. Matches pattern category or layer."),
        ] = None,
        _ctx: Any = None,
    ) -> list[dict[str, str]]:
        """
        List blockchain patterns, optionally filtered by category and/or domain.

        Args:
            category: Optional category filter (e.g. 'l2-scaling').
            domain: Optional domain filter (e.g. 'bridge').
            ctx: FastMCP context (unused; present for protocol conformance).

        Returns:
            List of minimal pattern descriptors: [{name, description}, ...].
        """
        try:
            category_lc = category.lower().strip() if category else None
            if category_lc and category_lc not in _VALID_CATEGORIES:
                return []

            all_patterns = self._pattern_resource._loader.load_all()

            if category_lc:
                all_patterns = [p for p in all_patterns if p.get("category") == category_lc]

            domain_lc = _normalize_domain_slug(domain) if domain else None
            if domain_lc:
                all_patterns = [
                    p for p in all_patterns
                    if domain_lc == _normalize_domain_slug(str(p.get("category", "")))
                    or domain_lc == _normalize_domain_slug(str(p.get("layer", "")))
                ]

            return [
                {
                    "name": p.get("name", ""),
                    "description": (p.get("context", "") or "")[:120],
                }
                for p in all_patterns
            ]
        except Exception as e:
            raise ToolError(
                f"{ERROR_PATTERN_CATALOG}: Failed to load pattern catalog: {e}"
            ) from e


class GetBlockchainPatternTool:
    """
    MCP tool that retrieves the full JSON of a single blockchain pattern.

    Look up by pattern name (e.g. 'zk-rollup', 'state-channel'). Raises a
    ToolError if the pattern does not exist. Read-only, low-latency alternative
    to the ``pattern://{name}`` MCP resource.
    """

    def __init__(self, pattern_loader: Any) -> None:
        self._pattern_resource = PatternResource(pattern_loader)
        logger.debug("GetBlockchainPatternTool initialized")

    @tool(
        name="get_blockchain_pattern",
        description=(
            "Get the full JSON of a single blockchain pattern by its name "
            "(e.g. 'zk-rollup', 'state-channel', 'optimistic-bridge'). "
            "Returns the complete pattern object including context, mechanism, "
            "invariants, participants, benefits, tradeoffs, quality_attributes, "
            "known_attacks, mitigations, audit_checklist, and best_practices. "
            "Raises an error if not found."
        ),
        tags={"blockchain", "patterns", "read"},
        annotations=ToolAnnotations(
            title="Get Blockchain Pattern",
            read_only_hint=True,
            destructive_hint=False,
            idempotent_hint=True,
            open_world_hint=False,
        ),
    )
    async def get_blockchain_pattern(
        self,
        name: Annotated[PatternName, Field(description="Pattern name, e.g. 'zk-rollup', 'state-channel'")],
        _ctx: Any = None,
    ) -> dict[str, Any]:
        """
        Retrieve the full JSON of an blockchain pattern by name.

        Args:
            name: Pattern name to look up.
            ctx: FastMCP context (unused; present for protocol conformance).

        Returns:
            The full pattern dict.

        Raises:
            ToolError: If no pattern with the given name exists.
        """
        try:
            data = self._pattern_resource.load_pattern(name)
            if data is None:
                raise ToolError(f"Pattern not found: {name}")
            return data
        except ToolError:
            raise
        except Exception as e:
            raise ToolError(
                f"{ERROR_PATTERN_CATALOG}: Failed to load pattern: {e}"
            ) from e


def list_blockchain_patterns_tool(pattern_loader: Any) -> ListBlockchainPatternsTool:
    """Factory: create ListBlockchainPatternsTool instance."""
    return ListBlockchainPatternsTool(pattern_loader=pattern_loader)


def get_blockchain_pattern_tool(pattern_loader: Any) -> GetBlockchainPatternTool:
    """Factory: create GetBlockchainPatternTool instance."""
    return GetBlockchainPatternTool(pattern_loader=pattern_loader)
