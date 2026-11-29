---
title: Troubleshooting (v2) | Uniswap Developers
id: troubleshooting-v2-uniswap-developers
tags:
- rebase
created: '2026-10-24T11:12:42.232981Z'
source: https://developers.uniswap.org/docs/protocols/v2/guides/troubleshooting
source_domain: developers.uniswap.org
fetched_at: '2026-10-24T11:12:42.231897Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Troubleshooting (v2) | Uniswap Developers
LLMs.txt: agent-readable Markdown index of this site at /llms.txt
Copy Markdown
Open in...
This page documents
Uniswap v2
.
See
Uniswap v4
for the current version.
Troubleshooting (v2)
Diagnose common Uniswap v2 integration errors, including K, rebasing edge cases, and router transaction failures.
This page covers error codes and failure patterns frequently encountered while integrating with Uniswap v2.
UniswapV2: K
`K`
errors happen when a swap attempt leaves pair reserves below invariant expectations.
Fee On Transfer Tokens
Inclusive fee-on-transfer tokens
These tokens burn or divert part of each transfer, so the recipient receives less than the sender transfers.
Use router functions ending in
`SupportingFeeOnTransfer`
to validate output amounts on receipt.
Exclusive fee-on-transfer tokens
These tokens send an additional trailing transfer after the primary transfer.
Because the router cannot anticipate that trailing transfer, swaps may revert or leave pair state inconsistent.
Rebasing Tokens
Rebasing tokens can change balances independently of transfers, which can create reserve drift.
Negative rebasing tokens
Negative rebases can unbalance pool reserves and shift losses to the next transacting account.
Positive rebasing tokens
Positive rebases can create surplus balances that are not reflected in reserve accounting. Third parties may capture this surplus via
`skim()`
.
Notes on rebasing support
If you are designing rebasing tokens, account for integration behavior explicitly. Wrapper patterns such as
CHAI
can improve compatibility.
Router and Transaction Errors
UniswapV2: LOCKED
`LOCKED`
is the router reentrancy guard.
No Access To Archive Node
This is usually an environment issue with local fork tooling.
UniswapV2: TRANSFER_FAILED
The core contract could not transfer tokens to the recipient.
UniswapV2: EXPIRED
The transaction deadline elapsed before inclusion onchain.
Action Requires an Active Reserve
`VM Exception While Processing Transaction: Action Requires an Active Reserve`
Unable To Approve Transaction On The Front End
Some tokens block direct allowance increases. Setting allowance to zero first, then setting the target amount, usually resolves this.
For developer support, reach out to our team through the
Help Center
.
Building an Oracle
Deployments
On this page
UniswapV2: K
Fee On Transfer Tokens
Inclusive fee-on-transfer tokens
Exclusive fee-on-transfer tokens
Rebasing Tokens
Negative rebasing tokens
Positive rebasing tokens
Notes on rebasing support
Router and Transaction Errors
UniswapV2: LOCKED
No Access To Archive Node
UniswapV2: TRANSFER_FAILED
UniswapV2: EXPIRED
Action Requires an Active Reserve
Unable To Approve Transaction On The Front End
Feedback