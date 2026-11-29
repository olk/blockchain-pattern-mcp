---
title: Ethereum Transactions - Pending, Mined, Dropped & Replaced | Alchemy Docs
id: ethereum-transactions-pending-mined-dropped-replaced-alchemy-docs
tags:
- tx-status
created: '2026-10-24T11:35:03.763748Z'
source: https://www.alchemy.com/docs/ethereum-transactions-pending-mined-dropped-replaced
source_domain: www.alchemy.com
fetched_at: '2026-10-24T11:35:03.762888Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Ethereum Transactions - Pending, Mined, Dropped & Replaced | Alchemy Docs
For the complete documentation index, see
llms.txt
.
Skip to content
Copy page
Ethereum Transactions - Pending, Mined, Dropped & Replaced
Explanation for different transaction states on Ethereum and other blockchains and how to handle each state to ensure your transaction gets mined in time.
TL;DR:
Alchemy just released support for “Dropped & Replaced” transactions in the Mempool Watcher, a browser-based user interface that allows web3 developers to browse, filter, and track transactions that were sent to the blockchain and help you
debug pending transactions
. With “Dropped & Replaced” transactions, a new blockchain developer tool, it will be dramatically easier to understand when transactions fail, when they are replaced, and the current state of the mempool.
What is a Mempool?
A mempool, or memory pool, is a
collection of pending transactions waiting for validation from a node
before they are committed to a new block on the blockchain. Put simply, the mempool is a staging area for unconfirmed transactions in a node. Every blockchain node in the network has a mempool, and they all intercommunicate to share information about the latest pending transactions.
Mempools exist because only ~200 transactions can be confirmed per block, which are mined about once every 15 seconds.
As a result, pending transactions are broadcasted throughout the entire network of mempools with an associated gas price (i.e. the gas fees that the sender is willing to pay to complete their transaction). When a block is mined, the ~200 pending transactions with the highest gas prices are confirmed onto the blockchain by the node that mines the latest block.
If transactions fail to pass a series of validation checks or are submitted with too little gas, those transactions will eventually be dropped from the mempool.
What is a nonce?
A nonce is a 0-indexed number corresponding to the number of confirmed transactions sent by a particular address. That is, if an address has 0 confirmed transactions, it marks its first transaction with a nonce of 0, and the subsequent transaction it would like to send with a nonce of 1.
Every confirmed transaction by a particular sender address must have a unique nonce value. For example, if a sender submits two transactions with a nonce value of 1, only one can succeed.
Why do you need to set your nonce?
Nonces exist to protect against replay attacks.
For example, a transaction sending 20 coins from A to B can be replayed by B over and over to continually drain A’s balance if it didn’t have a nonce. Because transactions are submitted as hashed values, B could simply copy the hashed transaction published to the blockchain and re-run it over and over again.
However, if you set a unique nonce before creating the hashed transaction, it will prevent a replay attack, since every confirmed transaction must have a unique nonce value and subsequent identical transactions will fail.
It’s important for senders to set their nonce values correctly to ensure transactions have the opportunity to be confirmed because transactions that are submitted with an out-of-order or duplicate nonce value will be dropped from the mempool.
Nonces are also useful to guarantee ordering of transactions. For example, if a sender can submit 5 transactions with nonces from 0 - 4, they can expect that the transactions will be executed strictly in the order of their nonces.
Mempool transaction lifecycle states
Traditionally, mempool transactions fall into one of the following three buckets:
Pending Transactions
Transactions that have been submitted to the mempool and are waiting to be included in the next block mined by a miner.
Learn more about debugging pending transactions.
.
Mined Transactions
Transactions that have been selected and are included in the latest block by a miner. The results of these transactions are then broadcasted to the entire network. Mined transactions can have two statuses:
Success
These transactions are successfully executed and modify state on-chain. The
`status`
field for a successful transaction is
`0x1`
.
Failure/Execution Reverted
These transactions are not successfully executed but are still included in the block. This can occur if the execution process hits an error, runs out of gas, or encounters some other issue. The
`status`
field for a failed transaction is
`0x0`
.
To check whether a mined transaction was successful or failed you can call
eth_getTransactionReceipt
passing in your transaction hash. In the payload, you will find a
`status`
field which will be
`0x0`
for failed and
`0x1`
for success.
Dropped Transactions
Transactions that have failed to be confirmed. This could happen because the transaction failed certain validation tests, the nonce was incorrect, the submitted gas price was too low and it timed out, or a number of other errors. Dropped transactions return their assets and gas fees to the sender, as if the transaction never happened.
Need help troubleshooting dropped transactions? Watch our tutorial on
how to fix pending or stuck transactions
with Alchemy’s Mempool Watcher.
What are Dropped & Replaced transactions?
A new category has become a common feature request by developers. When a transaction is dropped, the sender will oftentimes send a replacement transaction with the same nonce value to “replace” that failed transaction.
If the second transaction is confirmed onto the blockchain (e.g. by sending a new transaction with the same nonce and a higher gas price), the “dropped” transaction will be moved into the new transaction status category known as “Dropped & Replaced”.
Similarly, if multiple transactions are simultaneously sent with the same nonce value, typically the transaction with a higher transaction fee will be selected for confirmation onto a block. The other transactions will fall into the “Dropped & Replaced” category.
This transaction status is useful for smart contract developers as it allows them to track which transactions have been successfully re-broadcasted to the blockchain network (“dropped and replaced”) and which dropped transactions still need to be re-broadcasted (“dropped”).
How to track Dropped & Replaced transactions
If you submit your transactions via
Alchemy
, we provide a convenient web3 developer tool to rapidly filter and explore transactions you’ve recently submitted: the Mempool Watcher.
Before the Mempool Watcher tool was released, developers would have to track transactions via Etherscan (which was often unreliable), or by manually querying their nodes to retrieve the current state of the mempool and parse the response for the relevant transaction status details.
Using the Mempool Watcher, web3 developers using Alchemy can now see all their transactions in a single UI, and filter them by mined, pending, dropped, and dropped & replaced transactions. Builders can also search transactions by these filters:
Date of submission
Sender address
Associated transaction hash
Web3 developers can also use the Alchemy Notify API (webhook alerts for transaction activity) to:
Send transaction status notifications with webhooks
How do I start using the Mempool Watcher?
Sign up for a free Alchemy account today
to access the Mempool Watcher, start tracking your dropped & replaced transactions, and access a host of other powerful blockchain developer tools! At our current pricing, you’ll be able to send 1.2 million transactions to the mempool each month on our free tier - the most generous in the web3 ecosystem.
Was this page helpful?
Yes
No