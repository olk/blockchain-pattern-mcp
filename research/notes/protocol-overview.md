---
title: Protocol Overview
id: protocol-overview
tags:
- real-estate
created: '2026-10-24T11:07:11.799558Z'
source: https://docs.fabrica.land/docs/architecture
source_domain: docs.fabrica.land
fetched_at: '2026-10-24T11:07:11.798420Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Protocol Overview
For AI agents: the docs index is at https://docs.fabrica.land/llms.txt. Append .md to any documentation page URL to get its markdown version.
Fabrica is built on the principle that property ownership should be as direct and self-sovereign as holding any other digital asset. The protocol creates a binding connection between onchain tokens and real-world property rights, with no intermediary standing between the token holder and their property. The connection is legal, not nominal: transferring the token to a new owner is intended to operate as a conveyance of the underlying property. First American has underwritten title insurance on a property that went through the Fabrica trust, validating the chain of title the structure produces (see
Title insurance after tokenization
). California State Board of Equalization Tax Counsel stated in a written informational analysis (2022) that "a transfer of the digital Token is, in substance, a transfer of the underlying real property itself."
Fabrica is a full system, not a single smart contract. The legal trust, the regulatory licenses, the validation and Property checks services, the lending and oracle integrations, the valuation pipeline, and the county recording infrastructure compose into one protocol that has operated in production through the full property lifecycle, including loans originated, repaid, and defaulted through to recovery.
The protocol is asset-class-agnostic. The trust, token, and validation model apply to any deeded real property; nothing in the architecture is land-specific. Land is the current focus because it is the most underserved and least encumbered real property. Land is the last major asset class not yet onchain. Treasuries are tokenized. Gold is tokenized. Land is next.
Core Design Principles
Truly Non-Custodial
The Fabrica Trust is designed with no corporate intermediary:
No Company in the Trust
: Fabrica as a company has no role in the trust structure. The trust exists solely between the property, the trustee (often the owner themselves), and the token holder.
Direct Control
: The token holder controls the property directly. There is no intermediary to go through and no permission to ask: not Fabrica's, not anyone's. Your rights come from the trust agreement, not from us, so they hold even if Fabrica disappeared.
No Custodianship
: Fabrica never holds or controls your property token. Property tokens are always in the owner's account.
Permissionless
Anyone can interact with the protocol without requiring approval:
Open Smart Contracts
: The token contracts implement standard interfaces (ERC-1155, ERC-7496, ERC-7572) and can be accessed by any compatible application.
Permissionless Transfers
: Property tokens can be transferred, sold, or used as collateral without requiring Fabrica's involvement.
Open Source Legal Instruments
: The trust agreement is open source under CC0-1.0, available for anyone to review, use, or adapt.
Resilient by Design
The protocol is designed to function independently of Fabrica's existence:
Walk-Away Test
: Every token holder can control and operate their property through their token, regardless of whether Fabrica continues to exist as a company.
Direct Contract Interaction
: Users can interact directly with the smart contracts via Etherscan or any Web3 interface.
Emergency Redemption
: Token holders can burn their tokens and work with any lawyer to transfer title out of the trust, no Fabrica involvement required.
Token Recovery
: Even if wallet access is lost, the trust agreement provides a
self-service recovery path
that works through the county recording system, no blockchain access needed.
Decentralized Storage
: Property data is stored on IPFS, not on Fabrica servers.
Architecture Overview
Pillar
Description
Learn More
Blockchain Layer
ERC-1155 smart contracts and IPFS storage
Property Token
Validation Services
Title verification and Property checks
Validators
Ecosystem Integrations
DeFi lending and marketplaces
Integrations
Legal Foundation
Trust structures and operating agreements
Legal Wrappers
What This Means for Users
For Property Owners:
You have complete control over your property at all times
No one can prevent you from transferring, selling, or using your property as collateral
Your ownership is secured by cryptographic keys, not by trusting a company
Even if Fabrica ceased operations, your property rights remain intact and enforceable
For Developers and Operators:
Build on standard, open interfaces without requiring Fabrica's permission
Access property data from decentralized infrastructure
Integrate with any ERC-1155 compatible protocol or marketplace
Transfer property as a token transfer, in place of the per-transaction title work, escrow, recording, and settlement float of a traditional closing; the cost is similar whether one property or many are moved
Draw loans against held property programmatically through the lending integration, priced off the public valuation feed, without a separate origination process per asset
For the Ecosystem:
A true public good infrastructure for onchain real estate
No single point of failure or central authority
Composable with existing DeFi and NFT infrastructure
Land as collateral across DeFi, the missing RWA primitive
Technical Standards
The protocol implements widely-adopted standards for maximum compatibility:
Standard
Purpose
ERC-1155
Multi-token standard for property tokens
ERC-7496
Dynamic traits for onchain metadata
ERC-7572
Contract-level metadata
IPFS
Decentralized storage for property data
Updated
8 days ago
Did this page help you?
Yes
No
Copy Page