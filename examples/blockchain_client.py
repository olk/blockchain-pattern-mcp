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
Blockchain Pattern MCP — client demo

Connects to a running MCP server over HTTP and calls one tool with a
cross-chain bridge requirements string, then pretty-prints the JSON result:

- analyze_blockchain (default) — ANALYZE phase only: recommended style,
  selected patterns with scores, matched domains. Fast; no design generated.
- design_blockchain (--tool design) — full design artifact: analyze →
  generate → evaluate → refine. Long-running (minutes).

Usage:
    # Terminal 1: start the server
    $ python -m src.main

    # Terminal 2: run the client
    $ uv run python examples/blockchain_client.py                  # analyze (fast)
    $ uv run python examples/blockchain_client.py --tool design    # full design

Or pipe the JSON output:
    $ uv run python examples/blockchain_client.py 2>/dev/null | jq '.recommended_style'
    $ uv run python examples/blockchain_client.py --tool design 2>/dev/null | jq '.design.overview'

Requires:
    - MCP server running on http://localhost:8823/mcp (default)
    - Valid LLM credentials in the server's config
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
from typing import Any

import click
from fastmcp import Client  # type: ignore[attr-defined]

SERVER_URL = os.environ.get("BLOCKCHAIN_CLIENT_URL", "http://localhost:8823/mcp")

BRIDGE_REQUIREMENTS = """
Build a cross-chain token bridge between an L1 and an L2 that locks tokens in an
escrow contract on the source chain and mints a wrapped representation on the
destination chain. Relayers submit transfer attestations, and a fraud-proof
window lets any watcher challenge an invalid attestation before funds are
released. The bridge must support per-token rate limits that can be paused by a
guardian, replay protection via consumed message ids, and a light-client
verifier for destination-chain state so L2 -> L1 withdrawals do not depend on a
trusted oracle. Target: finality within 15 minutes on L1, per-transfer gas
under 120k for the mint leg, and no single key able to move user funds.
""".strip()

DOMAIN = "bridge"


TOOL_NAMES: dict[str, str] = {
    "analyze": "analyze_blockchain",
    "design": "design_blockchain",
}


async def call_blockchain_tool(server_url: str, tool: str) -> dict[str, Any]:
    """Connect to the MCP server and call the selected blockchain tool."""
    tool_name = TOOL_NAMES[tool]
    client = Client(server_url)

    async with client:
        tools = await client.list_tools()
        print(f"Connected to {server_url}", file=sys.stderr)
        print(f"Available tools: {[t.name for t in tools]}", file=sys.stderr)

        print(f"Calling {tool_name}(domain='{DOMAIN}')...", file=sys.stderr)
        result = await client.call_tool(
            tool_name,
            {
                "requirements": BRIDGE_REQUIREMENTS,
                "domain": DOMAIN,
            },
        )
        data: dict[str, Any] = result.data
        return data


def print_json(result: dict[str, Any]) -> None:
    """Pretty-print the tool result to stdout as JSON."""
    print(json.dumps(result, indent=2, ensure_ascii=False))


async def amain(tool: str) -> int:
    try:
        result = await call_blockchain_tool(SERVER_URL, tool)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        print(
            f"\nIs the MCP server running?\n  Start it with:  python -m src.main\n  Expected URL:   {SERVER_URL}",
            file=sys.stderr,
        )
        return 1

    print_json(result)
    return 0


@click.command()
@click.option(
    "--tool",
    type=click.Choice(tuple(TOOL_NAMES)),
    default="analyze",
    show_default=True,
    help="blockchain tool to call (design runs the full pipeline)",
)
def cli(tool: str) -> None:
    """Call analyze_blockchain (default) or design_blockchain on a running MCP server."""
    exit_code = asyncio.run(amain(tool))
    if exit_code:
        raise SystemExit(exit_code)


if __name__ == "__main__":
    cli()
