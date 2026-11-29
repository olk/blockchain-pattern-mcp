# How Domain & Style Are Selected

Analysis of how the blockchain-pattern-mcp server derives the target **domain** and the blockchain **style** from a user's description (requirements + domain inputs).

## Two Different Vocabularies (`src/schemas/enums.py`)

- **`BlockchainDomain`** (`src/schemas/enums.py:99`) — the 24 category/layer slugs (`bridge`, `l2-scaling`, `defi-trading`, `wallet`, ...) used only for pattern filtering.
- **`BlockchainStyle`** (`src/schemas/enums.py:146`) — the 109 canonical pattern names (`zk-rollup`, `optimistic-rollup`, `erc4337`, `state-channel`, ...) = the file names in `pattern/*.json`.

Domain answers *"which patterns apply?"*; style names *"which blockchain design was chosen?"*.

## Entry Point

User calls `design_blockchain(requirements, domain, override_style=None)` — `src/tools/design.py` (`DesignBlockchainTool.design`).

Domain is a **user-supplied parameter**, not LLM-classified. It flows into `run_design()` → Workflow `_orchestrate` step (`src/pipeline.py:1196`), which runs ANALYZE then:

```python
design_loop(style=style or analysis_result.recommended_style)
```

So the style is either user-overridden or derived in ANALYZE.

## DOMAIN Selection = Hybrid Retrieval, Not Classification

In `analyze()` (`src/pipeline.py:697`):

1. **Normalize**: `domain.lower().replace(" ", "-")`, then alias mapping via `_normalize_domain_slug` (`src/patterns/loader.py:91`, table at `src/patterns/loader.py:67` — e.g. `defi` → `defi-primitive`, `layer-2` → `l2-scaling`, `wallets` → `wallet`)
2. **Index corpus**: the 24 unique slugs collected from every pattern's `category` and `layer` build the FAISS + BM25 indexes — `_build_retrievers` `src/pipeline.py:1270`
3. **Two-leg retrieval** (`HybridPatternRetriever.retrieve`, `src/patterns/retriever.py:353`):
   - Dense leg embeds the *raw* domain string → FAISS
   - BM25 leg matches the *normalized* slug tokens
   - Different queries per leg is intentional
4. **Fusion + rerank**: relative_score fusion (per-leg min-max normalization; leg weights default to dense 0.7 / BM25 0.3, tunable via `RETRIEVAL_DENSE_WEIGHT` / `RETRIEVAL_BM25_WEIGHT`, sum-to-1 validated — see `docs/retrieval-fusion-modes.md`), then mandatory TEI cross-encoder rerank capped at `rerank_top_n=10` — `src/patterns/retriever.py` (`_ensure_fusion_retriever`, rerank block)
5. **Slug → patterns**: `filter_by_domain(slug)` (`src/patterns/loader.py:279`); a pattern matches when the normalized slug equals its `category` **or** its `layer`. Pattern score = max fusion score over matching slugs.
6. **Fallback**: empty result or best score < `min_fusion_score` → `state-channel` tagged `is_fallback=True` — `src/patterns/retriever.py:577` (`DEFAULT_FALLBACK_PATTERN_NAME` at `src/patterns/retriever.py:83`)

The retrieval runs off the event loop via `asyncio.to_thread`.

## STYLE Selection = Requirements-Weighted Scoring

Also in ANALYZE:

1. **LLM weight extraction** (`_extract_requirement_weights`, `src/pipeline.py:1645`):
   - One small LLM call maps requirements → 8 quality-attribute weights 0–1 (`security`, `cost_efficiency`, `scalability`, `decentralization`, `composability`, `liquidity`, `simplicity`, `privacy`)
   - All-zero result retries once, then unweighted mean
   - Convex smoothing `w' = α·w + (1−α)/n`, α=0.7
2. **Deterministic scoring** (`_score_patterns`, `src/pipeline.py:1718`):
   - `analysis_score = Σ(w·quality_attributes)/Σw × 10` (0–100 scale)
   - Fusion score min-max normalized to 0–100
   - `blended = 0.7·analysis + 0.3·fusion` (weights: `src/config.py:244` and `src/config.py:252`)
   - Top `top_k_patterns=5` kept **after** scoring (`src/config.py:203`)
3. **Style decision** (`_select_recommended_style`, `src/pipeline.py:1771`):
   - Explicit `override_style` always wins
   - Else top pattern's **name** becomes `recommended_style` if its `analysis_score >= style_score_threshold=50` (`src/config.py:237`)
   - Else fallback to `state-channel`

## Style Drives Generation & Final Validation

- Cached system prompt: a `<role>` block naming the resolved style (production blockchain design), `<style_shape>` guidance per style, and hard enum constraints listing valid styles — `_generate_system_prompt_cached` `src/pipeline.py:225`
- User prompt embeds requirements/domain/style/pattern context
- Output must parse into `BlockchainDesign` whose `overview.style` is a `BlockchainStyle` member
- `design_loop` retries up to `max_tries=3`, keeping the best `overall_quality` (`src/pipeline.py:1036`)
- `final_style = best_design.overview.style.value`
- Runner-ups exposed as `alternative_styles` (`_style_candidates` `src/pipeline.py:1801`)

## Summary

| Aspect | Mechanism | Where decided |
|---|---|---|
| Domain | Hybrid retrieval (BM25 + dense + cross-encoder rerank) over curated `BlockchainDomain` slugs | `HybridPatternRetriever.retrieve` |
| Style | Requirements-weighted pattern ranking, threshold-gated, override-precedent | `_score_patterns` + `_select_recommended_style` in ANALYZE |

**Domain = retrieval problem; style = scored decision.**
