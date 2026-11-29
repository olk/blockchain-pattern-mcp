---
title: Overview - Polygon Developer Docs
id: overview-polygon-developer-docs
tags:
- sidechain
created: '2026-10-24T11:18:13.978028Z'
source: https://docs.polygon.technology/pos/architecture/overview
source_domain: docs.polygon.technology
fetched_at: '2026-10-24T11:18:13.977063Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Overview - Polygon Developer Docs
Documentation Index
Fetch the complete documentation index at:
/llms.txt
Use this file to discover all available pages before exploring further.
Skip to main content
Polygon Chain is structured as a two-layer system: a consensus layer called Heimdall-v2 and an execution layer called Bor.
Nodes on Polygon are designed around this two-layer split. Bor handles block production; Heimdall-v2 handles validation, checkpoint submission, and coordination with Ethereum.
​
Three-layer view
The network can be described as three layers:
Ethereum layer
: a set of contracts on Ethereum mainnet. These include staking contracts, checkpoint storage, and the bridge.
Heimdall-v2 layer
: a set of proof-of-stake nodes running in parallel to Ethereum mainnet. Heimdall-v2 monitors staking contracts on Ethereum, validates Bor block data, and submits checkpoints to Ethereum. Built on Cosmos SDK and CometBFT.
Bor layer
: a set of block-producing nodes whose per-span producer is selected by Heimdall. Built on Go Ethereum.
​
Staking contracts on Ethereum
The PoS mechanism relies on staking management contracts deployed on Ethereum mainnet. These contracts:
Allow anyone to stake POL tokens and register as a validator.
Distribute staking rewards for validating state transitions on the network.
Record checkpoints submitted by Heimdall.
The PoS mechanism also provides a partial mitigation for the data unavailability problem on Polygon sidechains, since checkpoint data is anchored to Ethereum.
​
Heimdall-v2: validation layer
Heimdall-v2 aggregates blocks produced by Bor into Merkle trees and publishes the Merkle root periodically to Ethereum. These periodic snapshots are called checkpoints.
For every set of Bor blocks, a Heimdall-v2 validator:
Validates all blocks since the last checkpoint.
Creates a Merkle tree of the block hashes.
Publishes the Merkle root hash to Ethereum mainnet.
Checkpoints serve two purposes:
Providing finality on Ethereum for cross-chain withdrawals.
Providing proof of burn for asset withdrawal to Ethereum.
Block producer selection works as follows:
A single producer is selected from a small pool of eligible validators for each span. This producer creates and broadcasts blocks for that span.
A checkpoint includes the Merkle root hash of all blocks in a given interval. All nodes validate the hash and attach their signatures.
A proposer from the validator set collects all signatures and submits the checkpoint to Ethereum mainnet.
Producer pool eligibility is determined on-chain from validator producer votes, weighted by stake.
Heimdall-v2 is a complete rewrite of the original Heimdall. It is based on Cosmos SDK and CometBFT. The migration is specified in:
PIP-43: Replacing Tendermint with CometBFT
PIP-44: Upgrade Cosmos-SDK
PIP-62: Heimdall-v2 Migration
Throughout these docs, “Heimdall” refers to Heimdall-v2 unless otherwise specified.
​
Bor: block production layer
Bor is Polygon Chain’s block producer, responsible for aggregating transactions into blocks. Each span has a single block producer, selected by Heimdall from a small pool of eligible validators.
See
Bor architecture
for detailed mechanics.
Was this page helpful?
Yes
No