# Blockchain Pattern MCP — Client Demo

A standalone Python script that connects to a running MCP server over HTTP and
calls one tool with a cross-chain bridge requirements string, then pretty-prints
the JSON result:

- `analyze_blockchain` (default) — ANALYZE phase only: recommended style,
  selected patterns with scores, matched domains. Fast; no design generated.
- `design_blockchain` (`--tool design`) — full design artifact: analyze →
  generate → evaluate → refine. Long-running (5–10 minutes).

## Quick Start

**Terminal 1 — start the server:**

```bash
python -m src.main
# Server listens on http://0.0.0.0:8823/mcp (dev compose host port)
```

**Terminal 2 — run the client:**

```bash
uv run python examples/blockchain_client.py                  # analyze (fast)
uv run python examples/blockchain_client.py --tool design    # full design

# or via make (server on http://localhost:8823/mcp):
make client-analyze
make client-design
```

## Output

### analyze (default)

The script prints a single JSON object to stdout containing:

| Key | Description |
|---|---|
| `recommended_style` | Style derived from the top-scoring pattern (or `state-channel` below the style threshold) |
| `selected_patterns` | Ranked catalogue patterns with `analysis_score`, `fusion_score`, `fusion_score_normalized` and `blended_score` |
| `quality_metrics` | Aggregated quality metrics from the analysis |
| `strengths` / `weaknesses` / `recommendations` | Deterministic narrative for this selection |
| `matched_domains` | Top retrieved domain slugs with fusion/rerank scores |
| `is_fallback` | `true` when no real domain match was found |

The exact ranking depends on the requirement weights the server extracts, but
the bridge text above targets the bridge family (e.g. `lock-mint-bridge`,
`light-client-bridge`, `optimistic-bridge`); no components, relationships or
API contracts are generated.

### design (`--tool design`)

The full `PipelineResult`:

| Key | Description |
|---|---|
| `design` | `BlockchainDesign`: overview, components, relationships, API/data/event contracts, quality attributes |
| `evaluation` | `BlockchainEvaluation`: summary, metrics, recommendations |
| `attempts` | Number of generate attempts performed |
| `final_style` | Delivered blockchain style |
| `final_quality_score` | Best-attempt quality score |
| `quality_metrics` | Aggregated analysis metrics |
| `alternative_styles` | Runner-up patterns from the analyze phase |
| `matched_domains` / `is_fallback` | Retrieval provenance and fallback flag |

## Customising

```python
SERVER_URL = "http://localhost:8823/mcp"
BRIDGE_REQUIREMENTS = "..."     # your own requirements text
DOMAIN = "bridge"                # a catalogue category/layer slug
```

`domain` must be a slug the catalogue indexes (e.g. `bridge`,
`defi-trading`, `l2-scaling`); an unknown slug yields weak matches.

`BLOCKCHAIN_CLIENT_URL` overrides the server URL without editing the file.

## Async job trio

`examples/blockchain_client_async.py` demonstrates
`submit_blockchain_design_job` → `get_blockchain_design_status` →
`cancel_blockchain_design`. It polls the submitted job to a terminal state,
prints the design, then submits a throwaway second job and cancels it to show
the cancel path.

```bash
BLOCKCHAIN_CLIENT_URL=http://localhost:8823/mcp uv run python examples/blockchain_client_async.py
# or simply
make client-async
```

Polling interval: `BLOCKCHAIN_CLIENT_POLL_SECONDS` (default 15).

## Server LLM configuration

The demo requires a running server whose generator LLM is configured in the
**LlamaIndex LiteLLM** format — a LiteLLM model string of the form
`<provider>/<model>` (e.g. `openai/gpt-4o-mini`), set via `GENERATOR_PROVIDER`
and `GENERATOR_MODEL`. For the provider/model syntax reference see the
[LiteLLM Providers documentation](https://docs.litellm.ai/docs/providers);
for full configuration options see the main README's
[Generator LLM section](../README.md#generator-llm-llamaindex-litellm).

## Tips

Pipe the output to `jq` to inspect parts of the result:

```bash
# analyze (default)
uv run python examples/blockchain_client.py 2>/dev/null | jq '.recommended_style'
uv run python examples/blockchain_client.py 2>/dev/null | jq '.selected_patterns[].name'
uv run python examples/blockchain_client.py 2>/dev/null | jq '.matched_domains'

# design
uv run python examples/blockchain_client.py --tool design 2>/dev/null | jq '.design.overview'
uv run python examples/blockchain_client.py --tool design 2>/dev/null | jq '.design.components[].id'
uv run python examples/blockchain_client.py --tool design 2>/dev/null | jq '.evaluation.summary'
```
