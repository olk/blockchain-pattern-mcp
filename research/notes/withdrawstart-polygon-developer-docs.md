---
title: withdrawStart - Polygon Developer Docs
id: withdrawstart-polygon-developer-docs
tags:
- lock-mint
created: '2026-10-24T10:34:45.779400Z'
source: https://docs.polygon.technology/tools/matic-js/pos/erc20/withdraw-start
source_domain: docs.polygon.technology
fetched_at: '2026-10-24T10:34:45.778759Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

withdrawStart - Polygon Developer Docs
Documentation Index
Fetch the complete documentation index at:
/llms.txt
Use this file to discover all available pages before exploring further.
Skip to main content
The
`withdrawStart`
method can be used to initiate the withdraw process which will burn the specified amount on polygon chain.
```
const erc20Token = posClient.erc20(<child token address>);

// start withdraw process for 100 amount
const result = await erc20Token.withdrawStart(100);

const txHash = await result.getTransactionHash();

const txReceipt = await result.getReceipt();
```
The received transaction hash will be used to exit the withdraw process. So we recommend to store it.
Was this page helpful?
Yes
No