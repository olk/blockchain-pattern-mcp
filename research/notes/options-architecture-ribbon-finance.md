---
title: Options Architecture | Ribbon Finance
id: options-architecture-ribbon-finance
tags:
- options-vault
created: '2026-10-24T10:51:44.311791Z'
source: https://docs.ribbon.finance/theta-vault/theta-vault/options-architecture
source_domain: docs.ribbon.finance
fetched_at: '2026-10-24T10:51:44.310854Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Options Architecture | Ribbon Finance
For the complete documentation index, see
llms.txt
. This page is also available as
Markdown
.
Theta Vaults in its present design relies on
Opyn
oTokens. oTokens are ERC20 token representations of an options contract, where each of them have a strike price and expiry. Owning oTokens is functionally equivalent to owning an options contract. This gives the oToken holder the right to redeem some amount of the underlying asset if the strike price is hit.
In order to run an options-writing strategy, the Vault needs to be able to mint and short oTokens. The Vault uses the users’ deposited funds to lock collateral into Opyn + mint oTokens, then sells them for a premium. The Vault’s collateral will be locked until the expiry of the oToken. This collateral is used to pay off oToken holders in the case that the options expire in the money.
Opyn options are
cash settled
, so if the options expire ITM, there is no transfer of the underlying: the difference between the strike and the market price at expiry will be compensated by liquidating part of the deposits.
Also, Opyn options self exercise at expiry if ITM. In these docs you'll find more details about
settlement
and
redeeming
.
Previous
Strike Selection and Expiry
Next
Options Settlement
Last updated
4 years ago
Was this helpful?
Was this helpful?