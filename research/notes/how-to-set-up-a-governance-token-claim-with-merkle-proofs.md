---
title: How to Set Up a Governance Token Claim with Merkle Proofs
id: how-to-set-up-a-governance-token-claim-with-merkle-proofs
tags:
- merkle
created: '2026-10-24T10:36:31.245927Z'
source: https://chainscorelabs.com/guides/governance-operations-architecture/governance-token-design/how-to-set-up-a-governance-token-claim-process-with-merkle-proofs
source_domain: chainscorelabs.com
fetched_at: '2026-10-24T10:36:31.243759Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

How to Set Up a Governance Token Claim with Merkle Proofs
How to Set Up a Governance Token Claim Process with Merkle Proofs
Implementation guide for gas-efficient airdrop claims using Merkle tree verification. Covers snapshot timing, claim window design, and unclaimed token reallocation strategies.
Get in touch
See our work
Trusted by
Polkadot
Web3 Foundation
Polygon
Mantle
Cronos
Telos
Reax
Synthex
+20 more
Polkadot
Web3 Foundation
Polygon
Mantle
Cronos
Telos
Reax
Synthex
+20 more
In This Guide
Why Merkle Proofs for Token Claims
On-chain storage of full allowlists costs millions in gas. Merkle trees compress eligibility data into a single 32-byte root, letting claimants submit compact proofs verified against it.
Storing a 137,000-address allowlist directly in a Solidity mapping would cost approximately 2.7 billion gas at 20,000 gas per SSTORE—roughly $400,000 at 30 gwei with ETH at $2,000. This makes naive on-chain allowlists economically infeasible for large-scale token distributions.
Merkle trees
solve this by hashing the entire dataset into a single 32-byte root stored once on-chain. Each claimant then submits a compact proof—typically 10 to 15 sibling hashes for 100,000+ leaves—that the contract verifies against the root in O(log n) time.
The ENS airdrop in November 2021 demonstrated this pattern at scale. The ENS Foundation distributed 25 million
`$ENS`
tokens to 137,000 eligible addresses using a Merkle root stored in the
`MerkleDistributor`
contract. Claimants called
`claim()`
with their index, amount, and proof bytes, spending roughly 90,000 gas per claim. Total distribution costs stayed under $500,000 in gas—a fraction of what full on-chain storage would require. The contract also enforced a claim deadline, after which unclaimed tokens could be swept to the DAO treasury.
1inch extended this architecture with a
364-day claim window
and explicit clawback mechanics. Their
`MerkleDistributorWithDeadline`
contract added a
`claimPeriodEnd`
timestamp and a
`sweep()`
function callable only after expiration. This pattern prevents tokens from being permanently locked in the distributor contract while giving users nearly a full year to claim. The tradeoff: claimants must trust that the clawback won't be triggered prematurely, which 1inch mitigated through timelock governance on the sweep function.
The core verification logic relies on
OpenZeppelin's
`MerkleProof`
library
, which implements the standard
`verify()`
function. For each claim, the contract reconstructs the Merkle root by hashing the claimant's leaf node with the provided proof path, then compares the result to the stored root. A leaf is typically
`keccak256(abi.encodePacked(index, account, amount))`
to prevent collision attacks where a malicious claimant could forge a proof by reordering parameters. The
`index`
field ensures each leaf is unique even if multiple addresses share the same claim amount.
This guide walks through the full implementation pipeline: generating a snapshot JSON from on-chain data, constructing a Merkle tree using
`merkletreejs`
or a Python equivalent, deploying a Solidity distributor contract with deadline and clawback logic, and testing the claim flow end-to-end. We'll also cover edge cases like handling duplicate addresses in snapshots, gas optimization through proof compression, and reallocation strategies for unclaimed tokens—whether returning them to the treasury, redistributing to active governance participants, or burning them to increase scarcity.
Core Components of a Merkle Claim System
A gas-efficient airdrop claim system relies on four distinct components. Each must be designed to prevent double-claims, front-running, and unnecessary gas expenditure.
The Merkle Tree Root
A single 32-byte hash stored immutably in the claim contract. This root cryptographically commits to the entire set of eligible claimants and their respective allocations.
Any change to a single address or amount produces a completely different root
, making the distribution tamper-evident.
Protocols like ENS stored the root as a constructor argument, making it permanent after deployment
1inch used a setter function guarded by a multisig to allow phased distributions
The root should be generated off-chain and independently verifiable using published scripts and snapshot data
Merkle Proof Generation
Each claimant receives a unique proof: an array of 32-byte sibling hashes that, when combined with the claimant's leaf node, reconstructs the stored root.
Proofs are generated off-chain and served via API or embedded in a claim UI.
A leaf is typically
`keccak256(abi.encodePacked(index, account, amount))`
Proof length scales logarithmically: a tree with 1 million leaves requires only ~20 hashes per proof
OpenZeppelin's
`MerkleProof`
library handles verification in a single
`verify`
call
Proofs reveal no information about other claimants unless the full tree is published
Claim Contract Logic
The on-chain contract that holds tokens and processes claims.
Core functions include proof verification, claim state tracking, and token distribution.
The contract must prevent the same leaf from being claimed twice.
A
`mapping(bytes32 => bool)`
tracks claimed leaves by their unique hash
The
`claim`
function accepts an index, account, amount, and proof array
Tokens can be transferred directly or minted on-demand if the contract has minter rights
ENS's contract emitted a
`Claimed`
event for off-chain indexing; 1inch added a deadline after which unclaimed tokens were sweepable by governance
Snapshot and Allocation Data
The off-chain dataset that defines who gets what.
Snapshot timing, eligibility criteria, and allocation formulas must be finalized before the Merkle tree is built.
This data is the single source of truth that the on-chain root commits to.
Snapshots are typically taken at a specific block number to freeze balances and activity
Allocation formulas range from flat distributions to complex weighted functions of multiple on-chain actions
Publishing the full dataset (addresses and amounts) allows anyone to regenerate the tree and verify the root
ENS published a CSV of 137,689 addresses with their claimable amounts; the community independently verified the Merkle root
Claim Contract Design Comparison: ENS vs 1inch vs Uniswap
Three major protocols implemented Merkle-based token claims with distinct tradeoffs in simplicity, clawback capability, and delegation patterns.
Feature
ENS
1inch
Uniswap
Claim verification
Merkle proof against stored root
Merkle proof against stored root
Merkle proof against stored root
Claim execution
Direct token transfer to claimant
Direct token transfer to claimant
Proxy contract claims on behalf of user
Clawback mechanism
Claim deadline
Fixed expiry timestamp
Fixed expiry timestamp with clawback window
No expiry (perpetual claim)
Gas cost per claim
Lowest (single transfer)
Low (single transfer)
Higher (proxy deployment + transfer)
Contract upgradeability
Immutable
Immutable
Immutable
Unclaimed token handling
Tokens remain locked permanently
Clawed back to treasury after expiry
Tokens remain claimable indefinitely
Step 1: Generating the Snapshot and Merkle Tree
The snapshot defines the exact state of token ownership at a specific block. Running it at a predetermined height prevents manipulation, while the Merkle tree enables gas-efficient on-chain verification without storing the full dataset.
The snapshot captures every eligible address and its corresponding claimable amount at a
predetermined block height
. This block number must be announced publicly before the snapshot occurs. If you announce it after the fact, you introduce trust assumptions. If you allow it to be dynamic, attackers can shuffle tokens between wallets to extract more than their fair share. The snapshot script queries an Ethereum archive node or a subgraph indexing service like
The Graph
to export a CSV of
`(address, amount)`
pairs. For an ERC-20 governance token, you would iterate over all
`Transfer`
events from the token contract up to the target block, building a balance map. For a more complex airdrop based on protocol usage, you might join data from multiple contracts—LP positions, staking deposits, and historical interaction counts—into a unified eligibility list.
Once you have the final list, you build a
Merkle tree
off-chain. Each leaf in the tree is the
`keccak256`
hash of the tightly packed encoding of an address and its claimable amount:
`keccak256(abi.encodePacked(address, amount))`
. You then pair these leaves and hash them together iteratively until you produce a single 32-byte
Merkle root
. This root is the only piece of data you store on-chain. The full tree—leaves, intermediate nodes, and proofs—remains off-chain, typically served to users via a static JSON file or a lightweight API. This architecture means the gas cost of deploying the claim contract is constant, regardless of whether you have 1,000 or 1,000,000 eligible claimants.
The choice of hashing function matters. Use
`keccak256`
(SHA-3) for native Ethereum compatibility. Avoid SHA-256 or other algorithms that require precompile calls, as they add unnecessary gas overhead during on-chain verification. The leaf encoding must be collision-resistant:
`abi.encodePacked`
is sufficient for fixed-size types like
`address`
and
`uint256`
, but if you include dynamic types like strings, switch to
`abi.encode`
to prevent hash collisions. The
OpenZeppelin MerkleProof library
expects this exact leaf construction pattern, so deviating from it will cause verification failures.
A common mistake is including claimants with a zero balance in the tree. Filter these out before generating the Merkle root. Zero-balance leaves bloat the tree, increase proof sizes, and serve no purpose since the claim contract should reject zero-amount claims anyway. Another edge case: duplicate addresses. If your snapshot logic accidentally produces two entries for the same address, you must deduplicate by summing their amounts. A Merkle tree with duplicate leaves for the same address creates ambiguity—a claimant could submit either proof, potentially claiming twice if the contract does not track claimed state properly.
After generating the tree, store the Merkle root in your claim contract via the constructor or a one-time
`setMerkleRoot`
function guarded by
`onlyOwner`
. The root should be immutable after the claim window opens. If you need to update the root—for example, to fix an error in the snapshot—you must deploy a new contract or implement a versioned root system with a migration period. Protocols like
ENS
deployed their airdrop with a single, audited Merkle root and a fixed 6-month claim window.
1inch
used a similar pattern but added a time-weighted decay on unclaimed tokens, redirecting them to a DAO treasury after the deadline. Both approaches rely on the snapshot being finalized and verifiable before any claims begin.
Finally, publish the full Merkle tree data and the snapshot CSV to a public repository or IPFS. Users need the tree to generate their own proofs client-side, and third-party auditors need the raw snapshot data to verify that the Merkle root commits to the correct distribution. Provide a reference implementation—a simple TypeScript or Python script—that demonstrates how to derive the Merkle root from the CSV. This transparency is not optional for a credible claim process. If users cannot independently verify that the root matches the published snapshot, the entire system collapses into a trusted database with extra cryptographic steps.
Security Risks and Attack Vectors
Merkle-based airdrop claims introduce specific attack surfaces that standard token distributions avoid. Address these vectors during contract design and audit preparation.
Merkle Tree Second-Preimage Attacks
The 64-byte leaf construction in OpenZeppelin's MerkleProof library prevents second-preimage attacks where an attacker crafts an intermediate node as a valid leaf. Without this protection, a user could submit a proof for an internal node and claim tokens assigned to an entirely different address.
Attack vector
: Attacker passes
`abi.encodePacked(account, amount)`
directly to
`verify()`
instead of using double-hash leaf construction
Fix
: Always hash leaves with
`keccak256(abi.encode(account, amount))`
before inserting into the tree
Real example
: Nomad bridge exploited for $190M in 2022 partly due to improper Merkle verification logic
Audit check
: Verify leaf construction uses
`keccak256(bytes.concat(keccak256(abi.encode(account, amount))))`
pattern
Signature Replay Across Claim Windows
When claim contracts support multiple phases or allow users to claim on behalf of others via signatures, replay attacks become critical. An EIP-712 signature valid for one claim window must not be reusable in another.
Attack vector
: Replaying a signed claim authorization from a deprecated claim period in a new contract deployment
Mitigation
: Include
`uint256 claimWindowId`
and
`address claimContract`
in the EIP-712 domain separator and typed data hash
ENS approach
: ENS token claim contract included a
`migrated`
flag per account and a deadline parameter in the signed message to prevent cross-contract replay
Best practice
: Use
`block.chainid`
in domain separator and invalidate signatures after claim execution via nonce or mapping
Front-Running Claim Transactions
Merkle claims are vulnerable to mempool observation. An attacker monitoring the mempool can extract a valid proof from a pending claim transaction and submit their own transaction with higher gas to claim tokens before the legitimate recipient.
Attack vector
: MEV searcher copies
`(account, amount, proof)`
from mempool and front-runs with same calldata but different
`msg.sender`
Fix
: Require
`msg.sender == account`
in the claim function, making front-run claims execute for the original recipient anyway
1inch implementation
: 1inch airdrop used
`msg.sender`
as the claimer and included it in the leaf hash, preventing third-party claim submission
Additional protection
: Use Flashbots Protect or private mempool submission for high-value claims
Unclaimed Token Drain via Governance
Tokens allocated to users who never claim create a governance attack surface. If unclaimed tokens revert to the treasury controlled by active token holders, a malicious majority could extend the claim window indefinitely or redirect unclaimed tokens to themselves.
Risk
: Governance proposal to modify
`claimDeadline`
or redirect unclaimed tokens to a controlled address
ENS design
: ENS set a fixed 6-month claim window with tokens returning to the DAO treasury, but required a separate governance vote to allocate returned tokens
Protection pattern
: Burn unclaimed tokens after deadline or lock them in a timelock-controlled contract requiring multi-week delay for any reallocation
Parameter selection
: Set claim windows long enough for genuine users (3-6 months) but short enough to avoid perpetual governance uncertainty
Merkle Root Manipulation via Upgradeable Contracts
If the Merkle root is stored in an upgradeable proxy contract, the contract owner can change the root after deployment to include additional addresses or modify claim amounts. This undermines the immutability guarantee that Merkle proofs provide.
Attack vector
: Admin upgrades implementation to a contract that reads a different storage slot or calls an external setter for the Merkle root
Mitigation
: Deploy claim contract as immutable (non-upgradeable) or use OpenZeppelin UUPS with a timelock on the upgrade function
Verification requirement
: Users must verify the deployed Merkle root matches the published snapshot before claiming
Transparency pattern
: Publish the full Merkle tree JSON on IPFS with a pinned CID so users can independently verify their inclusion against the on-chain root
Insufficient Proof Validation Edge Cases
Improperly implemented proof verification can accept truncated proofs or proofs with incorrect ordering. The OpenZeppelin
`processProof`
function requires exact proof length matching the tree depth, but custom implementations often skip this check.
Common bug
: Accepting proofs where
`proof.length < treeDepth`
allows attackers to submit partial proofs that hash to valid roots
Validation checklist
: Verify
`proof.length`
matches expected depth, check that
`leaf != root`
(prevents empty proof bypass), and validate that
`account != address(0)`
Testing approach
: Use foundry fuzz tests with malformed proofs, empty proofs, and proofs for non-existent leaves
Gas optimization tradeoff
: Storing claimed status in a
`mapping(address => bool)`
costs 20k gas on first write but prevents double-claim attacks; cheaper alternatives like bitmaps require careful bit-shift validation
Step 4: Unclaimed Token Reallocation Strategies
After the claim window closes, unclaimed tokens represent a governance liability. The contract must programmatically determine their fate. This section covers the four primary reallocation strategies, their implementation in Solidity, and the security constraints required to prevent premature execution.
The
`sweep`
function is the final state transition in a Merkle claim contract. It must be callable
only after
the
`claimDeadline`
has passed and typically restricted to the contract
`owner`
or DAO governance. A naive implementation that allows sweeping before the deadline would let an admin rug unclaimed user allocations. The function should also be
idempotent
or protected by a boolean flag like
`swept`
to prevent double-spending the unclaimed balance.
The most conservative strategy is
returning tokens to the DAO treasury
. This is the approach 1inch took in 2021, clawing back 22 million unclaimed 1INCH tokens to their DAO. The implementation is straightforward:
`token.safeTransfer(treasury, unclaimedBalance)`
. However, this increases the treasury's voting power, which may raise centralization concerns. An alternative is
pro-rata redistribution
to existing claimers, effectively rewarding active participants. This requires a second Merkle root or a storage-heavy mapping of claim amounts to calculate each claimer's share of the leftover pool.
Burning unclaimed tokens
permanently removes them from supply, creating deflationary pressure. This is implemented by sending tokens to the zero address:
`token.safeTransfer(address(0), amount)`
. While simple, burning reduces the protocol's future resource pool. The final option is
extending the claim window
, which ENS effectively chose by leaving their claim contract open indefinitely. This requires no sweep function at all but leaves tokens in limbo and complicates governance accounting. A hybrid approach can combine strategies: sweep 50% to the treasury and burn 50%.
The sweep function must handle the edge case where the contract holds
exactly zero
unclaimed tokens. A
`require(unclaimed > 0, "No tokens to sweep")`
check prevents wasting gas. For pro-rata redistribution, the contract must track
`totalClaimed`
during the active claim phase. The redistribution formula for a user who claimed
`userAmount`
is:
`userAmount * unclaimedBalance / totalClaimed`
. This requires careful fixed-point arithmetic to avoid precision loss. Use OpenZeppelin's
`SafeCast`
or Solidity 0.8.x built-in overflow checks.
Security considerations extend beyond the deadline check. If the sweep function relies on
`address(this).balance`
of the token, a malicious actor could
donate tokens
to the contract to manipulate the unclaimed amount. Mitigate this by tracking the initial deposit with an
`immutable`
variable
`totalAllocated`
and calculating
`unclaimed = totalAllocated - totalClaimed`
. The function should emit a
`TokensSwept(address destination, uint256 amount)`
event for off-chain transparency. For DAO-controlled sweeps, integrate with a
`TimelockController`
to give the community time to react before tokens move.
Testing the sweep function requires simulating time travel. Use Foundry's
`vm.warp(deadline + 1)`
or Hardhat's
`evm_increaseTime`
to advance past the deadline. Test that calling
`sweep`
before the deadline reverts with
`ClaimWindowStillActive`
. Test that a non-owner cannot call it. Test the edge case where all tokens were claimed: the sweep should revert or transfer zero. For pro-rata redistribution, verify that the sum of all secondary claims equals the unclaimed balance within 1 wei of precision. These tests prevent the governance catastrophe of locked tokens or unauthorized sweeps.
Gas Cost Analysis: Merkle Claim vs On-Chain Allowlist
Deployment and per-claim gas costs for distributing governance tokens to 100,000 addresses using Merkle proofs versus storing the full allowlist in contract storage.
Metric
Merkle Proof Claim
On-Chain Allowlist
Savings
Deployment gas cost
~200,000
~2,100,000,000
99.99%
Gas per claim (single recipient)
~85,000
~50,000
-70%
Storage slots used
1 (Merkle root)
100,000 (mapping entries)
99.999%
Recipient data on L1
32 bytes
~2,000,000 bytes
99.998%
Batch claim support
Front-running resistance
Update allowlist post-deployment
Frequently Asked Questions
Common developer questions about Merkle claim implementation, snapshot timing, and edge cases that arise during governance token distribution.
Why does my Merkle proof verification fail even though the address is in the snapshot?
This typically happens due to
leaf encoding mismatches
. The Merkle tree was constructed with leaves hashed as
`keccak256(abi.encodePacked(address, amount))`
, but your contract verifier uses
`keccak256(abi.encode(address, amount))`
. These produce different hashes.
Common causes:
`abi.encodePacked`
vs
`abi.encode`
- packed encoding concatenates without padding, standard encoding pads to 32 bytes
Address format: checksummed vs lowercase addresses produce different packed bytes
Amount type:
`uint256`
vs
`uint128`
changes the packed representation
Double hashing: some libraries hash leaves twice (
`keccak256(keccak256(...))`
) to prevent second preimage attacks
Always verify your off-chain tree generation script uses the exact same encoding as your on-chain verifier. OpenZeppelin's
`MerkleProof`
library expects leaves to be pre-hashed once.
How do I prevent front-running of Merkle claims?
Front-running occurs when an attacker observes a pending claim transaction and submits the same claim with higher gas to claim tokens meant for the legitimate recipient.
Mitigation strategies:
`msg.sender`
binding
: Include the claimer's address in the leaf hash:
`keccak256(abi.encodePacked(recipient, amount))`
. The contract verifies
`msg.sender == recipient`
. This prevents anyone but the intended recipient from claiming.
Signature-based claims
: Instead of requiring the recipient to submit the proof directly, have a trusted distributor sign
`(recipient, amount, nonce)`
off-chain. The recipient submits the signature on-chain. This decouples proof submission from gas payment.
Claim deadlines with clawback
: Set a claim window (e.g., 90 days). After expiry, unclaimed tokens revert to the treasury. This reduces MEV incentive since attackers cannot claim indefinitely.
ENS used method 1 in their $ENS airdrop. 1inch used a hybrid approach with signatures for gasless claiming.
What snapshot timing should I use to minimize manipulation?
Snapshot timing directly impacts
sybil resistance
and
fairness
. The goal is capturing genuine users while preventing last-minute gaming.
Best practices:
Past block, not future
: Announce the snapshot block
after
it has already occurred. This prevents users from manipulating eligibility. ENS used block 13500000, announced retroactively.
Sufficient lookback
: Use activity over 6-12 months, not a single point-in-time snapshot. This rewards sustained participation over one-time interactions.
Multiple criteria snapshots
: Combine snapshots at different blocks (e.g., governance participation at block A, LP provision at block B). This makes manipulation exponentially harder.
Minimum activity thresholds
: Require minimum transaction counts or volume over the lookback period. This filters out dust accounts created for farming.
Avoid announcing snapshot criteria before the snapshot block. Optimism's first airdrop suffered from this - users bridged funds after criteria leaked, diluting genuine early adopters.
How do I handle unclaimed tokens after the claim window expires?
Unclaimed tokens represent a governance risk - they could be claimed later by forgotten wallets, creating unpredictable voting power shifts.
Reallocation patterns:
Treasury return
: Tokens revert to the DAO treasury. Simple but concentrates voting power in the treasury multisig. Used by Uniswap after their initial airdrop.
Pro-rata redistribution
: Unclaimed tokens are distributed to existing claimants proportionally. Rewards active participants but may face regulatory scrutiny as an ongoing reward.
Community fund
: Tokens move to a separate governor-controlled fund for grants and ecosystem incentives. Balances decentralization with utility.
Extended claim with penalty
: Allow late claims but with a decaying amount (e.g., 1% reduction per week). Disincentivizes delay while preserving access.
Implementation
: Store
`claimDeadline`
in the contract. After expiry, a permissioned
`sweepUnclaimed()`
function transfers remaining tokens. Ensure this function cannot be called before the deadline and emits an event for transparency.
Why does my Merkle tree generation produce different roots on different machines?
Non-deterministic Merkle tree generation usually stems from
sorting inconsistencies
or
floating-point arithmetic
in off-chain scripts.
Root causes:
Unsorted leaves
: If leaves are not sorted before tree construction, different insertion orders produce different roots. Always sort leaves by address or hash before building.
Non-deterministic hashing
: Some language runtimes (Python's
`hash()`
, JavaScript object iteration order) are non-deterministic across sessions. Use deterministic cryptographic hashes only.
Amount precision
: Using JavaScript numbers (IEEE 754 floats) for token amounts causes rounding errors. Always use
`BigInt`
or string-based big number libraries.
Library differences
:
`merkletreejs`
vs
`OpenZeppelin/merkle-tree`
use different leaf hashing defaults. Pin your library version and verify the root against a reference implementation.
Fix
: Generate the tree in a reproducible environment (Docker container with pinned dependencies). Export the full tree as JSON and verify the root hash against your contract's stored root before deployment.
How do I optimize gas costs for multi-token or multi-chain Merkle claims?
Standard Merkle proofs cost ~30k-50k gas per claim. For large airdrops with millions of recipients, this becomes expensive.
Optimization techniques:
Batch claiming
: Allow users to claim multiple token types in a single transaction. Store a single Merkle root for all tokens and include
`tokenId`
in the leaf:
`keccak256(abi.encodePacked(recipient, tokenId, amount))`
. One proof verifies all claims.
Bitmap claims
: Use a bitmap to track claimed status instead of a mapping. Each bit represents one recipient index. Reduces storage costs from 20k gas (SSTORE) to 5k gas (SSTORE on warm slot).
Cross-chain root propagation
: Deploy the same Merkle root on multiple chains. Users claim on their preferred chain. Use a canonical bridge or oracle to sync the root once, not per-claim.
Compressed proofs
: Use 17-byte proofs instead of 32-byte proofs by truncating hash values. Accepts 2^120 collision resistance instead of 2^256 - sufficient for airdrop claims where economic security is lower.
Uniswap's UNI airdrop used bitmap claims. 1inch deployed the same root across Ethereum and BSC.
What happens if I need to update the Merkle root after deployment?
Immutable Merkle roots are secure but inflexible. If you discover errors in the snapshot or need to add recipients, you need an upgrade path.
Upgrade patterns:
Root rotation with timelock
: Store an array of
`(root, effectiveTimestamp)`
pairs. The contract uses the latest root where
`block.timestamp >= effectiveTimestamp`
. New roots can be added but have a mandatory delay (e.g., 48 hours) before activation. Users can claim during the delay using the old root.
Owner-updatable root with events
: Allow a trusted owner to call
`updateMerkleRoot(bytes32 newRoot)`
. Emit an event with the old and new root. Users and analytics platforms can monitor for unexpected changes. Simple but centralized.
Incremental claims
: Instead of replacing the root, deploy a second claim contract for additional recipients. The original contract remains immutable. Users check both contracts for eligibility.
Security consideration
: If the owner can change the root, they can insert arbitrary claims. Use a multisig or governance vote for root updates. Never allow root updates without a timelock - this enables instant theft of all unclaimed tokens.
Reference Implementations and Tools
Use these audited libraries, production claim contracts, tree generators, and security tools to build and validate a Merkle-based governance token claim process.
Uniswap MerkleDistributor
Uniswap's
MerkleDistributor
is a compact reference implementation for indexed token claims. Each leaf commits to an
`index`
, recipient address, and token amount, while a bitmap records claimed indexes using one bit per allocation.
Review
`isClaimed()`
and
`_setClaimed()`
for gas-efficient replay protection.
Reproduce the exact leaf encoding:
`keccak256(abi.encodePacked(index, account, amount))`
.
Keep the index assignment and JSON proof output deterministic.
Add project-specific controls for claim deadlines, unclaimed-token recovery, pausing, or delegated claiming.
The repository is intentionally minimal. Treat it as an architecture reference rather than a complete governance distribution system, particularly when administrative recovery or upgradeability is required.
Learn more
OpenZeppelin MerkleProof
OpenZeppelin Contracts provides the maintained
MerkleProof
Solidity library for verifying single proofs and multiproofs. Use the version matching your installed OpenZeppelin Contracts release rather than copying library code into the distributor.
Call
`MerkleProof.verify(proof, root, leaf)`
for calldata already copied into memory.
Use
`verifyCalldata`
where the proof originates in transaction calldata.
Confirm whether the tree uses sorted pairs before generating proofs.
Avoid raw 64-byte leaf preimages because they can become ambiguous with concatenated internal nodes.
Pin the package version in the lockfile and compiler configuration.
Multiproofs can reduce verification work for batch claims, but only when the selected leaves and proof flags satisfy the library's ordering requirements.
Learn more
OpenZeppelin StandardMerkleTree
The
@openzeppelin/merkle-tree
JavaScript library generates trees compatible with OpenZeppelin's Solidity verifier.
`StandardMerkleTree`
ABI-encodes typed values, hashes leaves twice, and sorts leaves by default, reducing encoding mismatches between the snapshot pipeline and claim contract.
Define an explicit schema such as
`["address", "uint256"]`
.
Normalize addresses and token amounts before constructing the tree.
Export the complete tree with
`tree.dump()`
so independent reviewers can reproduce proofs.
Persist the Merkle root, chain ID, token address, block number, schema, and package version together.
Verify a sample of generated proofs locally before publishing the root on-chain.
Use
`SimpleMerkleTree`
only when interoperating with a protocol that already defines custom hashed leaves.
Learn more
Foundry Testing and Invariant Checks
Foundry provides unit tests, fuzzing, invariant testing, fork tests, and gas reports for Solidity claim contracts. Build the test suite around distribution invariants rather than checking only successful claims.
Reject an altered recipient, amount, index, or proof element.
Prove that each allocation can be claimed no more than once.
Assert that successful claims transfer exactly the committed amount.
Test indexes around bitmap boundaries such as
`255`
,
`256`
, and
`257`
.
Exercise the first and last timestamps of the claim window.
Confirm that recovery cannot withdraw tokens before expiry.
Fuzz malformed proofs and test fee-on-transfer or callback-capable tokens if supported.
Run
`forge snapshot`
before deployment to compare claim gas after contract or compiler changes.
Learn more
Slither Static Analysis
Slither detects common Solidity vulnerabilities and produces call graphs, inheritance reports, and authorization summaries. Run it against the final compiler settings and dependency versions used for deployment.
Review reentrancy warnings around token transfers and recovery functions.
Inspect access control for root updates, pauses, withdrawals, and claim-window changes.
Check timestamp comparisons and state changes that occur after external calls.
Examine ignored return values when interacting with non-standard ERC-20 contracts.
Add justified suppressions to source control rather than ignoring the full report.
Static analysis does not validate the off-chain snapshot or prove leaf compatibility. Pair Slither with proof fixtures, fuzz tests, manual review, and an independent reproduction of the published Merkle root.
Learn more
SafeERC20 for Token Transfers
OpenZeppelin's
SafeERC20
wrappers handle ERC-20 tokens that return
`false`
or omit a return value. Using
`safeTransfer`
makes the distributor more robust than calling
`IERC20.transfer`
and assuming conventional behavior.
Bind the distributor to an immutable token address where possible.
Update claimed state before transferring tokens to follow checks-effects-interactions.
Confirm the contract balance covers the full Merkle allocation before opening claims.
Decide whether fee-on-transfer and rebasing tokens are explicitly unsupported.
Apply the same wrapper to post-deadline recovery transfers.
SafeERC20 improves call compatibility, but it cannot guarantee that a recipient's balance increases by the committed amount when the token applies transfer fees or rebases.
Learn more
Where we can help
Production systems our engineers design, build and run, scoped to what you are working on.
All services
Token Launch and Tokenomics Design
Design sustainable token economies with carefully modeled supply mechanics, vesting, and emissions.
ZK Voting & Governance
Implementing private voting mechanisms for DAOs and governance systems where vote choices are concealed but eligibility and tally are verifiable.
Proof-of-Reserve Oracles
Prove solvency on-chain with verifiable oracles that audit reserves in real-time.
What clients say
I've been working with Chainscore Labs for last 3+ years, they've consistently delivered with strong ownership across multiple projects. The team is reliable and detail-oriented.
Lee Erswell
CEO, Telos Foundation
“
As a team they have very strong knowledge & experience of crypto, exchanges, web3 infrastructure, performance, and the operational details needed to run a production-grade product.
”
Rorrie Crocker
CTO, TelosX
“
ChainScore has been a dependable engineering partner across protocol, product, and delivery work. Communication is clear and ownership is consistent.
”
Chris
Founder, Tekika
Start with a 30-minute call
Tell us what you are building. An engineer replies within 24 hours.
Start a project
Book a call
01
Send a brief
A few lines on what you are building and where you need help.
02
Schedule a call
We map your system, constraints and risks on a 30-minute call.
03
Get an honest plan
A clear recommendation on architecture, scope and timeline, even if it means not working together.
Chains and stacks we build on
Smart contracts, DeFi, wallets, tokenization and infrastructure across the ecosystems teams choose today, plus other networks on request.
Discuss your chain
EVM ecosystems
Ethereum
Arbitrum
Optimism
Polygon
Avalanche
BNB Chain
Mantle
Cronos
Telos
Fantom
Ethereum
Arbitrum
Optimism
Polygon
Avalanche
BNB Chain
Mantle
Cronos
Telos
Fantom
Non-EVM ecosystems
Solana
Sui
Aptos
NEAR
TON
Hedera
Stellar
Bitcoin
XRP Ledger
Internet Computer
Solana
Sui
Aptos
NEAR
TON
Hedera
Stellar
Bitcoin
XRP Ledger
Internet Computer
App & enterprise chains
Hyperledger Fabric
Hyperledger Besu
R3 Corda
Polkadot
Cosmos
Cardano
Algorand
Tempo
Hyperledger Fabric
Hyperledger Besu
R3 Corda
Polkadot
Cosmos
Cardano
Algorand
Tempo
Languages
Solidity
Rust
Go
TypeScript
Python
C++
WebAssembly
Solidity
Rust
Go
TypeScript
Python
C++
WebAssembly
Tooling & infrastructure
OpenZeppelin
Chainlink
Ethers
WalletConnect
Alchemy
IPFS
Docker
Kubernetes
Grafana
OpenZeppelin
Chainlink
Ethers
WalletConnect
Alchemy
IPFS
Docker
Kubernetes
Grafana
Have a blockchain project in mind?
Send a short brief, then pick a time for a 30-minute call.
Start a project