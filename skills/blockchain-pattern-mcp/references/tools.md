# Tool reference — blockchain-pattern MCP server

OMP-native reference for the `blockchain-pattern` server. The deadline policy that decides which entry point to use and the domain/style vocabulary live in `skill://blockchain-pattern-mcp/SKILL.md`; this file carries the per-tool parameter and output detail. Everything below was read off the server source (`src/tools/`, `src/resources/`, `src/mcp_prompts/`) and the frozen pattern catalogue in `pattern/`.

`skill://blockchain-pattern-mcp/...` URIs resolve to files beside `SKILL.md` in this skill; bare `SKILL.md` / `tools.md` names resolve against the session cwd and will dangle.

## How to call a tool

```text
write  xd://mcp__blockchain_pattern_<tool>     JSON args object → result
read   xd://mcp__blockchain_pattern_<tool>     device doc + live input schema
```

- Device names come from the server name lowercased with `-` → `_`; `blockchain-pattern` owns `mcp__blockchain_pattern_*`.
- Args and results are JSON. On a schema mismatch the error echoes the schema — fix the JSON and retry the same device.
- Do not send FastMCP's injected `_ctx` parameter (it appears in `list_blockchain_patterns` / `get_blockchain_pattern` schemas but is server-side).
- Every call is bounded by OMP's MCP deadline (`OMP_MCP_TIMEOUT_MS` → per-server `timeout` → 30 s). The job trio and catalog calls return in milliseconds; the LLM tools run for minutes and abort under the default deadline:

```text
MCP failure
server: blockchain-pattern
tool: analyze_blockchain
transport: http
stage: receive
failure: timeout
retryable: no
message: Request timeout after 30000ms
next: Check server health or increase the MCP timeout; the request outcome is unknown.
```

  A timeout does not prove the server stopped — the outcome is unknown, so raise `blockchain-pattern`'s `timeout` (or `OMP_MCP_TIMEOUT_MS`) before retrying any LLM tool; jobs submitted before the timeout keep running and can still be polled.

### Error codes

| Code | Meaning | Tools |
|------|---------|-------|
| `ERR_001` | requirements / domain / style failed printable-text validation inside the tool body | analyze, design, evaluate |
| `ERR_002` | no patterns found for the domain | analyze |
| `ERR_003` | generation failed | generate |
| `ERR_004` | supplied design does not meet minimum requirements | evaluate |
| `ERR_005` | a pattern record failed validation against the pattern schema | server startup (catalog load) |
| `ERR_009` | LLM provider error (credentials, quota, upstream failure) | analyze, generate, design, evaluate |
| `ERR_010` | configuration file not found | server startup |
| `ERR_011` | server initialization failed | server startup |
| `ERR_012` | malformed blockchain overview at an I/O boundary (`ERR_012: overview failed validation`) | evaluate input, generate/design output |
| `ERR_013` | pattern catalog could not be read (`ERR_013: Failed to load pattern catalog: …`) | list_blockchain_patterns, get_blockchain_pattern |
| `ERR_404` | unknown `job_id` (`ERR_404: Job '<id>' not found.`) | get_blockchain_design_status, cancel_blockchain_design |
| `ERR_999` | unexpected error captured by the background job task | submit_blockchain_design_job |
| — | `Pattern not found: <name>` (no code) | get_blockchain_pattern |

Most malformed arguments never reach the tool body: the FastMCP schema validator rejects them first with a raw Pydantic error text, e.g. `1 validation error for call[analyze] requirements String should have at least 1 character` or `value contains disallowed character U+0000 (category Cc)`. Treat that text as the error report; there is no `ERR_` code for it.

## Group 1 — LLM pipeline tools

### `analyze_blockchain`

Derives style + pattern recommendations for a coding agent that will write the implementation
itself. Does not produce a design. Use `design_blockchain` when the caller wants the design
artifact.

```ts
{
  requirements: string;  // 1-100000 chars, printable text
  domain: string;        // 1-200 chars
}
```

Latency: one LLM round trip — tens of seconds, aborted by OMP's 30 s deadline. Not idempotent.

Output (flat object):

| Field | Content |
|-------|---------|
| `recommended_style` | top-scored `BlockchainStyle` value |
| `selected_patterns` | top-k patterns (default 5) with their full pattern cards plus `analysis_score` (0–100) |
| `quality_metrics` | aggregate 0–10 quality profile: per-attribute mean of the selected patterns' `quality_attributes` (`security`, `cost_efficiency`, `scalability`, `decentralization`, `composability`, `liquidity`, `simplicity`, `privacy`); not requirements-derived weights |
| `matched_domains` | `{slug, fusion_score, rerank_score}` retrieval results |
| `strengths`, `weaknesses`, `recommendations` | heuristic assessment derived from the selected patterns' quality attributes |
| `is_fallback` | `true` when no real domain match was found and the `state-channel` fallback was used |
| `requirement_weights` | per-attribute priorities (0.0–1.0) the LLM extracted from `requirements`; these drove the deterministic `analysis_score` ranking (may be `null`) |
| `style_fallback` | `true` when `recommended_style` is the `state-channel` fallback rather than the top-scored selected pattern (top `analysis_score` below `style_score_threshold`, or empty selection) |

### `generate_blockchain`

Skips the analyse leg: use it when the style and patterns are already known.

```ts
{
  requirements: string;
  style: string;                        // BlockchainStyle value, e.g. "optimistic-rollup"
  domain: string;
  selected_patterns?: string[] | null;  // exact pattern names, e.g. ["optimistic-rollup", "lock-mint-bridge"]
}
```

If `selected_patterns` is omitted it defaults to `[]`: no domain retrieval runs — the design is generated with zero pattern context. Pass explicit names (discover them via `analyze_blockchain` or the catalog tools); unknown names are skipped with a log line, not an error. Latency: one LLM round trip — minutes, so it aborts under OMP's default deadline exactly like `analyze_blockchain`. Not idempotent.

Output is the **design dict itself** (not wrapped in `design`): `overview`, `components`, `relationships`, `quality_attributes`, `api_contracts`, `shared_data_models`, `event_contracts` — see [Design dict shape](#design-dict-shape).

### `evaluate_blockchain`

```ts
{
  blockchain: Record<string, unknown>;  // design dict (see below)
  criteria: string;                     // 1-100000 chars, e.g. "security, decentralization, liquidity"
  domain: string;                       // 1-200 chars
}
```

Read-only for server state (`readOnlyHint: true`), but still an LLM call — minutes, aborts under the default deadline. Not idempotent.

Output is **flattened**, unlike the `evaluation` object inside `design_blockchain`:

```ts
{
  summary: string;                  // "Overall score: 35.0/100"
  metrics: Record<string, number>;  // per-attribute score on a 0-10 scale, incl. overall_quality
  recommendations: string[];        // flattened from the per-area map, each tagged with component + rationale
  integrity_findings: string[];        // advisory DIV-N cross-reference notes on the supplied design; never blocks
}
```

Input validation is strict — `ERR_012: overview failed validation` when the overview fails. `ERR_004` marks designs that meet the schema but not the minimum-requirements bar.

### `design_blockchain`

Full pipeline in one call: analyse → generate → evaluate → refine. Use it when the deliverable is
the design artifact itself (components, relationships, API contracts, data models, event contracts)
plus its evaluation; coding agents that will write the implementation themselves should call
`analyze_blockchain` instead.

```ts
{
  requirements: string;
  domain: string;
  override_style?: string | null;
}
```

Latency 5–10 minutes: the analyse, generate, and evaluate legs each take minutes, and the pipeline runs them per attempt (up to 3 attempts) → it aborts under OMP's default 30 s deadline. Use the job trio, or raise the server timeout first (see `skill://blockchain-pattern-mcp/SKILL.md`). Its tool description recommends using it directly and calls the job trio "only for clients with short request timeouts" — under OMP's deadline that advice is wrong.

Output (same schema as the job's `result`):

| Field | Content |
|-------|---------|
| `design` | full design dict (see below) |
| `evaluation` | full `BlockchainEvaluation`: `summary{overall_score 0-100, strengths, weaknesses, critical_findings}`, `metrics[]{name, score 0-100, description, findings, recommendations, reasoning}`, `recommendations{area: [...]}` |
| `attempts` | generate attempts performed (1–3 with the default `max_tries`) |
| `final_style` | confirmed style |
| `quality_metrics` | analysis-stage weights (0–10 per attribute) or `null` |
| `final_quality_score` | 0–100 score of the best attempt |
| `matched_domains` | retrieval slugs + fusion scores |
| `is_fallback` | `true` when the `state-channel` fallback was used |
| `alternative_styles` | `{name, score}` runner-ups (excludes the delivered `final_style`; empty when the pipeline fell back) |

Refinement loop: retries while the best score stays below `retrieval.min_quality_score` (default 50), up to `retrieval.max_tries` generate attempts (config default 3).

## Group 2 — async job trio

### `submit_blockchain_design_job`

```ts
{ requirements: string; domain: string; override_style?: string | null; }
```

Returns in milliseconds:

```json
{"job_id": "<uuid>", "status": "pending", "message": "Job <uuid> created. Poll get_blockchain_design_status('<uuid>') until status is 'completed', 'failed', or 'cancelled'."}
```

The tool's own description steers away from it ("ONLY use this when the calling client cannot wait") — under OMP's 30 s deadline that is the normal case. `override_style` is accepted without validation at submit time; the design's `overview.style` must still be a valid `BlockchainStyle`, so a bogus override surfaces inside the job, not as a submit error. Pass a real style name from `list_blockchain_patterns`.

### `get_blockchain_design_status`

```ts
{ job_id: string; }
```

Returns in milliseconds. Read-only and idempotent.

```json
{"job_id": "...", "status": "running", "message": "Job is actively running the design pipeline.", "created_at": "2026-10-24T09:18:43.674637+00:00", "updated_at": "2026-10-24T09:18:43.692172+00:00"}
```

| Status | `message` | Meaning |
|--------|-----------|---------|
| `pending` | `Job is queued, not yet started.` | queued, pipeline not started |
| `running` | `Job is actively running the design pipeline.` | poll again in 10–30 s |
| `completed` | `Job completed successfully.` | `result` holds the full design output |
| `failed` | `Job failed — see the error field.` | `error` carries `ERR_009:` / `ERR_999:` text |
| `cancelled` | `Job was cancelled by a cancel_blockchain_design call.` | report; offer to resubmit |

### `cancel_blockchain_design`

```ts
{ job_id: string; }
```

Returns in milliseconds:

```json
{"job_id": "...", "status": "cancelled", "cancelled": true, "task_was_running": true, "message": "Job ... cancelled. The background task will exit at its next cancellation checkpoint."}
```

Best-effort: the pipeline checks the flag at stage boundaries, so up to one LLM call may still complete and the result is then discarded. Jobs already `completed`, `failed`, or `cancelled` cannot be cancelled; unknown ids return `ERR_404`.

## Group 3 — read-only catalog

### `list_blockchain_patterns`

```ts
{ category?: string | null; domain?: string | null; }
```

Returns `[{name, description}]` — a minimal view of all 109 patterns. Read-only and idempotent.

- `category`: one of `account-abstraction`, `bridge`, `defi-primitive`, `defi-trading`, `developer-tooling`, `governance`, `identity`, `l2-scaling`, `lifecycle`, `mev`, `nft`, `oracle`, `privacy`, `security`, `storage`, `token-standard`; an unknown value returns `[]` (not an error).
- `domain`: matched against each pattern's `category` **and** `layer` (24 slugs, aliases normalized).

### `get_blockchain_pattern`

```ts
{ name: string; }   // exact pattern/style name, e.g. "erc4337", "optimistic-rollup"
```

Full pattern JSON. Read-only and idempotent. Unknown names raise `Pattern not found: <name>`.

All 109 names: `algorithmic-stablecoin`, `arweave-permanent`, `auto-compounding`, `bonding-curve-pattern`, `burn-mint-bridge`, `calldata-over-memory`, `calldata-storage`, `carbon-credit-tokenization`,
`ccip-messaging`, `cdp-maker`, `checks-effects-interactions`, `clone-factory-eip1167`, `concentrated-liquidity`, `constant-product-amm`, `conviction-voting`, `cow-protocol-pattern`,
`create2-deterministic`, `data-timestamping`, `dynamic-nft`, `eip2981-royalties`, `eip4844-blob`, `eip712-typed-data`, `erc1155`, `erc20-votes`, `erc3643-compliance`, `erc4337`, `erc4626-vault`,
`erc6551-tba`, `erc721`, `erc721a`, `erc721-burnable`, `erc721-enumerable`, `erc998-composable`, `eternal-storage-pattern`, `fhe-pattern`, `flashbots-protect`, `flash-loan`, `flash-swap`,
`green-blockchain-patterns`, `hybrid-stablecoin-frax`, `intent-solver-pattern`, `interest-rate-model`, `ipfs-gateway-fallback`, `ipfs-storage`, `layerzero-omnichain`, `light-client-bridge`,
`liquidation-mechanism`, `liquid-restaking-lrt`, `lock-mint-bridge`, `merkle-whitelist`, `meta-transactions-erc2771`, `mev-boost-pattern`, `mev-share-pattern`, `multi-chain-deployment`, `multisig`,
`native-restaking-eigenlayer`, `nonce-management`, `on-chain-aggregation`, `onchain-ai-inference`, `on-chain-governance`, `on-chain-metadata`, `optimistic-bridge`, `optimistic-rollup`,
`options-vault-ribbon`, `oracle-pattern`, `over-collateralized-lending`, `ownable`, `paymaster-pattern`, `perpetual-futures`, `plasma`, `plonk-pattern`, `pull-over-push`, `quadratic-voting`,
`rage-quit`, `rainbowkit-pattern`, `real-estate-tokenization`, `rebase-mechanism`, `reentrancy-guard`, `reveal-mechanism`, `rollup-as-a-service`, `royalty-enforcement`, `semi-fungible-tokens`,
`session-keys-pattern`, `sidechain-validator`, `smart-contract-pattern`, `snapshot-governance`, `social-recovery-pattern`, `soulbound-token`, `stable-swap-curve`, `staking-rewards`, `state-channel`,
`stealth-address-pattern`, `storage-packing`, `streaming-payments-sablier`, `timelock`, `tokenization`, `tokenized-treasury-rwa`, `transaction-replacement`, `transaction-status-tracking`,
`unchecked-math`, `uniswapx-pattern`, `user-operations-erc4337`, `validium`, `ve-tokenomics`, `walletconnect-protocol`, `wormhole-messaging`, `zk-rollup`, `zksnark-groth16`, `zkstark-pattern`.

The names are the file names in `pattern/` (minus `.json`) and match the `BlockchainStyle` enum used by `style`/`override_style` and `overview.style`.

Pattern JSON keys: `name`, `aliases`, `category`, `layer`, `context`, `mechanism`, `invariants`, `participants` (`{role, responsibility}`), `benefits`, `tradeoffs`, `quality_attributes` (1–10 per key, exactly the eight dims), `known_attacks`, `mitigations`, `audit_checklist`, `related_patterns`, `design_principles`, `best_practices`, `ecosystem`, `references`, `version`; optional `use_cases`, `avoid_when`, `anti_patterns`. The full contract is `docs/pattern-schema.json`.

## MCP resources

The server advertises one concrete resource and three templates:

| URI | Returns |
|-----|---------|
| `pattern://` | all patterns as `{uri, name, description}` (109 entries) |
| `pattern://{name}` | full pattern JSON (same as `get_blockchain_pattern`) |
| `template://{name}` | blockchain template — exactly one exists: `modular-blockchain-template` |
| `component://{type}` | component blueprint, keyed by the slugified participant role |

**OMP caveat:** the other pattern servers connected on this host register the same three schemes, and OMP picks the target server by connection order, not by resource ownership. A `read mcp://pattern://<name>` can therefore return the sibling's catalogue or a `Pattern not found` error even though this server serves the name. Use the tool route (`get_blockchain_pattern`, `list_blockchain_patterns`) instead of resource reads for patterns; component blueprints have no tool equivalent, so read `component://<slug>` only from a client where the target server is unambiguous.

Component slugs are `lower → strip non-word/space/hyphen → spaces/underscores → hyphens` applied to each `participants[].role` entry. Derived examples from the catalogue: `sequencer-operator`, `prover`, `l1-verifier-contract`, `batcher-data-submitter`, `pool-contract`, `liquidity-provider`, `bundler`, `paymaster`, `account-factory`, `relayer`. Technology options on a blueprint come from the pattern's `ecosystem` entries shorter than 60 chars, so long prose-style ecosystem entries are skipped by design.

## Prompts

Interactive OMP sessions expose each server prompt as a slash command `/blockchain-pattern:<prompt-name>` with `key=value` arguments (quote multi-word values); the fetch goes straight to the owning server, so unlike `mcp://` resource reads there is no sibling ambiguity.

| Prompt | Arguments | Effect |
|--------|-----------|--------|
| `design_blockchain_workflow` | `requirements*`, `domain` (default `general`), `style` | drives the full design workflow; `style` maps to `override_style` |
| `explore_pattern_catalog` | `domain`, `category` | catalog discovery with the live 109 pattern names embedded |
| `evaluate_my_blockchain` | `focus` | structures an existing design, then evaluates it |
| `compare_blockchain_styles` | `style_a*`, `style_b*`, `requirements*` | two designs side by side (~2× cost) |

Non-interactive route: `write xd://mcp__blockchain_pattern_get_prompt` with `{"name": "<prompt>", "arguments": {...}}` → `{"messages": [{"role": "user", "content": "..."}]}`; `list_prompts` (no args) enumerates them with their arguments. Inspect with `/mcp prompts` in the TUI.

## Tool annotations

As declared by the tool definitions:

| Tool | readOnlyHint | destructiveHint | idempotentHint |
|------|--------------|-----------------|----------------|
| `design_blockchain` | true | false | false |
| `analyze_blockchain` | true | false | false |
| `generate_blockchain` | true | false | false |
| `evaluate_blockchain` | true | false | false |
| `list_blockchain_patterns` | true | false | true |
| `get_blockchain_pattern` | true | false | true |
| `submit_blockchain_design_job` | false | false | false |
| `get_blockchain_design_status` | true | false | true |
| `cancel_blockchain_design` | false | true | false |
| `list_prompts` | true | false | true |
| `get_prompt` | true | false | true |

`readOnlyHint: true` on the LLM tools means server state is unchanged — it does not make them cheap or safe to call under the default deadline.

## Design dict shape

The dict returned by `generate_blockchain` (top level) and nested under `result.design` / `design` by the job trio and `design_blockchain`:

```json
{
  "overview": {
    "reasoning": "design rationale (required in generated designs, optional on input)",
    "style": "optimistic-rollup",
    "category": "l2-scaling",
    "principles": ["single-sequencer-with-escape-hatch"],
    "constraints": ["7-day-fraud-proof-window"]
  },
  "components": [
    {"id": "sequencer", "name": "Sequencer", "type": "off-chain-worker",
     "description": "Orders L2 transactions and posts batches to L1",
     "responsibilities": ["transaction ordering"],
     "interfaces": ["JSON-RPC"], "technology_stack": ["OP Stack", "Go"]}
  ],
  "relationships": [
    {"source": "sequencer", "target": "l1-verifier-contract", "type": "event-stream",
     "description": "Batch submission with state root commitment"}
  ],
  "quality_attributes": {"security": "7", "cost_efficiency": "8"},
  "api_contracts": [],
  "shared_data_models": [],
  "event_contracts": []
}
```

Validation rules that matter for hand-written input to `evaluate_blockchain` (each violation returns `ERR_012: overview failed validation`):

- `overview.style` — one of the 109 `BlockchainStyle` values above
- `overview.category` — one of the 16 `PatternCategory` values listed under `list_blockchain_patterns`
- `overview.principles` — at least one entry; `constraints`, `reasoning` optional
- `components[].id` — kebab-case (`^[a-z][a-z0-9_-]*$`); `name`, `type`, `description` non-empty; `responsibilities` at least one entry
- `relationships[]` — `source`, `target`, `type`, `description` required
- only `overview` and `components[].id/name/type/description/responsibilities` are strictly required; everything else may be omitted or empty

## Server-side knobs that change documented behaviour

Config lives in the server's `config/config.json` (env-overridable) — useful when a measured number here differs:

| Setting | Env | Default | Effect |
|---------|-----|---------|--------|
| `retrieval.max_tries` | `RETRIEVAL_MAX_TRIES` | 3 | max generate attempts before returning the best one |
| `retrieval.min_quality_score` | `RETRIEVAL_MIN_QUALITY_SCORE` | 50 | retry threshold on the 0–100 score |
| `retrieval.style_score_threshold` | `RETRIEVAL_STYLE_SCORE_THRESHOLD` | 50 | top `analysis_score` below this → `recommended_style: state-channel` + `style_fallback: true` |
| `retrieval.top_k_patterns` | `RETRIEVAL_TOP_K_PATTERNS` | 5 | patterns carried into generation |
| `tasks.heartbeat_interval_seconds` | `TASKS_HEARTBEAT_INTERVAL_SECONDS` | 30 | progress notifications (other clients only; OMP's deadline ignores them) |
| `pipeline.timeout_seconds` | `PIPELINE_TIMEOUT_SECONDS` | 1200 | wall-clock budget for one complete design run (all phases, all retries); expiry cancels the run and the call fails with `WorkflowTimeoutError` |
| `validation.max_retries` | `VALIDATION_MAX_RETRIES` | 2 | LLM-output repair retries on schema violations |
| `pattern_directory` | `PATTERN_DIRECTORY` | `/app/pattern` (image-baked catalogue) | where the 109 pattern JSON files live |
