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
Blockchain Pattern MCP — Async Job Trio Demo

Demonstrates the submit_blockchain_design_job + get_blockchain_design_status + cancel_blockchain_design
async job pattern using the FastMCP Client. Unlike the synchronous
`design_blockchain` tool (which blocks 5-10 minutes), the async trio
returns a job_id immediately and lets you poll for the result.

Usage:
    # Terminal 1: start the server
    $ docker compose -f docker/docker-compose.yml up --build

    # Terminal 2: run the client
    $ BLOCKCHAIN_CLIENT_URL=http://localhost:8823/mcp \
        uv run python examples/blockchain_client_async.py

Requires:
    - MCP server running at BLOCKCHAIN_CLIENT_URL (default http://localhost:8823/mcp)
    - Valid LLM credentials in the server's config
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
import time

from fastmcp import Client

SERVER_URL = os.environ.get("BLOCKCHAIN_CLIENT_URL", "http://localhost:8823/mcp")

POLL_EVERY = int(os.environ.get("BLOCKCHAIN_CLIENT_POLL_SECONDS", "15"))

REQUIREMENTS = """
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


async def amain() -> int:
    print(f"Connecting to {SERVER_URL}", file=sys.stderr)

    client = Client(SERVER_URL)
    async with client:
        try:
            # Step 1: start the job
            print("Starting design job...", file=sys.stderr)
            result = await client.call_tool(
                "submit_blockchain_design_job",
                {
                    "requirements": REQUIREMENTS,
                    "domain": DOMAIN,
                },
            )
            data = result.data
            job_id = data["job_id"]
            print(f"Job ID: {job_id}", file=sys.stderr)
            print(
                f"Polling every {POLL_EVERY} seconds. Press Ctrl+C to cancel.\n",
                file=sys.stderr,
            )

            # Step 2: poll until terminal state
            start_time = time.monotonic()
            while True:
                await asyncio.sleep(POLL_EVERY)
                status_result = await client.call_tool("get_blockchain_design_status", {"job_id": job_id})
                status_data = status_result.data
                elapsed = time.monotonic() - start_time

                status = status_data["status"]
                print(
                    f"[{elapsed:6.0f}s] status={status:10s}  message={status_data['message']}",
                    file=sys.stderr,
                )

                if status == "completed":
                    print("\n=== Design result ===", file=sys.stderr)
                    result_json = json.dumps(status_data.get("result") if status_data.get("result") else {}, indent=2)
                    print(result_json)
                    break

                if status == "failed":
                    print("\n=== Job failed ===", file=sys.stderr)
                    print(f"Error: {status_data.get('error', 'unknown')}", file=sys.stderr)
                    return 1

                if status == "cancelled":
                    print("\n=== Job cancelled ===", file=sys.stderr)
                    return 130

            # Step 3: demonstrate the cancel path on a throwaway second job.
            # Cancellation is best-effort: the pipeline checks the flag at stage
            # boundaries, so one in-flight LLM call may still complete (and is
            # then discarded).
            print("\n=== Cancel demo: starting a second job ===", file=sys.stderr)
            second = await client.call_tool(
                "submit_blockchain_design_job",
                {
                    "requirements": REQUIREMENTS,
                    "domain": DOMAIN,
                },
            )
            second_job_id = second.data["job_id"]
            print(f"Second job ID: {second_job_id}", file=sys.stderr)

            cancelled = await client.call_tool(
                "cancel_blockchain_design",
                {"job_id": second_job_id},
            )
            print("\n=== Cancel result ===", file=sys.stderr)
            print(json.dumps(cancelled.data, indent=2), file=sys.stderr)
            return 0

        except Exception as exc:
            print(f"Error: {exc}", file=sys.stderr)
            print(
                f"\nIs the MCP server running?\n"
                f"  Start it with:  docker compose -f docker/docker-compose.yml up\n"
                f"  Expected URL:   {SERVER_URL}",
                file=sys.stderr,
            )
            return 1


def main() -> int:
    return asyncio.run(amain())


if __name__ == "__main__":
    sys.exit(main())
