---
title: 'GitHub - erhnysr/hermes-ritual-bridge: On-chain LLM inference bridge for Hermes
  AI agents via Ritual Chain''s native inference precompile (0x0802) — deployed &
  tested on testnet · GitHub'
id: github-erhnysrhermes-ritual-bridge-on-chain-llm-inference-bridge-for-hermes-ai-a
tags:
- ai-inference
created: '2026-10-24T10:48:44.208286Z'
source: https://github.com/erhnysr/hermes-ritual-bridge
source_domain: github.com
fetched_at: '2026-10-24T10:48:44.206771Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - erhnysr/hermes-ritual-bridge: On-chain LLM inference bridge for Hermes AI agents via Ritual Chain's native inference precompile (0x0802) — deployed & tested on testnet · GitHub
Skip to content
You signed in with another tab or window.
Reload
to refresh your session.
You signed out in another tab or window.
Reload
to refresh your session.
You switched accounts on another tab or window.
Reload
to refresh your session.
Dismiss alert
main
Branches
Tags
Go to file
Code
Open more actions menu
Latest commit
History
7 Commits
7 Commits
Folders and files
Name
Name
Last commit message
Last commit date
contracts
contracts
scripts
scripts
skills/
hermes-ritual-llm
skills/
hermes-ritual-llm
test
test
verification
verification
.env.example
.env.example
.gitignore
.gitignore
.solhint.json
.solhint.json
LICENSE
LICENSE
README.md
README.md
hardhat.config.ts
hardhat.config.ts
package-lock.json
package-lock.json
package.json
package.json
tsconfig.json
tsconfig.json
View all files
Repository files navigation
hermes-ritual-bridge
A Solidity bridge that gives a
Hermes AI agent
access to decentralized,
on-chain LLM inference via
Ritual Chain's native LLM precompile (
`0x0802`
)
.
The agent submits a text prompt to
`HermesRitualLLM`
; the contract calls the
enshrined LLM precompile; Ritual's TEE-verified executor runs the model
(
`zai-org/GLM-4.7-FP8`
) off-chain and the result is settled back into the same
transaction (short-running async —
no callback
). The decoded assistant text
is stored and emitted on-chain. Fees are paid in RITUAL through
RitualWallet
.
This is not a token bridge. "Bridge" here means bridging Hermes → Ritual inference.
How it works
```
Hermes agent ──ask(executor, prompt)──▶ HermesRitualLLM ──call──▶ 0x0802 (LLM precompile)
                                              │                          │  TEE executor
                                              │                          ▼  runs GLM-4.7-FP8
                                              │◀── settled response (same tx, fulfilled replay)
                                              ▼
                                    store + emit InferenceCompleted(id, hasError, content)
```
Ritual reference (Chain ID 1979)
Item
Value
LLM precompile
`0x0000000000000000000000000000000000000802`
RitualWallet
`0x532F0dF0896F353d8C3DD8cc134e8129DA2a3948`
TEEServiceRegistry
`0x9644e8562cE0Fe12b4deeC4163c064A8862Bf47F`
Model (pinned)
`zai-org/GLM-4.7-FP8`
(64K context)
Interface, ABI, and addresses follow the official
`ritual-foundation/ritual-dapp-skills`
reference (skills:
`ritual-dapp-llm`
,
`ritual-dapp-wallet`
,
`ritual-dapp-da`
).
Contract API —
`HermesRitualLLM`
`ask(address executor, string prompt) → uint256 id`
— JSON-escapes the prompt,
wraps it as a single user message, and requests inference.
`askWithMessages(address executor, string messagesJson) → uint256 id`
— pass a
full OpenAI-style messages array (system prompts / multi-turn).
`inferences(uint256 id)`
— stored result:
`hasError`
, decoded
`content`
,
`finishReason`
,
`errorMessage`
, and raw
`completionData`
for off-chain decode.
`decodeCompletion(bytes)`
— pull assistant text + finish reason from raw bytes.
Fees:
`depositFees(lockDuration)`
,
`depositForAgent(agent, lockDuration)`
,
`feeBalance()`
,
`withdrawFees(amount, to)`
.
Admin (owner):
`setTtl`
,
`setMaxCompletionTokens`
,
`setTemperature`
,
`transferOwnership`
.
Usage outline
Fund fees.
Deposit RITUAL into RitualWallet before inference. The chain
escrows a worst-case (~0.31 RITUAL) per in-flight call and refunds the rest;
deposit at least ~0.5 RITUAL.
The LLM fee is charged to the transaction
signer (the EOA), not the contract
— confirmed on testnet: the chain recovers
the signer from the original tx. So fund the signing EOA directly
(
`RitualWallet.deposit`
, or
`depositForAgent(eoa, lock)`
from a contract). The
contract's own
`depositFees`
only helps if the contract itself is the signer.
Pick an executor.
Query
`TEEServiceRegistry.getServicesByCapability(1, true)`
off-chain and pass a
valid
`teeAddress`
as
`executor`
.
Ask.
Call
`ask(executor, "your prompt")`
. Read the result from the
`InferenceCompleted`
event or
`inferences(id)`
.
Layout
```
contracts/HermesRitualLLM.sol    The precompile consumer + fee management
scripts/deploy.ts                Deployment
scripts/request-inference.ts     Discover executor, fund fees, run a prompt
test/HermesRitualLLM.test.ts     Escaping + response-decoder tests
```
Getting started
```
npm install
cp .env.example .env   # set RITUAL_RPC_URL and PRIVATE_KEY
npm run compile
npm test

# Deploy, then add the printed address as CONSUMER_ADDRESS in .env
npm run deploy -- --network ritual

# Fund fees + run an end-to-end inference (set PROMPT to override the default)
npm run request -- --network ritual
```
Notes & caveats
Reasoning model:
GLM-4.7-FP8 emits a hidden
`<think>`
chain-of-thought, so
`maxCompletionTokens`
is floored at 4096 (smaller caps risk empty replies) and
`ttl`
defaults to 300 blocks.
One short-running async call per transaction
— you cannot make two async
precompile calls in a single transaction (synchronous precompiles are fine).
Always check
`hasError`
before using
`completionData`
— the contract does;
on-chain decode failures fall back to empty
`content`
with raw bytes preserved.
Stateless by default
— conversation history uses an empty DA StorageRef
(
`('','','')`
). Wire up GCS/HF/Pinata (see
`ritual-dapp-da`
) for persistence.
Author
Erhan (
@erhnysr
)
License
MIT
About
On-chain LLM inference bridge for Hermes AI agents via Ritual Chain's native inference precompile (0x0802) — deployed & tested on testnet
Topics
hermes-agent
llm-inference
on-chain-ai
ritual-chain
solidity
web3-ai
Resources
Readme
MIT license
Activity
Stars
3
stars
Watchers
0
watching
Forks
1
fork
Report repository
Releases
Packages
Contributors
Languages
You can’t perform that action at this time.