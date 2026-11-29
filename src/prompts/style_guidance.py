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

"""Canonical-shape guidance for each BlockchainStyle, injected into the
GENERATE-phase system prompt.

The GENERATE system prompt is cached per style, so a dict lookup here costs
nothing at steady state. Every BlockchainStyle enum value MUST have an
explicit entry (enforced by tests/unit/test_style_guidance.py); the default
is reserved for styles added to the enum without corresponding guidance.

Entries are rendered deterministically from the frozen pattern records
(pattern/*.json): context excerpt, participant roles, first invariant,
ecosystem, first known attack. Committed as a static dict.

Entry constraints (also test-enforced):
- non-empty and at least 50 characters (meaningful guidance)
- at most 800 characters (bounds the per-style prompt size)
"""

DEFAULT_STYLE_GUIDANCE = (
    "Design a minimal, secure system of 3-10 on-chain and off-chain components, "
    "each owning a single clear responsibility, interacting via explicit on-chain "
    "interfaces and events. Prefer audited, battle-tested contracts and keep every "
    "trust assumption explicit."
)

STYLE_GUIDANCE: dict[str, str] = {
    "algorithmic-stablecoin": (
        "A pure algorithmic stablecoin (UST, IRON, Basis Cash, and their descendants) holds no exogenous reserve. It is backed so Components: Holder; Share-token holder / validator; Arbitrageur. Invariants: The share token's market capitalisation must stay at or above the stablecoin's o Ecosystem: Terra UST/LUNA with the Luna Foundation Guard bitcoin reserve (May 2022 collapse)."
    ),
    "arweave-permanent": (
        "Arweave solves a problem Ethereum-style chains do not: data written today must still be retrievable in a hundred years, Components: Uploader; Miner / node; Gateway. Invariants: A transaction's data must verify against its `data_root` before being served — i Ecosystem: Arweave core (blockweave, Proof of Access/SPoRA, VDF, per-address partitions, storage endowment, Kryder+ pricing) as the reference protocol."
    ),
    "auto-compounding": (
        "A depositor who must call `claim()` before earning is a depositor who will not leave the money parked. Yield farming des Components: Depositor; Receipt token contract; Borrowers (rate-based form). Invariants: The exchange rate must be monotonically non-decreasing unless a reserve withdraw Ecosystem: Compound v2 — cToken exchange rate and lazy accrual semantics."
    ),
    "bonding-curve-pattern": (
        "A bonding curve replaces the LP-and-pool launch with a deterministic pricing function p(s) that maps the amount of token Components: Buyer; Seller; Curve contract. Invariants: The reserve backing outstanding tokens equals the integral of the price curve fr Ecosystem: Raydium LaunchLab (curve_type 0 ConstantProduct, 1 FixedPrice, 2 LinearPrice) as the reference production implementation."
    ),
    "burn-mint-bridge": (
        "A bridge has to move value between two chains that do not share a ledger, and there are exactly two things it can do wit Components: User; Bridge contract (source); Token contract. Invariants: Aggregate supply across every chain in the bridge's asset set must be conserved: Ecosystem: Polygon Unified Bridge / AggLayer (burn-and-mint for foreign ERC-20s and WETH)."
    ),
    "calldata-over-memory": (
        "An `external` Solidity function whose parameter is declared `memory` forces the ABI decoder to copy the entire argument Components: External caller; ABI decoder; Function body. Invariants: The parameter must never be mutated; `calldata` locations are read-only, so any Ecosystem: Solidity data location semantics — `calldata`, `memory`, `storage`, and the ABI decoding rules."
    ),
    "calldata-storage": (
        "Persistent contract storage is the most expensive thing an EVM contract does: a zero-to-nonzero SSTORE on a cold slot is Components: Writing contract; Reading contract; Storage-contract (SSTORE2). Invariants: Transient storage is cleared at the end of every transaction — anything that mus Ecosystem: EIP-1153: Transient storage opcodes (TSTORE/TLOAD, Cancun) — https://eips.ethereum.org/EIPS/eip-1153."
    ),
    "carbon-credit-tokenization": (
        "Carbon credits live in off-chain registries (Verra, Gold Standard, ACR, Puro) and are unusable by DeFi until they are re Components: Credit holder / project; Verifier; Bridge contract (BatchNFT / escrow). Invariants: A credit must be in a 'locked/tokenized' state in the source registry for as lon Ecosystem: Toucan Protocol (BatchNFT → TCO2 fungible tokens, escrow-based two-way Puro bridge, direct on-chain Verra retirements, verifier approval, RetirementCertificate NFT, BCT/NCT/CHAR pool tokens) as the canonical"
    ),
    "ccip-messaging": (
        "Chainlink CCIP is a message-passing layer built for sending data and tokens between chains without building bespoke infr Components: Application / sender; Router; OnRamp. Invariants: A send to a cursed source or destination must revert — curse status is checked a Ecosystem: Chainlink CCIP 2.0 (Router, OnRamp, OffRamp, Committee Verifier with 16 operators / 9-of quorum, CCVs, Aggregator, Indexer, Executor, RMN curse, token pools, Fee Quoter) as the reference implementation."
    ),
    "cdp-maker": (
        "A CDP is a per-borrower, independently-addressable debt position: a user locks collateral into a vault and draws a stabl Components: Vault owner; Keeper; Spotter / oracle. Invariants: For every vault, ink x spot >= art x rate (collateral value covers debt times th Ecosystem: MakerDAO SCD (Single-Collateral Dai, ETH only) and MCD (Multi-Collateral Dai, per-ilk vaults) as the canonical implementations."
    ),
    "checks-effects-interactions": (
        "The Checks-Effects-Interactions pattern organises every statement in a state-changing function into one of three categor Components: Caller / user; Contract A (the function being reordered); Contract B (the external callee). Invariants: Every external call and every token transfer must occur after all state changes Ecosystem: Solidity documentation (Security Considerations: Reentrancy; 'Use the Checks-Effects-Interactions Pattern') as the canonical reference."
    ),
    "clone-factory-eip1167": (
        "A protocol needs thousands of independent, separately-owned instances of the same logic — per-user vaults, per-pool posi Components: Implementation contract; Clone factory; Instance owner. Invariants: The implementation address is immutable for the life of the clone; the EIP expli Ecosystem: ERC-1167 (Ethereum Improvement Proposals no. 1167, Final)."
    ),
    "concentrated-liquidity": (
        "Uniswap v2 spreads each LP's capital uniformly across the entire price range (0, ∞), which means most of the deposited a Components: Liquidity provider; Swapper; Pool contract. Invariants: The swap must consume exactly the input or exhaust exactly the output — never bo Ecosystem: Uniswap v3 core (UniswapV3Pool, TickMath, Tick, SqrtPriceMath, LiquidityMath) as the reference implementation."
    ),
    "constant-product-amm": (
        "The constant-product market maker replaces the order book with a pool that quotes unconditionally. Two reserves x and y Components: Liquidity provider; Swapper; Pool contract. Invariants: k = x·y must never decrease; with fees it must strictly increase (or hold exactl Ecosystem: Uniswap v1 (ETH-paired x*y=k) and Uniswap v2 (ERC-20<->ERC-20, cumulative-price oracle, flash swaps) as the canonical implementations."
    ),
    "conviction-voting": (
        "A DAO must decide which of dozens of standing spending requests deserve treasury funds, and gathering a fresh quorum per Components: Supporter; Proposal submitter; Pool / treasury custodian. Invariants: A vote's weight is a function of how long tokens have been staked, so borrowed c Ecosystem: 1Hive Gardens (Aragon app on Gnosis Chain / xDai) — the first production deployment, allocating the HNY pool."
    ),
    "cow-protocol-pattern": (
        "CoW Protocol (formerly Gnosis Protocol, contract GPv2) replaces the AMM's 'first come, first served' curve with a period Components: User (order signer); Solver; Settlement contract (GPv2Settlement). Invariants: Every order in a settlement must satisfy its own limit price; the settlement con Ecosystem: CoW Protocol (Gnosis Protocol, GPv2 settlement + vault relayer) as the canonical implementation."
    ),
    "create2-deterministic": (
        "Many protocols need an address they can reference before any contract exists there: a state channel's counterfactual par Components: Deployer / factory contract; Caller; Off-chain compute provider. Invariants: For a given (deployer, salt, init code) triple the address is fixed and independ Ecosystem: EIP-1014 CREATE2 (Ethereum Improvement Proposals no. 1014, Final)."
    ),
    "data-timestamping": (
        "A legal, journalistic or compliance workflow needs to prove that a specific document, database row, git commit or media Components: Data producer; Timestamping authority / calendar server; Blockchain (Bitcoin / Ethereum). Invariants: The stamp commits to a digest, never to the data — the service must not be able Ecosystem: RFC 3161 Internet X.509 Public Key Infrastructure Time-Stamp Protocol (IETF, 2001)."
    ),
    "dynamic-nft": (
        "ERC-721 and ERC-1155 assume a token's metadata is essentially fixed: `tokenURI(id)` returns a URI whose JSON should be s Components: Token contract; Metadata host / renderer; Marketplace. Invariants: Every attribute change is the result of an explicit on-chain transaction that em Ecosystem: ERC-4906 EIP-721 Metadata Update Extension (Final, 2022; requires ERC-165 + ERC-721)."
    ),
    "eip2981-royalties": (
        "Before ERC-2981 every NFT collection and every marketplace invented its own royalty mechanism, so royalties could not tr Components: Collection contract; Marketplace; Rights holder / receiver. Invariants: `royaltyInfo` is a view: it must never transfer value or mutate state, so a mark Ecosystem: ERC-2981 NFT Royalty Standard (Ethereum Improvement Proposals no. 2981, Final, 2020)."
    ),
    "eip4844-blob": (
        "Rollups work by posting their transaction data to Ethereum so that anyone can re-execute the batch and, in an optimistic Components: Rollup sequencer; Blob submitter (transaction sender); Consensus nodes (beacon chain). Invariants: Blob data is not readable from the execution layer at all — only the versioned h Ecosystem: EIP-4844: Shard Blob Transactions (Ethereum Improvement Proposals no. 4844, Final; live in the Cancun-Deneb 'Dencun' upgrade, March 2024)."
    ),
    "eip712-typed-data": (
        "Signing an opaque 32-byte hash is unforgeable but useless: a wallet cannot show the user what they are authorising, so a Components: Signer / wallet; Protocol contract; Relayer / submitter. Invariants: The signed digest is `0x1901 || domainSeparator || hashStruct(message)` — byte 0 Ecosystem: EIP-712: Typed structured data hashing and signing (Ethereum Improvement Proposals no. 712, Final, 2017)."
    ),
    "erc1155": (
        "ERC-20 and ERC-721 both force one contract per token type, so a game with thousands of item types pays thousands of depl Components: Holder; Operator; Receiver contract. Invariants: For any (id, holder) pair, the ledger decrements by exactly the value it increme Ecosystem: OpenZeppelin Contracts ERC1155 / ERC1155Supply / ERC1155Pausable / ERC1155Burnable / ERC1155URIStorage."
    ),
    "erc20-votes": (
        "On-chain governance needs a way to ask 'how much voting power did this account have at time T?', not 'how many tokens do Components: Holder; Delegate / representative; Governor. Invariants: Voting power is read from the delegate's checkpoint trace, never from a live bal Ecosystem: OpenZeppelin Contracts Votes / ERC20Votes / ERC721Votes and the GovernorVotes module."
    ),
    "erc3643-compliance": (
        "A utility token can be permissionless; a security token cannot. Securities law requires knowing who is allowed to hold a Components: Owner / issuer (ERC-173); Agent; Investor. Invariants: A transfer may only proceed if the sender holds enough free (unfrozen) balance, Ecosystem: T-REX as the reference implementation and the origin of the standard."
    ),
    "erc4337": (
        "Externally owned accounts sign with one key, pay gas in ETH, and cannot batch, sponsor, or limit what they delegate. Eve Components: Smart Contract Account (sender); Bundler; EntryPoint. Invariants: An account's `validateUserOp` MUST NOT modify state or call untrusted code durin Ecosystem: EntryPoint v0.7/v0.8 singleton contract as the execution hub."
    ),
    "erc4626-vault": (
        "Yield-bearing wrappers proliferated faster than any interface could standardise: lending markets, aggregators, and inter Components: Depositor; Vault contract; Strategy / underlying protocol. Invariants: For every deposit of a non-zero amount, `sharesReceived > 0` — a deposit that mi Ecosystem: OpenZeppelin Contracts ERC4626 base with virtual shares and offset."
    ),
    "erc6551-tba": (
        "An NFT is a passive deed: it can be held and transferred, but it cannot hold assets, sign anything, or interact with a p Components: NFT holder; Token Bound Account; Registry. Invariants: The registry is permissionless, immutable and has no owner — anyone may create a Ecosystem: Canonical registry at 0x000000006551c19487814612e58FE06813775758."
    ),
    "erc721": (
        "You need an asset where every unit is individually distinguishable and individually transferable — a deed to a specific Components: Holder (EOA); Operator / approved spender; Receiver contract. Invariants: Every live tokenId has exactly one owner; `ownerOf` reverts for a nonexistent or Ecosystem: OpenZeppelin Contracts ERC721 / ERC721Enumerable / ERC721Burnable / ERC721Consecutive / ERC721Votes."
    ),
    "erc721-burnable": (
        "Many NFT designs need the holder — not the contract owner — to be able to destroy their own token: consumable items, red Components: Token holder; Approved spender; Collection contract. Invariants: Only the token owner, a per-token approved spender, or an approved operator may Ecosystem: OpenZeppelin Contracts ERC721Burnable."
    ),
    "erc721-enumerable": (
        "ERC-721 can tell you who owns a token, but it cannot tell you which tokens exist or which ones an address holds — there Components: Holder; Indexing consumer; Collection contract. Invariants: `_allTokens` contains each live tokenId exactly once — appended on mint, swap-an Ecosystem: OpenZeppelin Contracts ERC721Enumerable, plus ERC721Consecutive (ERC-2309 batch mint) as the either/or alternative for large constructor mints."
    ),
    "erc721a": (
        "The OpenZeppelin reference ERC-721 writes one ownership slot per minted token, so a 10,000-token mint costs roughly 10,0 Components: Collection contract; Minter; First transferee. Invariants: Token IDs are minted sequentially from `_startTokenId()`; only IDs greater than Ecosystem: chiru-labs/ERC721A — the reference implementation."
    ),
    "erc998-composable": (
        "ERC-721 gave every unit an owner address, and that single fact is what blocks the composable asset model: a character we Components: Root owner (EOA); Top-down composable token; Bottom-up composable token. Invariants: The ownership tree has exactly one root owner address; every authenticating call Ecosystem: ERC-998: Composable Non-Fungible Token (Ethereum Improvement Proposals no. 998, Draft, 2018)."
    ),
    "eternal-storage-pattern": (
        "Off-chain content storage — including the metadata behind essentially every NFT — has no guarantee at all: objects are g Components: Uploader / data owner; Miner (storage provider); Storage endowment. Invariants: A miner can only be rewarded for recall chunks from partitions packed with its o Ecosystem: Arweave protocol (blockweave, SPoRA, endowment, ANS-104 bundling) — the reference implementation."
    ),
    "fhe-pattern": (
        "A contract that computes on secret inputs has no good options on a transparent EVM: store the value encrypted and you ca Components: User / client (SDK); Smart contract; FHE coprocessor. Invariants: Plaintext of an encrypted value is never available to the EVM, the block propose Ecosystem: Zama FHEVM / FHE Solidity library (FHE.sol, euintX / ebool / eaddress / externalEuintX, CoprocessorConfig)."
    ),
    "flash-loan": (
        "A flash loan lets a borrower take an arbitrary amount of an asset with zero collateral, use it within a single transacti Components: Borrower; Lender; Initiator. Invariants: The lender must receive back `amount + fee` before the end of the transaction, o Ecosystem: ERC-3156 (Flash Loans standard, 2020) as the interoperable interface."
    ),
    "flash-swap": (
        "A flash swap is the AMM-native cousin of the flash loan, and it is not the same pattern: the borrowed asset is the *outp Components: Swapper/borrower; Pool contract; Callback recipient contract. Invariants: After the callback returns, the pool's balance of both assets must cover what it Ecosystem: Uniswap V2 `uniswapV2Call` as the canonical implementation, carried forward in V3 as the dedicated `flash` function with `uniswapV3FlashCallback`."
    ),
    "flashbots-protect": (
        "MEV-Boost fixed the *proposer* side of extraction by inserting a builder auction; MEV-Share fixed the *searcher* side by Components: Wallet / dapp; Protect RPC endpoint; Relay. Invariants: A transaction must never be broadcast to the public mempool on the private path; Ecosystem: Flashbots Protect RPC (rpc.flashbots.net)."
    ),
    "green-blockchain-patterns": (
        "A public blockchain's environmental footprint is almost entirely a property of *how blocks are agreed*, not of how many Components: Validators; Protocol developers; Rollup sequencers. Invariants: Security cost must scale with something an attacker cannot cheaply buy — capital Ecosystem: Ethereum PoS consensus (post-Merge, September 2022)."
    ),
    "hybrid-stablecoin-frax": (
        "Frax answered the question pure algorithmic stablecoins (UST, IRON) kept answering badly: can you get capital efficiency Components: Holder of FRAX; FXS holder; AMO contract. Invariants: The algorithmic mint/redeem path must only be reachable when the collateral rati Ecosystem: Frax Finance V1 (FXS + Frax Pools, 3-phase mint/redeem, recollateralizeFrax), V2 (AMO framework, Curve AMO), V3 (100% CR, non-redeemable, IORB oracle, Frax Bonds, Fraxtal)."
    ),
    "intent-solver-pattern": (
        "The intent/solver pattern inverts who solves the routing problem. Traditional bridges and routers make the *user* specif Components: User / swapper; Application / frontend; Origin settler. Invariants: A solver must never be required to spend its own assets, grant a permission, or Ecosystem: ERC-7683 (Cross Chain Intents) as the canonical solver-facing standard: current draft (`IResolver`, `ResolvedOrder` with steps/variables/payments/assumptions); earlier settler-based draft (`IOriginSettler`,"
    ),
    "interest-rate-model": (
        "A lending market is one shared pool of depositors' liquidity. Somebody can withdraw it at any moment, and if all of them Components: Borrowers; Suppliers; Risk admin / governance. Invariants: The borrow rate must be continuous at `U*` — `base + slope1` on both sides — or Ecosystem: Aave v2/v3 InterestRateStrategy (calculateInterestRates, getVariableRateSlope1/2, getBaseVariableBorrowRate, getMaxVariableBorrowRate)."
    ),
    "ipfs-gateway-fallback": (
        "An NFT contract returns `ipfs://<CID>/metadata.json`, but the client that renders it is an ordinary HTTP consumer with n Components: Token contract; Client / dapp; Primary gateway. Invariants: The CID, not the URL, is the identity — swapping hostnames must not change the c Ecosystem: IPFS public gateways: ipfs.io (path), dweb.link (subdomain), trustless-gateway.link (verifiable responses) — same backend pool."
    ),
    "ipfs-storage": (
        "A token or contract that needs to reference something larger than a word cannot store it on-chain, so it stores a conten Components: Publisher / token contract; IPFS node operator; Remote pinning service (Pinata, Filebase, own cluster). Invariants: A CID is derived from the content — the same bytes with the same chunking and co Ecosystem: IPFS Docs, Content Identifiers (CIDs) — multihash, multiformats, chunking, codecs, CIDv0/v1 — https://docs.ipfs.tech/concepts/content-addressing/."
    ),
    "layerzero-omnichain": (
        "A cross-chain application needs one contract per chain that share state — an omnichain fungible token whose supply moves Components: OApp (source); Endpoint V2 (per chain); DVN. Invariants: The Endpoint is the only caller of `lzReceive`, and it only succeeds when `_orig Ecosystem: LayerZero V2 `EndpointV2` (contract: quote / send / verify / lzReceive / sendCompose / lzCompose, delegates, nonce and messaging-channel state)."
    ),
    "light-client-bridge": (
        "Every bridge has to answer one question: who says the deposit happened on the source chain? The answer is the whole secu Components: Relayer (permissionless); Light client on the destination chain; Counterparty chain. Invariants: The trusted period must expire: a header older than `trusting_period` is rejecte Ecosystem: IBC 07-Tendermint light client."
    ),
    "liquid-restaking-lrt": (
        "An LRT wraps a restaked ETH (or LST) position into a transferable, DeFi-composable token. Native restaking forces you to Components: LRT holder; Vault / deposit pool; Strategy manager. Invariants: The LRT must remain redeemable at (or near) the backing value: `totalAssets / to Ecosystem: Ether.fi (eETH: 90% of protocol revenue to stakers, 10% to treasury; a reference fee split)."
    ),
    "liquidation-mechanism": (
        "Solvency thresholds are the easy half of over-collateralised design: computing a health factor below which a position ma Components: Liquidator / keeper; Defaulting account; Risk admin / governance. Invariants: The penalty must exceed the liquidator's execution cost (gas plus slippage plus Ecosystem: Aave v3 — close factor, liquidation bonus, protocol skim, v3.3 bad-debt burn."
    ),
    "lock-mint-bridge": (
        "Lock-and-mint is the default bridge shape and the one almost every description of 'bridging' actually means: the canonic Components: User; Predicate contract; RootChainManager. Invariants: The vault's canonical balance must always be at least the wrapped supply attribu Ecosystem: Polygon PoS bridge — RootChainManagerProxy, ChildChainManagerProxy, ERC20/ERC721/ERC1155 predicates."
    ),
    "merkle-whitelist": (
        "A token launch, a presale or an airdrop needs to restrict access to a specific list of addresses — but the list may be h Components: Snapshot/allowlist builder; Distributor contract; Claimant. Invariants: On-chain leaf construction must match off-chain exactly; the contract never trus Ecosystem: OpenZeppelin Contracts `MerkleProof` (verify / verifyCalldata / multiproof) and `BitMaps` for claim tracking."
    ),
    "meta-transactions-erc2771": (
        "An EOA without ETH cannot call a contract, which excludes users who have not funded a wallet, users on chains where they Components: Transaction signer; Gas relay; Trusted forwarder. Invariants: `_msgSender()` returns appended bytes ONLY when `msg.sender` is a trusted forwar Ecosystem: ERC-2771: Secure Protocol for Native Meta Transactions (Ethereum Improvement Proposals no. 2771, Final, 2020)."
    ),
    "mev-boost-pattern": (
        "Under PoS the block proposer is a randomly selected validator with no incentive or capacity to optimise block contents, Components: Validator; Relay; Block builder. Invariants: The validator signs a blinded header and never sees the payload before committin Ecosystem: Flashbots mev-boost (open-source PBS sidecar for PoS Ethereum) and its mev-geth heritage from the PoW Flashbots Auction."
    ),
    "mev-share-pattern": (
        "Flashbots Protect protects a user's transaction from frontrunning by routing it privately, but the searcher who backruns Components: Order flow source (wallet / dapp / Protect); MEV-Share Node; Searcher. Invariants: A bundle is only forwarded to builders when the builder agrees to satisfy the re Ecosystem: Flashbots MEV-Share protocol (specs for bundles v0.1 and the event streaming API; MEV-Share Node)."
    ),
    "multi-chain-deployment": (
        "A protocol that serves twenty chains cannot ship twenty different addresses: every SDK, front-end, bridge UI, block-expl Components: Deploy script / CI pipeline; Deterministic factory (bootstrap); Deployer account (EOA or multisig). Invariants: Every supported chain has the factory at the same address with the same runtime Ecosystem: Nick Johnson deterministic deployment proxy / CREATE2 deployer at 0x4e59b44847b379578588920cA78FbF26c0B4956C (keyless, ~25k uses on mainnet, preinstalled on several L2s)."
    ),
    "multisig": (
        "An EOA has exactly one key: lose it and the funds are gone; share it and a single compromise drains the account. Protoco Components: Owner; Safe account (proxy); Safe singleton. Invariants: A transaction executes only if at least `threshold` distinct current owners' sig Ecosystem: Safe (formerly Gnosis Safe) smart account: Safe.sol singleton, SafeProxy, OwnerManager, ModuleManager, GuardManager, FallbackManager."
    ),
    "native-restaking-eigenlayer": (
        "Native restaking repurposes staked ETH (or an LST) as economic security for services that have nothing to do with Ethere Components: Restaker / staker; Operator; AVS (ServiceManager). Invariants: Slashing must never be able to fail: shares are marked burnable/redistributable Ecosystem: EigenLayer core (StrategyManager, DelegationManager, AllocationManager, EigenPodManager, StrategyBaseTVLLimits) as the reference implementation."
    ),
    "nonce-management": (
        "A single monotonically increasing `nonce` per sender does two jobs at once: it orders transactions and it prevents repla Components: Account / smart contract; EntryPoint / NonceManager; Bundler / builder. Invariants: A `(account, key)` sequence is strictly monotonic and each value may be used exa Ecosystem: ERC-4337 Account Abstraction Using Alt Mempool — semi-abstracted nonce (192-bit key + 64-bit sequence) and `EntryPoint.getNonce`."
    ),
    "on-chain-aggregation": (
        "A DeFi protocol needs a price, a reserve total or a TWAP, and no single source can be trusted: one exchange can be manip Components: Data source aggregator; Oracle node operator; Aggregation contract (aggregator). Invariants: The on-chain answer is a deterministic function of the collected reports — given Ecosystem: Chainlink Data Feeds: AccessControlledOffchainAggregator behind a proxy, AggregatorV3Interface, deviation + heartbeat triggers."
    ),
    "on-chain-governance": (
        "A protocol's parameters are not immutable: interest rates, collateral factors, fees, the contract itself. Making them ad Components: Proposer; Voter / delegate; Governor. Invariants: A proposal's actions are fully specified at creation — `targets`, `values`, `sig Ecosystem: Compound Governor Bravo / GovernorAlpha with the eight-state ProposalState machine and `getPriorVotes` snapshotting."
    ),
    "on-chain-metadata": (
        "An NFT's identity is a tokenId; everything a holder and a marketplace need to know about it — name, description, image, Components: Token contract; Content host (IPFS / Arweave / CDN); Client / marketplace. Invariants: `tokenURI` MUST revert for a nonexistent or burned tokenId, never return a URL f Ecosystem: ERC-721 Metadata JSON Schema (name, description, image) and the `tokenURI(uint256)` interface id 0x5b5e139f."
    ),
    "onchain-ai-inference": (
        "A smart contract that needs a model's output — to price a prediction market, gate a carbon credit, score a transaction, Components: Model registry; Verifier; Prover / executor. Invariants: The contract MUST revert on every verification failure path (invalid proof, mode Ecosystem: ERC-7992: Verifiable ML Model Inference (ZKML) — model registry, ModelCommitment, IERCZKMLVerifier interface — https://eips.ethereum.org/EIPS/eip-7992."
    ),
    "optimistic-bridge": (
        "An optimistic rollup lets the base layer accept a state commitment it cannot cheaply check, so it must be able to un-acc Components: User; Gateway (e.g. L2StandardBridge); Message passer predeploy. Invariants: A withdrawal message hash may be executed at most once; the finalize step must r Ecosystem: Arbitrum Nitro / BoLD — Rollup, Outbox and NodeInterface.constructOutboxProof."
    ),
    "optimistic-rollup": (
        "Ethereum executes every transaction on every full node, so cost per transaction rises with congestion and rollups cannot Components: Sequencer / operator; L1 rollup contract; Challenger / watcher. Invariants: At least one honest watcher must be watching. The 1-of-N honest assumption is th Ecosystem: OP Stack / Optimism and the Superchain interop layer."
    ),
    "options-vault-ribbon": (
        "An options vault (Ribbon's 'Theta Vault') pools deposits into a single, continuously-run European options-selling strate Components: Depositor; Vault; Opyn (option protocol). Invariants: Collateral backing must be maintained for the full lifetime of every minted opti Ecosystem: Ribbon Finance Theta Vaults (V2: algorithmic 0.1-delta strike selection; V1: ETH call/put selling vaults) on Opyn oTokens, auctions on Paradigm."
    ),
    "oracle-pattern": (
        "The EVM cannot observe anything outside itself, so every protocol that needs a price, a reserve total, a weather reading Components: Consumer contract; Reporter / oracle node; Aggregation contract. Invariants: Every answer must carry an `updatedAt`; staleness is a failure condition the con Ecosystem: Chainlink Data Feeds and AccessControlledOffchainAggregator (push, threshold-triggered)."
    ),
    "over-collateralized-lending": (
        "Over-collateralised lending lets a borrower lock volatile collateral and draw a stable or lower-volatility asset against Components: Supplier; Borrower; Liquidator. Invariants: Health factor must never fall below 1 for a position that is not liquidatable, a Ecosystem: Aave v2/v3 (aTokens + variableDebtTokens + liquidityIndex, health factor, close factor, eMode, v3.3 bad-debt burn) as the canonical implementation."
    ),
    "ownable": (
        "Ownable is the smallest possible privilege model for a smart contract: exactly one address may call a set of administrat Components: Owner; Pending owner (Ownable2Step); Users / integrators. Invariants: Exactly one address is the owner at all times, except after `renounceOwnership() Ecosystem: OpenZeppelin Contracts Ownable, Ownable2Step, AccessManager, AccessControl, and AccessControlDefaultAdminRules as the reference implementations."
    ),
    "paymaster-pattern": (
        "A native transaction must be signed by the payer and paid for by the payer in the gas token. That single constraint forc Components: Paymaster contract; EntryPoint; Bundler. Invariants: Both `validatePaymasterUserOp` and `postOp` MUST only accept calls from the trus Ecosystem: ERC-4337 EntryPoint v0.7 through v0.9 as the execution hub (v0.9 latest, ABI-compatible for paymasters; v0.6 legacy)."
    ),
    "perpetual-futures": (
        "A perpetual future has no expiry, so it has no settlement to force it to converge on spot — and without convergence a pe Components: Long trader; Short trader; Liquidation engine / keeper. Invariants: Funding transfers value only between longs and shorts — never to or from the ven Ecosystem: dYdX v4 (Cosmos SDK chain, on-chain order book + matching engine, validator-assembled oracle prices via vote extensions, premium/8 + interest funding with 600% cap, insurance fund) as the canonical reference."
    ),
    "plasma": (
        "Plasma was the first general framework for moving computation off a blockchain while keeping the root chain as the arbit Components: Operator / aggregator; Root-chain exit contract; Exiter. Invariants: An exit must be cancellable by anyone who can produce proof of earlier spend, in Ecosystem: OMG Network (MoreVP Plasma MVP) production deployment, audited by ConsenSys Diligence."
    ),
    "plonk-pattern": (
        "Groth16's practical dominance came at a price that is easy to forget because it is invisible in the proof object: every Components: Circuit designer; Universal setup participants; Prover. Invariants: The universal SRS must cover the largest circuit the system will ever prove — on Ecosystem: PLONK (ePrint 2019/953)."
    ),
    "pull-over-push": (
        "A contract that distributes value to many recipients has a choice: push (call out to each recipient during one transacti Components: Payer contract; Escrow / PullPayment holder; Payee / claimant. Invariants: The credited amount is set to zero before any value leaves the contract, so a re Ecosystem: OpenZeppelin Contracts 4.x `PullPayment` as the historical reference implementation (removed in v5.0)."
    ),
    "quadratic-voting": (
        "One-address-one-vote is trivially Sybil-attacked and one-token-one-vote lets whales decide everything, while a flat per- Components: Voter / credit holder; Ballot curator; Credit issuer. Invariants: A voter's total credit spend across all ballot items is bounded by their budget Ecosystem: Snapshot — the most widely used DAO governance platform supporting quadratic (square-root-weighted) voting strategies."
    ),
    "rage-quit": (
        "A DAO holds pooled capital and makes decisions by vote. Without an exit mechanism, a minority that disagrees with a pass Components: Member (share holder); Loot holder; Guild bank. Invariants: A member cannot rage quit while any proposal they voted YES on is unprocessed — Ecosystem: Moloch v1 (austintgriffith/moloch, 2019) — origin of voting shares, loot tokens, guild bank, and ragequit."
    ),
    "rainbowkit-pattern": (
        "Raw wallet connection is one of the highest-friction steps in a dApp. The app needs to discover which wallets the user h Components: DApp front-end; RainbowKit; wagmi. Invariants: The connector set must be deterministic for a given chain list — wallet ordering Ecosystem: RainbowKit (@rainbow-me/rainbowkit) built on wagmi, viem, and TanStack Query."
    ),
    "real-estate-tokenization": (
        "Property is a legal claim recorded in a county registry and enforced by courts, not a cryptographic balance. A token alo Components: SPV / legal wrapper; Property administrator / manager; Identity registry. Invariants: The legal wrapper (SPV/trust) must hold title before any token is minted; a toke Ecosystem: ERC-3643 permissioned token standard and the T-REX reference suite."
    ),
    "rebase-mechanism": (
        "Rebasing flips the convention that every yield-bearing token inherits from ERC-20: the *balance* moves rather than the * Components: Holder; Rebase oracle; Holder contract (vault, pool, lending market). Invariants: `totalShares` must be conserved by a rebase: a rebase changes the rate (or `tota Ecosystem: Lido stETH / wstETH (daily rebase, 1e27 share rate, buffered/transient/beacon components)."
    ),
    "reentrancy-guard": (
        "The EVM gives the callee of an external call full control of the remaining gas, and `msg.sender` changes with every hop. Components: Guarded contract; Calling contract / token; Callback receiver. Invariants: The guard must be set before any external call and cleared only after all state Ecosystem: OpenZeppelin Contracts `ReentrancyGuard`, `ReentrancyGuardTransient`, and `nonReentrantView`."
    ),
    "reveal-mechanism": (
        "On a public chain, timing is a weapon. Whoever learns a fact first acts on it — a bidder who sees a rival's maximum bid Components: Committer / bidder; Auction / selection contract; Revealer (self or third party). Invariants: Binding: the value committed in phase one must be immovable after the bidding de Ecosystem: ENS registrar (bid/reveal, deposits, 5-day auctions)."
    ),
    "rollup-as-a-service": (
        "A production rollup is not a smart contract. It is a sequencer, a batch submitter, a prover or dispute-game service, an Components: Chain owner (customer); RaaS operator; Rollup framework. Invariants: The customer must retain ownership of the rollup contract, sequencer keys, and u Ecosystem: OP Stack / Optimism Superchain."
    ),
    "royalty-enforcement": (
        "EIP-2981 tells anyone what royalty a token claims, and nothing more. The standard is explicitly advisory: royalty paymen Components: NFT contract (ERC-721-C / ERC-1155-C); Transfer validator / registry; Marketplace (Seaport + zone). Invariants: The registry flag MUST be scoped to the exact operator, token id (and amount for Ecosystem: EIP-2981 NFT Royalty Standard as the amount signal."
    ),
    "semi-fungible-tokens": (
        "Many collectible and ticketing products need more than one copy of the 'same' thing, and yet not as many as a fungible t Components: Token contract; Metadata / trait contract; Marketplace. Invariants: Total supply of an SFT token id must be enumerable and bounded — a fixed edition Ecosystem: ERC-1155 Multi Token Standard as the primary SFT substrate."
    ),
    "session-keys-pattern": (
        "A dApp that needs twenty signatures for twenty actions has two bad options: ask the user to sign every time (friction, a Components: Owner; Agent / dApp; Account (smart wallet). Invariants: Every permission MUST be bound to the account address and chainId; an unbound pe Ecosystem: ERC-4337 with ERC-7579 validators as the substrate for session permissions."
    ),
    "sidechain-validator": (
        "A rollup derives its security from the settlement chain: it posts data and proofs there, and L1 enforces correctness. Th Components: Sidechain validators; Sequencer / proposer; Parent-chain escrow / bridge contract. Invariants: The bridge MUST NOT mint or release more value than it holds in escrow; a compro Ecosystem: Polygon PoS (Heimdall + Bor) with a guardian multisig as the canonical sidechain."
    ),
    "smart-contract-pattern": (
        "Deploying a contract costs gas proportional to its bytecode, and deployed code is immutable. That creates two recurring Components: Implementation / logic contract; Proxy / clone; Factory. Invariants: `DELEGATECALL` MUST forward all remaining gas and bubble up revert data, or the Ecosystem: ERC-1167 Minimal Proxy Contract as the standard clone bytecode."
    ),
    "snapshot-governance": (
        "On-chain governance costs a transaction per action, which prices out exactly the low-stakes participation that builds a Components: Space admin; Proposer; Voter. Invariants: Voting power is evaluated at the proposal's fixed snapshot timestamp, never at t Ecosystem: Snapshot (snapshot-labs) — the hub, GraphQL API, and space model; gasless off-chain multi-governance."
    ),
    "social-recovery-pattern": (
        "A single key is the weakest link in self-custody: losing it loses everything, and hardware does not prevent a lost devic Components: Account owner; Guardians; Social recovery module / validator. Invariants: The recovery nonce MUST be independent of the account's transaction nonces so a Ecosystem: ERC-7093 Social Recovery Interface with RecoveryPolicyVerifier as the standard interface."
    ),
    "soulbound-token": (
        "Many real-world facts about a person or an organisation are not transferable: a degree, a professional licence, a compli Components: Issuer; Holder / recipient; Verifier. Invariants: Every transfer function MUST revert for a token whose burn authority has not bee Ecosystem: ERC-5192 Minimal Soulbound Token interface."
    ),
    "stable-swap-curve": (
        "StableSwap answers a specific problem: x*y=k is the wrong curve for assets that should trade near 1:1. The whitepaper's Components: Liquidity provider; Swapper; Pool contract. Invariants: The invariant must hold (to within the convergence tolerance) at every state cha Ecosystem: Curve Finance StableSwap (original whitepaper, A=85 / fee 0.06% recommendation, the StableSwap invariant) and StableSwap-NG (Vyper Math contract, up to 8 coins per pool)."
    ),
    "staking-rewards": (
        "Staking rewards distribute a fixed or rate-limited emission to depositors proportional to their staked balance and the t Components: Staker / farmer; Pool (per allocation point); MasterChef contract. Invariants: A user must never be able to claim rewards for time before their deposit — `rewa Ecosystem: SushiSwap MasterChef (the canonical implementation: accSushiPerShare, rewardDebt, allocPoint, 1e12 precision, block-based) and MasterChef v2 (adds per-pool Rewarder for double incentives, BoringMath uint128/uint64"
    ),
    "state-channel": (
        "Rollups amortise cost by batching; channels amortise it by not touching the chain at all. Two parties who already trust Components: Channel participants; On-chain adjudicator contract; Watchtower. Invariants: A state update is only valid if signed by ALL participants — this is what remove Ecosystem: State and payment channels as documented by ethereum.org."
    ),
    "stealth-address-pattern": (
        "Ethereum is fully transparent: sending to Alice publishes that Alice received it, and any observer can build a graph of Components: Recipient; Sender; ERC-5564 Announcer. Invariants: The shared secret must be unreachable from the published keys alone — this is th Ecosystem: ERC-5564 Stealth Addresses with the singleton Announcer contract."
    ),
    "storage-packing": (
        "The EVM reads and writes storage one 32-byte word at a time, and the Solidity compiler will pack several sub-32-byte val Components: Contract author; Solidity compiler; EVM. Invariants: Only contiguous items smaller than 32 bytes share a slot, in declaration order; Ecosystem: Solidity documentation, Layout of State Variables in Storage — the canonical packing rules — https://docs.soliditylang.org/en/stable/internals/layout_in_storage.html."
    ),
    "streaming-payments-sablier": (
        "A streaming payment releases tokens to a recipient continuously over time, rather than in one lump at a fixed future dat Components: Sender / payer; Recipient; Lockup contract. Invariants: The sum of all withdrawn amounts plus the currently-withdrawable amount must nev Ecosystem: Sablier Lockup (Linear, Dynamic, Tranched, Price-Gated models; LockupMath library; ERC-721 streams; SablierComptroller minimum fee) as the canonical implementation."
    ),
    "timelock": (
        "A DAO or multisig that can change a protocol's parameters, upgrade its contracts, or move its treasury the instant a vot Components: Proposer; Executor; Canceller. Invariants: The minimum delay MUST only be changeable through the timelock itself — an admin Ecosystem: Compound Timelock as the original widely-adopted implementation."
    ),
    "tokenization": (
        "An asset — a share, a bond, a unit of money, a piece of property, a commodity — exists as a record in some institution's Components: Issuer; Custodian; Transfer agent / registrar. Invariants: The on-chain record and the off-chain legal claim MUST reference the same claim Ecosystem: BIS Innovation Hub projects Helvetia, Jura, Dunbar, Mariana, and Pine as the reference institutional experiments."
    ),
    "tokenized-treasury-rwa": (
        "On-chain treasury management has a gap that stablecoins do not fill: a stablecoin preserves principal but earns nothing, Components: Asset manager / adviser; Issuer / tokenization provider; Custodian. Invariants: The token's NAV MUST remain backed 1:1 by the fund's assets; yield accrues to ho Ecosystem: Securitize as issuer/tokenization provider and registered transfer agent for BUIDL and other vehicles (Apollo ACRED, Hamilton Lane/KKR funds); Franklin Templeton runs its own transfer-agent platform for BENJI."
    ),
    "transaction-replacement": (
        "A broadcast transaction is not a submission — it is a bid. Every node in the network holds it in a local mempool and sor Components: Original sender; Replacing sender; Node mempool. Invariants: A replacement MUST use the same `(sender, nonce)` as the transaction it replaces Ecosystem: go-ethereum `core/txpool/legacypool/list.go` replacement rules (10% bump on both fee cap and tip cap; formerly `core/tx_list.go`)."
    ),
    "transaction-status-tracking": (
        "Broadcasting a transaction returns a hash and nothing else. The transaction is now in a race with every other bid in the Components: Sender / wallet; RPC provider; Mempool. Invariants: A transaction's terminal state must be determinable — the system must converge t Ecosystem: Ethereum JSON-RPC (`eth_getTransactionReceipt`, `eth_getBlockByNumber` with pending/safe/finalized tags)."
    ),
    "unchecked-math": (
        "EVM arithmetic wraps silently: `uint8(255) + 1` is `0`, and a subtraction that should have failed returns a value near ` Components: Compiler; Contract author; Auditor / static analysis. Invariants: Every balance, share, reserve, and price computation MUST be checked unless wrap Ecosystem: Solidity 0.8 checked arithmetic and the `Panic(0x11)` error code as the protocol-level default."
    ),
    "uniswapx-pattern": (
        "UniswapX is a permissionless, auction-based swapping protocol where the swapper signs an order off-chain and never submi Components: Swapper; Quoter; Filler. Invariants: The swapper must never receive less than the signed minimum output amount, at an Ecosystem: UniswapX (Dutch V2 reactor on Ethereum; Dutch V3 block-based reactor on Arbitrum/Arc/Avalanche/Base/BNB/Ink/Monad/Robinhood Chain/Tempo/Unichain) as the reference implementation."
    ),
    "user-operations-erc4337": (
        "An Ethereum transaction binds the signer to the payer, to the gas token, and to a single call. Everything users actually Components: Smart Contract Account (sender); EntryPoint (v0.7/v0.8/v0.9, ABI-compatible); Bundler. Invariants: `validateUserOp` MUST NOT modify state, read its own balance, or call untrusted Ecosystem: EntryPoint v0.7/v0.8/v0.9 singleton contracts as the execution hub (v0.9 current since Nov 2025; v0.6 legacy)."
    ),
    "validium": (
        "A ZK-rollup posts its transaction data to L1 so that anyone can reconstruct the state, prove their balance, and withdraw Components: Operator / block producer; Prover; Data Availability Committee (DAC). Invariants: A state update MUST be accompanied by both a validity proof and an availability Ecosystem: StarkWare StarkEx as the reference implementation operating in both rollup and validium modes."
    ),
    "ve-tokenomics": (
        "A DeFi protocol that mints inflationary emissions needs to decide where they go, and plain token governance fails at thi Components: Locker / veTOKEN holder; VotingEscrow contract; GaugeController. Invariants: veTOKEN is non-transferable and cannot be withdrawn before `unlock_time`; lockin Ecosystem: Curve VotingEscrow (`VotingEscrow.sol`, Aragon/DAO) — the reference implementation of veCRV; bias/slope history, weekly-rounded expiries, scheduled slope changes, SmartWalletChecker."
    ),
    "walletconnect-protocol": (
        "Injected browser providers only work when the dApp and the wallet are in the same browser context. Mobile wallets are se Components: DApp client; Wallet client; Relay. Invariants: Session traffic MUST be encrypted end-to-end between the two clients; the relay Ecosystem: WalletConnect v2 Sign API with pairing/session decoupling and CAIP-27 request envelopes."
    ),
    "wormhole-messaging": (
        "Two blockchains cannot verify each other's state, so nothing minted on chain B can be recognised as backed by anything t Components: Guardians (19); Core Contract; Executor / relayer. Invariants: A VAA is valid only if it carries at least the current threshold (13-of-19) of g Ecosystem: Wormhole Guardian network (19 validators, 13-of-19 threshold) and the Core Contract on each chain."
    ),
    "zk-rollup": (
        "An optimistic rollup trusts the operator until someone disputes, which means a seven-day withdrawal delay and a permanen Components: Sequencer / operator; Prover; L1 verifier contract. Invariants: A state root MUST NOT be accepted unless a valid proof is presented for the tran Ecosystem: zkSync Era (Boojum/EraVM), Scroll (OpenVM), Linea, and Taiko (type 1) as deployed ZK rollups; Polygon zkEVM Mainnet Beta was sunset in July 2026."
    ),
    "zksnark-groth16": (
        "A ZK-rollup or a privacy protocol needs the prover to publish a small artefact that lets anyone verify a large computati Components: Prover; Verifier; Setup contributors. Invariants: The toxic waste (`τ, α, β, γ, δ`) MUST be destroyed by every ceremony contributo Ecosystem: snarkjs for ceremony management, R1CS compilation, and Groth16 prove/verify."
    ),
    "zkstark-pattern": (
        "A zk-SNARK buys compact proofs and fast verification at the price of a trusted setup — a secret whose leakage silently e Components: Prover; Verifier; L1 verifier contract. Invariants: No secret parameter may exist that, if known, permits forging a proof — this is Ecosystem: StarkWare StarkEx and Starknet as the primary production STARK deployments."
    ),
}


def get_style_guidance(style: str) -> str:
    """Return canonical-shape guidance for ``style`` with a safe default fallback."""
    return STYLE_GUIDANCE.get(style, DEFAULT_STYLE_GUIDANCE)
