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
Schema enumerations for MCP blockchain pattern system.

This module defines enumerations used across the pattern pipeline including
PatternCategory for classifying blockchain patterns, PatternLayer for the
chain-stack layer, BlockchainDomain for category/layer filtering, and
BlockchainStyle for blockchain pattern names.
"""

from enum import Enum


# FR-19: The system SHALL support blockchain pattern categories (16 values,
# attested in docs/pattern-schema.json).
# IC-12: PatternCategory enumeration SHALL have exactly 16 values
class PatternCategory(str, Enum):
    """
    Enumeration of blockchain pattern categories.

    This enum categorizes blockchain patterns for filtering and selection
    during the pipeline workflow. Uses str mixin for JSON serialization compatibility.
    Values are attested in docs/pattern-schema.json ``category`` enum.
    """

    ACCOUNT_ABSTRACTION = "account-abstraction"
    BRIDGE = "bridge"
    DEFI_PRIMITIVE = "defi-primitive"
    DEFI_TRADING = "defi-trading"
    DEVELOPER_TOOLING = "developer-tooling"
    GOVERNANCE = "governance"
    IDENTITY = "identity"
    L2_SCALING = "l2-scaling"
    LIFECYCLE = "lifecycle"
    MEV = "mev"
    NFT = "nft"
    ORACLE = "oracle"
    PRIVACY = "privacy"
    SECURITY = "security"
    STORAGE = "storage"
    TOKEN_STANDARD = "token-standard"


# PatternLayer: 20 chain-stack layer values attested in docs/pattern-schema.json.
# Used by Pattern.layer and as the second leg of category/layer filtering.
class PatternLayer(str, Enum):
    """
    Enumeration of chain-stack layers where a blockchain pattern operates.

    Values are attested in docs/pattern-schema.json ``layer`` enum.
    """

    BRIDGE = "bridge"
    CONSENSUS = "consensus"
    DATA_AVAILABILITY = "data-availability"
    DEFI_PRIMITIVE = "defi-primitive"
    DEFI_TRADING = "defi-trading"
    EXECUTION = "execution"
    GOVERNANCE = "governance"
    IDENTITY = "identity"
    MEMPOOL = "mempool"
    MEV = "mev"
    NETWORKING = "networking"
    NFT = "nft"
    ORACLE = "oracle"
    PRIVACY = "privacy"
    SCALING_L2 = "scaling-l2"
    SECURITY = "security"
    STORAGE = "storage"
    TOKEN_STANDARD = "token-standard"
    TOOLING = "tooling"
    WALLET = "wallet"


# BlockchainDomain: 24-value union of PatternCategory + PatternLayer slugs.
# Used for category/layer filtering (filter_by_domain) and the retrieval
# legs built in src/patterns/nodes.py.
# Distinct from BlockchainStyle which describes blockchain pattern names.
class BlockchainDomain(str, Enum):
    """
    Enumeration of blockchain domain slugs for pattern filtering.

    This enum is the 24-value union of the PatternCategory and PatternLayer
    value sets. It is the source corpus for the dense (FAISS) and BM25
    retrieval legs built from the shared domain-slug nodes in
    src/patterns/nodes.py.

    This is distinct from BlockchainStyle which describes the blockchain
    pattern name (e.g. zk-rollup, state-channel, optimistic-bridge).
    """

    ACCOUNT_ABSTRACTION = "account-abstraction"
    BRIDGE = "bridge"
    CONSENSUS = "consensus"
    DATA_AVAILABILITY = "data-availability"
    DEFI_PRIMITIVE = "defi-primitive"
    DEFI_TRADING = "defi-trading"
    DEVELOPER_TOOLING = "developer-tooling"
    EXECUTION = "execution"
    GOVERNANCE = "governance"
    IDENTITY = "identity"
    L2_SCALING = "l2-scaling"
    LIFECYCLE = "lifecycle"
    MEMPOOL = "mempool"
    MEV = "mev"
    NETWORKING = "networking"
    NFT = "nft"
    ORACLE = "oracle"
    PRIVACY = "privacy"
    SCALING_L2 = "scaling-l2"
    SECURITY = "security"
    STORAGE = "storage"
    TOKEN_STANDARD = "token-standard"
    TOOLING = "tooling"
    WALLET = "wallet"


# BlockchainDomain: 376 problem-space domain values for pattern suitability filtering.
# Used by Pattern.category/Pattern.layer and the retrieval
# legs built in src/patterns/nodes.py.
# Distinct from BlockchainStyle which describes blockchain approach names.
# BlockchainStyle: canonical blockchain pattern names from pattern JSON files.
# Used as Pattern.name and BlockchainDesign.overview.style values.
# Distinct from BlockchainDomain which describes the category/layer.

class BlockchainStyle(str, Enum):
    """
    Enumeration of canonical blockchain pattern names from pattern JSON files.

    This enum defines the canonical blockchain pattern names used as the name
    field in pattern JSON files and as the BlockchainDesign.overview.style value.
    Values match Pattern.name exactly — sourced from pattern/*.json files.

    Distinct from BlockchainDomain which describes the category/layer.

    Note: pattern/ contains one *.json file per entry; the count
    is verified by tests/unit/schemas/test_enums.py:test_has_N_values.
    """

    ALGORITHMIC_STABLECOIN = "algorithmic-stablecoin"
    ARWEAVE_PERMANENT = "arweave-permanent"
    AUTO_COMPOUNDING = "auto-compounding"
    BONDING_CURVE_PATTERN = "bonding-curve-pattern"
    BURN_MINT_BRIDGE = "burn-mint-bridge"
    CALLDATA_OVER_MEMORY = "calldata-over-memory"
    CALLDATA_STORAGE = "calldata-storage"
    CARBON_CREDIT_TOKENIZATION = "carbon-credit-tokenization"
    CCIP_MESSAGING = "ccip-messaging"
    CDP_MAKER = "cdp-maker"
    CHECKS_EFFECTS_INTERACTIONS = "checks-effects-interactions"
    CLONE_FACTORY_EIP1167 = "clone-factory-eip1167"
    CONCENTRATED_LIQUIDITY = "concentrated-liquidity"
    CONSTANT_PRODUCT_AMM = "constant-product-amm"
    CONVICTION_VOTING = "conviction-voting"
    COW_PROTOCOL_PATTERN = "cow-protocol-pattern"
    CREATE2_DETERMINISTIC = "create2-deterministic"
    DATA_TIMESTAMPING = "data-timestamping"
    DYNAMIC_NFT = "dynamic-nft"
    EIP2981_ROYALTIES = "eip2981-royalties"
    EIP4844_BLOB = "eip4844-blob"
    EIP712_TYPED_DATA = "eip712-typed-data"
    ERC1155 = "erc1155"
    ERC20_VOTES = "erc20-votes"
    ERC3643_COMPLIANCE = "erc3643-compliance"
    ERC4337 = "erc4337"
    ERC4626_VAULT = "erc4626-vault"
    ERC6551_TBA = "erc6551-tba"
    ERC721 = "erc721"
    ERC721_BURNABLE = "erc721-burnable"
    ERC721_ENUMERABLE = "erc721-enumerable"
    ERC721A = "erc721a"
    ERC998_COMPOSABLE = "erc998-composable"
    ETERNAL_STORAGE_PATTERN = "eternal-storage-pattern"
    FHE_PATTERN = "fhe-pattern"
    FLASH_LOAN = "flash-loan"
    FLASH_SWAP = "flash-swap"
    FLASHBOTS_PROTECT = "flashbots-protect"
    GREEN_BLOCKCHAIN_PATTERNS = "green-blockchain-patterns"
    HYBRID_STABLECOIN_FRAX = "hybrid-stablecoin-frax"
    INTENT_SOLVER_PATTERN = "intent-solver-pattern"
    INTEREST_RATE_MODEL = "interest-rate-model"
    IPFS_GATEWAY_FALLBACK = "ipfs-gateway-fallback"
    IPFS_STORAGE = "ipfs-storage"
    LAYERZERO_OMNICHAIN = "layerzero-omnichain"
    LIGHT_CLIENT_BRIDGE = "light-client-bridge"
    LIQUID_RESTAKING_LRT = "liquid-restaking-lrt"
    LIQUIDATION_MECHANISM = "liquidation-mechanism"
    LOCK_MINT_BRIDGE = "lock-mint-bridge"
    MERKLE_WHITELIST = "merkle-whitelist"
    META_TRANSACTIONS_ERC2771 = "meta-transactions-erc2771"
    MEV_BOOST_PATTERN = "mev-boost-pattern"
    MEV_SHARE_PATTERN = "mev-share-pattern"
    MULTI_CHAIN_DEPLOYMENT = "multi-chain-deployment"
    MULTISIG = "multisig"
    NATIVE_RESTAKING_EIGENLAYER = "native-restaking-eigenlayer"
    NONCE_MANAGEMENT = "nonce-management"
    ON_CHAIN_AGGREGATION = "on-chain-aggregation"
    ON_CHAIN_GOVERNANCE = "on-chain-governance"
    ON_CHAIN_METADATA = "on-chain-metadata"
    ONCHAIN_AI_INFERENCE = "onchain-ai-inference"
    OPTIMISTIC_BRIDGE = "optimistic-bridge"
    OPTIMISTIC_ROLLUP = "optimistic-rollup"
    OPTIONS_VAULT_RIBBON = "options-vault-ribbon"
    ORACLE_PATTERN = "oracle-pattern"
    OVER_COLLATERALIZED_LENDING = "over-collateralized-lending"
    OWNABLE = "ownable"
    PAYMASTER_PATTERN = "paymaster-pattern"
    PERPETUAL_FUTURES = "perpetual-futures"
    PLASMA = "plasma"
    PLONK_PATTERN = "plonk-pattern"
    PULL_OVER_PUSH = "pull-over-push"
    QUADRATIC_VOTING = "quadratic-voting"
    RAGE_QUIT = "rage-quit"
    RAINBOWKIT_PATTERN = "rainbowkit-pattern"
    REAL_ESTATE_TOKENIZATION = "real-estate-tokenization"
    REBASE_MECHANISM = "rebase-mechanism"
    REENTRANCY_GUARD = "reentrancy-guard"
    REVEAL_MECHANISM = "reveal-mechanism"
    ROLLUP_AS_A_SERVICE = "rollup-as-a-service"
    ROYALTY_ENFORCEMENT = "royalty-enforcement"
    SEMI_FUNGIBLE_TOKENS = "semi-fungible-tokens"
    SESSION_KEYS_PATTERN = "session-keys-pattern"
    SIDECHAIN_VALIDATOR = "sidechain-validator"
    SMART_CONTRACT_PATTERN = "smart-contract-pattern"
    SNAPSHOT_GOVERNANCE = "snapshot-governance"
    SOCIAL_RECOVERY_PATTERN = "social-recovery-pattern"
    SOULBOUND_TOKEN = "soulbound-token"
    STABLE_SWAP_CURVE = "stable-swap-curve"
    STAKING_REWARDS = "staking-rewards"
    STATE_CHANNEL = "state-channel"
    STEALTH_ADDRESS_PATTERN = "stealth-address-pattern"
    STORAGE_PACKING = "storage-packing"
    STREAMING_PAYMENTS_SABLIER = "streaming-payments-sablier"
    TIMELOCK = "timelock"
    TOKENIZATION = "tokenization"
    TOKENIZED_TREASURY_RWA = "tokenized-treasury-rwa"
    TRANSACTION_REPLACEMENT = "transaction-replacement"
    TRANSACTION_STATUS_TRACKING = "transaction-status-tracking"
    UNCHECKED_MATH = "unchecked-math"
    UNISWAPX_PATTERN = "uniswapx-pattern"
    USER_OPERATIONS_ERC4337 = "user-operations-erc4337"
    VALIDIUM = "validium"
    VE_TOKENOMICS = "ve-tokenomics"
    WALLETCONNECT_PROTOCOL = "walletconnect-protocol"
    WORMHOLE_MESSAGING = "wormhole-messaging"
    ZK_ROLLUP = "zk-rollup"
    ZKSNARK_GROTH16 = "zksnark-groth16"
    ZKSTARK_PATTERN = "zkstark-pattern"
