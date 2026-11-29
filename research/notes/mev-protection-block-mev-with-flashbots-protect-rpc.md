---
title: MEV Protection - Block MEV With Flashbots Protect RPC
id: mev-protection-block-mev-with-flashbots-protect-rpc
tags:
- flashbots
created: '2026-10-24T10:20:41.480913Z'
source: https://docs.flashbots.net/flashbots-protect/overview
source_domain: docs.flashbots.net
fetched_at: '2026-10-24T10:20:41.480251Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

MEV Protection - Block MEV With Flashbots Protect RPC
Skip to main content
Flashbots Protect is a cheaper and safer way to transact on Ethereum. It protects your transactions from frontrunning and gives you refunds on gas fees and MEV.
Key benefits:
Frontrunning protection:
Transactions are sent to a private Flashbots mempool where they will be hidden from frontrunning and sandwich bots.
Refunds
: If your transaction creates MEV, you can earn an
MEV refund
. If your transaction pays high priority fees, you can earn
gas fee refunds
.
No failed transactions:
Transactions are only included in the block if they do not revert. Users do not pay fees for failed transactions.
Configurable:
You can customize your privacy, speed, and refund settings.
Use Flashbots Protect by clicking the button below or by sending
`eth_sendRawTransaction`
API requests to
`rpc.flashbots.net/fast`
.
We want to thank MiningDAO, mistX, and Nethermind for significant code contributions, testing, and being early adopters of Flashbots Protect.
Privacy notice: Flashbots Protect RPC does not track
user information (i.e. IP, location, etc.). No user information is stored or logged.