---
title: Opensea Operator Filter Registry (Retired Sept. 1, 2023) | Smart Contract Deployer
  | Bueno Docs
id: opensea-operator-filter-registry-retired-sept-1-2023-smart-contract-deployer-bue
tags:
- eip2981
created: '2026-10-24T09:56:22.768604Z'
source: https://docs.bueno.art/smart-contract-deployer/post-mint/opensea-operator-filter-registry-retired-sept.-1-2023
source_domain: docs.bueno.art
fetched_at: '2026-10-24T09:56:22.767357Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Opensea Operator Filter Registry (Retired Sept. 1, 2023) | Smart Contract Deployer | Bueno Docs
For the complete documentation index, see
llms.txt
. This page is also available as
Markdown
.
As of September 1, 2023, OpenSea has retired their Operator Filter Registry
and will no longer enforce royalties on newly deployed contracts.
If you registered with the Operator Filter Registry by August 31, 2023,
Opensea will continue to honor forced royalties settings
through the end of February, 2024.
How to check if your contract is subscribed:
Visit the
OperatorFilterRegistry contract on Etherscan
, and navigate to
Contract > Read Contract.
Scroll to "5. filtered operators."
Under "registrant," past your collection's contract address.
Select "query."
If you see a list of addresses, your contract is successfully subscribed to the Operator Filter Registry. If you see no addresses, you are not subscribed.
How to un-subscribe after deployment:
Visit the
OperatorFilterRegistry contract on Etherscan
, and navigate to
Contract > Write Contract.
Connect your deployer wallet to Web3.
Scroll to "7. unsubscribe."
For "registrant" field, paste your collection's contract address.
For "copyExistingEntries (bool)," write "false."
Click "Write." You'll have to sign with your wallet and pay a small gas fee to remove the subscription.
Note:
Now that the registry is retired, this action is
permanent.
Once you've unregistered,
you will not be able to re-register to apply forced royalties in Opensea again.
Previous
Removing Un-minted Tokens to Cap Total Supply
Next
Changing Base URI
Last updated
3 years ago
How to check if your contract is subscribed:
How to un-subscribe after deployment: