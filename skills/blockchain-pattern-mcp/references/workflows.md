# Workflows — blockchain-pattern MCP in OMP

Recipes for the four jobs this server is used for. Tool parameters and output fields are in
`skill://blockchain-pattern-mcp/references/tools.md`; the entry-point rules (deadline, job trio) are in `skill://blockchain-pattern-mcp/SKILL.md`.
`skill://blockchain-pattern-mcp/...` URIs resolve to files beside `SKILL.md` in this skill; bare `tools.md` / `workflows.md` names resolve against the session cwd and will dangle.


Every call below is a JSON write to a device:

```text
write xd://mcp__blockchain_pattern_<tool>  <json args>
```

---

## Pick the deliverable first

- A coding agent will write the implementation itself → **Recipe 0**: `analyze_blockchain`, guidance only.
- The caller wants the design artifact → **Recipe 1** (job trio) or **Recipe 2** (one-shot).
- Style and patterns already chosen → **Recipe 3**.

---

## Recipe 0 — Analyze-only guidance for a coding agent that writes its own code

Use this when the agent will implement the system itself. `analyze_blockchain` returns the
recommended style, top-k pattern cards (each with requirements-weighted `analysis_score`), an
aggregate 0–10 quality profile of those patterns, matched domains, requirement weights,
a style-fallback flag, and strengths/weaknesses/recommendations — no generated design.

There is no analyze-only job, so raise the server timeout first (Recipe 2); the call is one
lightweight LLM round trip (~1 minute), far cheaper than a design run.

```json
{"requirements": "Cross-chain bridge with fraud proofs and rate-limited mints", "domain": "bridge"}
```

Write the code against `selected_patterns` — each card carries context, mechanism, invariants,
benefits, tradeoffs, known attacks, mitigations, and an audit checklist. `analysis_score` is the
requirements-weighted ranking score; `quality_metrics` is only the aggregate quality profile of
those patterns (the mean of their `quality_attributes`) — the per-attribute requirement weights
arrive separately in `requirement_weights` (0.0–1.0 each). `is_fallback: true` (or
`style_fallback: true`) means the `state-channel` placeholder won: do not code against
`recommended_style`; pick a real style explicitly or ask.

When the caller wants the design artifact instead (components, relationships, API contracts, data
models, event contracts, plus the evaluation), use Recipe 1.

---

## Recipe 1 — Full design via the job trio (default for design-artifact callers)

Use this whenever the user wants a design. With OMP's default 30 s deadline the job-trio calls
are also the only ones that fit: the analyse, generate, and evaluate legs each take minutes
and are aborted by the deadline, while `design_blockchain` alone runs 5–10 minutes.

**Step 1 — submit** (returns in milliseconds):

```json
{"requirements": "Cross-chain token bridge between an L1 and an L2: lock tokens in an escrow contract on the source chain, mint a wrapped representation on the destination chain, relayers submit transfer attestations, a fraud-proof window lets watchers challenge invalid attestations, per-token rate limits pausable by a guardian, replay protection via consumed message ids, light-client verification of destination-chain state",
 "domain": "bridge"}
```

→ `{"job_id": "df4d6e18-…", "status": "pending", "message": "Job df4d6e18-… created. Poll …"}`

**Step 2 — record the `job_id`** before polling. There is no job-listing tool; the id is the only
handle, and the server persists it in SQLite (`~/.config/blockchain-pattern-mcp/jobs.db`, override
`BLOCKCHAIN_PATTERN_JOBS_DB`), so a later turn or a restarted client can still resume polling it.
Write it to a scratch file (e.g. `.omp/blockchain-pattern-job.txt`) if the poll loop may outlive
the turn.

**Step 3 — poll** every 10–30 s with `{"job_id": "df4d6e18-…"}`:

| `status` | Action |
|----------|--------|
| `pending` / `running` | wait, poll again |
| `completed` | read `result.design` and `result.evaluation` |
| `failed` | report `error` (carries `ERR_009:` for provider failures, `ERR_999:` otherwise) |
| `cancelled` | report; offer to resubmit |

Between polls, interleave useful work (or `bash sleep 15`); the poll call itself is milliseconds.

**Step 4 — cancel** if the user changes their mind or the job is no longer needed:

```json
{"job_id": "df4d6e18-…"}
```

→ `{"status": "cancelled", "cancelled": true, "task_was_running": true, …}` — takes effect at the
next stage boundary, so up to one LLM call may still land (and is then discarded).

**What the pipeline did:** analyse (style + top-k patterns) → generate → evaluate → refine while
the best score stays below 50, up to `retrieval.max_tries` generate attempts (config default 3).
Expect the whole job to land in the 5–10 minute range.

---

## Recipe 2 — One-shot `design_blockchain`

Only for a user who prefers one blocking call and accepts a multi-minute turn. First add the
server (or raise the deadline on the existing entry) under `mcpServers` in `~/.omp/agent/mcp.json`:

```json
"mcpServers": {
  "blockchain-pattern": {
    "type": "http",
    "url": "http://localhost:8823/mcp",
    "timeout": 900000
  }
}
```

Port `8823` is the dev compose stack (README Path A, default); use `8813` for the persistent
systemd stack (Path B) — match the stack you actually run (see README.md / INSTALL.md).

- `timeout` is milliseconds; `0` disables the client-side deadline entirely.
- `OMP_MCP_TIMEOUT_MS` overrides every per-server value process-wide.
- A project `.omp/mcp.json` entry shadows the user entry; the user file's `disabledServers`
  beats `enabledServers` in every source.
- Run `/mcp reload` after editing, then confirm with `/mcp list`.

Then in one call:

```json
{"requirements": "L2 that executes EVM transactions off-chain, posts compressed batches to L1, and proves state transitions with validity proofs; withdrawals finalize after the proof verifies; escape hatch to force-include transactions via L1",
 "domain": "l2-scaling",
 "override_style": "zk-rollup"}
```

Expect 5–10 minutes; the result carries `design`, `evaluation`, `attempts`, `final_style`,
`quality_metrics`, `final_quality_score`, `matched_domains`, `is_fallback`, `alternative_styles`.
`override_style` is not validated against the style catalogue at call time: an unknown value flows
into generation as a generic style instead of erroring, but the design's `overview.style` must
still validate against the 109 `BlockchainStyle` values, so prefer a real name from
`list_blockchain_patterns`.

---

## Recipe 3 — Explore the catalog, then generate with chosen patterns

**List by category** (fast, no LLM):

```json
{"category": "mev"}
```

→ 3 patterns for `mev`; unknown categories return `[]`, so a typo looks like an empty
catalog — cross-check against the 16 valid category values in `skill://blockchain-pattern-mcp/references/tools.md`.

**Narrow by domain** instead when the category is unclear:

```json
{"domain": "l2-scaling"}
```

**Fetch a candidate in full:**

```json
{"name": "mev-boost-pattern"}
```

**Generate with the style and patterns you picked** (skips the analyse leg, one LLM round trip —
raise the timeout first, Recipe 2):

```json
{"requirements": "Block builder marketplace for an L2: proposers outsource block construction to competitive builders through a relay, builders bid for the right to build, the relay verifies bids and enforces payment before the proposer signs the header",
 "style": "mev-boost-pattern",
 "domain": "mev",
 "selected_patterns": ["mev-boost-pattern", "flashbots-protect", "timelock"]}
```

Pattern names are exact and are the file names in `pattern/`; useful ones here include
`mev-boost-pattern`, `mev-share-pattern`, `flashbots-protect`, `intent-solver-pattern`,
`cow-protocol-pattern`, `uniswapx-pattern`, `oracle-pattern`, `on-chain-aggregation`,
`reentrancy-guard`, `checks-effects-interactions`, `pull-over-push`, `multisig`, `timelock`,
`state-channel`, `zk-rollup`, `optimistic-rollup`. Unknown `selected_patterns` entries are
skipped with a log line, not an error.

---

## Recipe 4 — Evaluate an existing design

```json
{"blockchain": {"overview": {"style": "lock-mint-bridge", "category": "bridge",
                             "principles": ["no-single-key-custody", "rate-limited-mints"],
                             "constraints": ["15-minute-finality"]},
                "components": [{"id": "escrow-contract", "name": "Source Escrow", "type": "smart-contract",
                                "description": "Locks source-chain tokens for a transfer",
                                "responsibilities": ["lock tokens", "emit transfer event"],
                                "interfaces": ["Solidity"], "technology_stack": ["Foundry", "Solidity"]},
                               {"id": "relayer", "name": "Relayer", "type": "off-chain-worker",
                                "description": "Submits transfer attestations to the destination chain",
                                "responsibilities": ["attestation submission"],
                                "interfaces": ["JSON-RPC"], "technology_stack": ["viem", "TypeScript"]}],
                "relationships": [{"source": "relayer", "target": "escrow-contract",
                                   "type": "event-stream", "description": "Consumes lock events"}],
                "quality_attributes": {"security": "7", "decentralization": "6"}},
 "criteria": "security, decentralization, liquidity",
 "domain": "bridge"}
```

Returns `{summary, metrics, recommendations, integrity_findings}` — `summary` is a string carrying
the overall `n/100` score, `metrics` maps attribute → score on a **0–10** scale (including
`overall_quality`), `recommendations` is a flat string list (the per-area map is flattened, each
entry tagged with the component it targets), and `integrity_findings` lists advisory DIV-N
cross-reference notes on the supplied design (never blocking). The call is an LLM round trip —
minutes, so it needs the raised timeout from Recipe 2.

Input validation is strict: `overview.style` must be one of the 109 `BlockchainStyle` values,
`overview.category` one of the 16 categories, `principles` needs at least one entry, and every
component needs a kebab-case `id` plus a non-empty `responsibilities` list — otherwise
`ERR_012: overview failed validation` comes back quickly, before any LLM work. See the design
dict shape in `skill://blockchain-pattern-mcp/references/tools.md` for the minimum viable payload.

Report order: state the overall score first, then metrics below ~7 on the 0–10 scale, then the
recommendations grouped by the component/attribute they target.

---

## Recipe 5 — Prompts (both routes)

Interactive TUI — one slash command per server prompt, `key=value` args, quote multi-word values:

```text
/blockchain-pattern:design_blockchain_workflow requirements="cross-chain token bridge with fraud proofs" domain="bridge" style="optimistic-rollup"
/blockchain-pattern:explore_pattern_catalog domain="defi-trading" category="mev"
/blockchain-pattern:evaluate_my_blockchain focus="security"
/blockchain-pattern:compare_blockchain_styles style_a="zk-rollup" style_b="optimistic-rollup" requirements="L2 with cheap transfers and L1-grade finality"
```

`/mcp prompts` lists the connected prompts; `/mcp resources` lists resources.

Non-interactive (agent-driven, works in scripts and headless runs):

```json
{"name": "design_blockchain_workflow",
 "arguments": {"requirements": "…", "domain": "bridge", "style": "optimistic-rollup"}}
```

→ `{"messages": [{"role": "user", "content": "…"}]}`; follow the returned instructions in the
current turn. `list_prompts` (no args) enumerates prompt names and arguments.

Cost note: `compare_blockchain_styles` triggers two `generate_blockchain` calls — roughly 2×
tokens and latency, and each one needs a raised timeout. If the two designs score within ~5 points
of each other, say so and pick either.

---

## Interpreting results

### `final_quality_score`

0–100. ≥ 75 strong; 50–74 workable with named tradeoffs; < 50 means the pipeline regenerated and
still returned its best attempt — surface `evaluation.recommendations` instead of presenting the
design as finished.

### `attempts`

| Value | Meaning |
|-------|---------|
| 1 | succeeded first try |
| 2 | first attempt scored below `min_quality_score` (50); the retry succeeded |
| 3 | two retries — the default `retrieval.max_tries` ceiling |

`attempts > 1` is the loop self-healing, not a failure — read the recommendations to see what
changed.

### `evaluation.recommendations`

A map keyed by area (`{"security": [...], "decentralization": [...]}`) inside `design_blockchain` /
job results; `evaluate_blockchain` flattens it to a list. Fix critical findings first — metric
score < 70 on the pipeline's 0–100 scale (the workflow prompts' "below 75/70" thresholds refer to
the same 0–100 scale) — then work down the attributes the user cares about. The eight quality
attributes are `security`, `cost_efficiency`, `scalability`, `decentralization`, `composability`,
`liquidity`, `simplicity`, `privacy`.

### `matched_domains` and fallback

Top domain slugs with `fusion_score` and `rerank_score`. When the top `analysis_score` is below
`retrieval.style_score_threshold` (50), `recommended_style` is substituted with `state-channel`
(`style_fallback: true`; `selected_patterns` still holds the real candidates). `is_fallback: true`
is the rarer empty-recall case instead. Either way this is expected behaviour — pass
`override_style` (design/submit) or `style` (generate) when the requirement clearly calls for another style.

### `alternative_styles`

`{name, score}` runner-ups — present in `design_blockchain` and job results, excluding the
delivered `final_style` and empty when the pipeline fell back. (The bare `analyze_blockchain`
call returns `selected_patterns` with `analysis_score` instead.) Use them to present a genuine
second option — e.g. `optimistic-rollup` → `zk-rollup` — instead of an invented comparison.

---

## Troubleshooting (OMP-specific)

| Symptom | Cause | Fix |
|---------|-------|-----|
| `MCP failure … failure: timeout … Request timeout after 30000ms` | OMP's per-request MCP deadline; server progress notifications do not extend it | use the job trio, or set `"timeout": 900000` (or `0`) for `blockchain-pattern` and `/mcp reload`. The aborted call's outcome is unknown — a job submitted before the timeout can still be polled; a one-shot call was discarded |
| `read mcp://pattern://erc4337` says `Pattern not found: erc4337` | `pattern://` (and `template://`, `component://`) are registered by both pattern servers; OMP picked the sibling | read patterns via `get_blockchain_pattern` |
| `read mcp://template://modular-blockchain-template` says `Template not found` | same sibling collision; the template exists on this server | use a client where the target server is unambiguous, or skip templates |
| `ERR_012: overview failed validation` on evaluate | hand-written design failed schema validation | use the design dict shape in `skill://blockchain-pattern-mcp/references/tools.md`; check `overview.style`/`category` and component `id`/`responsibilities` |
| `1 validation error for call[analyze] …` (no `ERR_` code) | FastMCP schema validation rejected the argument before the tool ran | fix the argument (blank/stripped requirements, control characters, over-length strings) |
| Tool list changed / calls fail after an edit to `src/` | OMP keeps stale MCP connections | `/mcp reload` (full) or `/mcp reconnect blockchain-pattern` |
| `ERR_009` | LLM provider problem on the server side (model, credentials, quota) | report the message; do not retry blindly — check the server's generator config |
| Job stuck in `running` past ~15 min | server-side pipeline stall or provider hang | `cancel_blockchain_design`, then resubmit; check server logs |
