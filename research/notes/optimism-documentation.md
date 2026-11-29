---
title: Optimism Documentation
id: optimism-documentation
tags:
- optimistic-bridge
created: '2026-10-24T10:49:22.830372Z'
source: https://docs.optimism.io/op-stack/bridging/withdrawal-flow
source_domain: docs.optimism.io
fetched_at: '2026-10-24T10:49:22.828978Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Optimism Documentation
Documentation Index
Fetch the complete documentation index at:
/llms.txt
Use this file to discover all available pages before exploring further.
Skip to main content
Learn the OP Stack — stop 10 of 14.
You know how transactions enter L2 from L1. This page adds the return
direction: the initiate, prove, and finalize steps a withdrawal takes
back to L1. When you’re done, continue to
Submitting transactions from L1
.
In Optimism terminology, a
withdrawal
is a transaction sent from L2 (OP Mainnet, OP Sepolia etc.) to L1 (Ethereum mainnet, Sepolia, etc.).
Withdrawals require the user to submit three transactions:
Withdrawal initiating transaction
, which the user submits on L2.
Withdrawal proving transaction
, which the user submits on L1 to prove that the withdrawal is legitimate (based on a Merkle-Patricia trie root that commits to the state of the
`L2ToL1MessagePasser`
’s storage on L2)
Withdrawal finalizing transaction
, which the user submits on L1 after the fault challenge period has passed, to actually run the transaction on L1.
The three transactions are separated by waiting, not by work. Step 2 cannot
happen until a proposal covering the withdrawal’s block reaches L1. Step 3 then
waits on three independent conditions, not one: the proof must post-date the
game’s creation, the proof must itself have aged past the proof maturity delay
measured from your own proving transaction, and the game must have resolved in
the proposal’s favor and cleared the dispute game finality delay. Proving late
against an already-resolved game does not let you finalize immediately; the
proof maturity delay still runs from your prove transaction.
You can read the full
withdrawal specifications here
.
You can see an example of how to implement this process
in the bridging tutorials
.
​
Withdrawal initiating transaction
On L2, a user, either an externally owned account (EOA) directly or a contract acting on behalf of an EOA, calls the
`sendMessage`
function of the
`L2CrossDomainMessenger`
contract.
This function accepts three parameters:
`_target`
, target address on L1.
`_message`
, the L1 transaction’s calldata, formatted as per the
ABI
of the target address.
`_minGasLimit`
, The minimum amount of gas that the withdrawal finalizing transaction can provide to the withdrawal transaction. This is enforced by the
`SafeCall`
library, and if the minimum amount of gas cannot be met at the time of the external call from the
`OptimismPortal`
->
`L1CrossDomainMessenger`
, the finalization transaction will revert to allow for re-attempting with a higher gas limit. In order to account for the gas consumed in the
`L1CrossDomainMessenger.relayMessage`
function’s execution, extra gas will be added on top of the
`_minGasLimit`
value by the
`CrossDomainMessenger.baseGas`
function when
`sendMessage`
is called on L2.
`sendMessage`
is a generic function that is used in both cross domain messengers. It calls
`_sendMessage`
, which is specific to
`L2CrossDomainMessenger`
.
`_sendMessage`
calls
`initiateWithdrawal`
on
`L2ToL1MessagePasser`
. This function calculates the hash of the raw withdrawal fields. It then marks that hash as a sent message in
`sentMessages`
and emits the fields with the hash in a
`MessagePassed`
event.
The raw withdrawal fields are:
`nonce`
- A single use value to prevent two otherwise identical withdrawals from hashing to the same value
`sender`
- The L2 address that initiated the transfer, typically
`L2CrossDomainMessenger`
`target`
- The L1 target address
`value`
- The amount of WEI transferred by this transaction
`gasLimit`
- Gas limit for the transaction, the system guarantees that at least this amount of gas will be available to the transaction on L1. Note that if the gas limit is not enough, or if the L1 finalizing transaction does not have enough gas to provide that gas limit, the finalizing transaction returns a failure, it does not revert.
`data`
- The calldata for the withdrawal transaction
When
`op-proposer`
proposes a new
`output`
, the output proposal includes the
output root
, provided as part of the block by
`op-node`
.
This new output root commits to the state of the
`sentMessages`
mapping in the
`L2ToL1MessagePasser`
contract’s storage on L2, and it can be used to prove the presence of a pending withdrawal within it.
​
Withdrawal proving transaction
Once an output root that includes the
`MessagePassed`
event is published to L1, the next step is to prove that the message hash really is in L2. Typically this is done by viem.
​
Offchain processing
A user calls viem’s
`proveWithdrawal()`
function with the withdrawal transaction receipt. This function internally handles the preparation of the proving transaction parameters.
To get the withdrawal details from the L2 transaction, viem uses the
`getWithdrawals()`
function which extracts the raw withdrawal fields from the
`MessagePassed`
event in the transaction receipt.
To get the proof, viem uses the withdrawal proving functionality to generate the necessary Merkle proof.
Finally, viem calls
`OptimismPortal.proveWithdrawalTransaction()`
on L1.
​
Onchain processing
`OptimismPortal.proveWithdrawalTransaction()`
runs a few sanity checks. Then it verifies that in
`L2ToL1MessagePasser.sentMessages`
on L2 the hash for the withdrawal is turned on, using a Merkle proof against the output root claimed by a fault dispute game. If everything checks out, it writes the dispute game and the timestamp of the proof in
`provenWithdrawals`
and emits an event. A withdrawal can be proven more than once (for example, against a different dispute game if the original game turns out to be invalid), and re-proving resets the proof timer.
The next step is to wait the fault challenge period (7 days on mainnet, shorter on test networks), to ensure that the L2 output root used in the proof is legitimate, and that the proof itself is legitimate and not a hack.
​
Withdrawal finalizing transaction
Finally, once the fault challenge period passes, the withdrawal can be finalized and executed on L1.
To do so, a user, either an externally owned account (EOA) directly or a contract acting on behalf of an EOA, calls the
`finalizeWithdrawalTransaction`
function of the
`OptimismPortal`
contract.
​
Expected internal reverts in withdrawal transactions
During the withdrawal process, users may observe internal reverts when viewing the transaction on
Etherscan
. This is a common point of confusion but is expected behavior.
These internal reverts often show up in yellow on the Etherscan UI and may cause concern that something went wrong with the transaction. However, these reverts occur due to the non-standard proxy used in Optimism, specifically the
Chugsplash Proxy
. The Chugsplash Proxy sometimes triggers internal calls that revert as part of the designed flow of the withdrawal process.
​
Why do these reverts happen?
The Chugsplash Proxy operates differently than standard proxies. During a withdrawal transaction, it may trigger internal contract calls that result in reverts, but these reverts do not indicate that the withdrawal has failed. Instead, they are part of the internal logic of the system and are expected in certain scenarios.
​
Key takeaways:
Internal Reverts Are Expected
: These reverts are part of the normal operation of the Chugsplash Proxy during withdrawal transactions and do not represent an error.
No Cause for Concern
: Although Etherscan highlights these reverts, they do not affect the final success of the transaction.
User Assurance
: If you encounter these reverts during a withdrawal transaction, rest assured that the withdrawal will still finalize as expected.
​
Offchain processing
A user calls viem’s
`finalizeWithdrawal()`
function with the withdrawal transaction receipt.
This function internally handles the preparation of the finalization transaction parameters.
To get the withdrawal details from the L2 transaction, viem uses the
`getWithdrawals()`
function which extracts the raw withdrawal fields from the
`MessagePassed`
event in the transaction receipt.
Finally, viem calls
`OptimismPortal.finalizeWithdrawalTransaction()`
on L1.
​
Onchain processing
`OptimismPortal.finalizeWithdrawalTransaction()`
runs several checks. The interesting ones are:
Verify that the withdrawal has already been proven
.
Verify that the proof was submitted long enough ago that the proof maturity delay has already passed
.
Verify that the dispute game the withdrawal was proven against resolved in favor of the proposed output root, and that its claim has not since been invalidated
.
Verify that the withdrawal has not been finalized before to prevent replay attacks
.
If any of these checks fail, the transaction reverts.
Mark the withdrawal as finalized in
`finalizedWithdrawals`
.
Run the actual withdrawal transaction (call the
`target`
contract with the calldata in
`data`
).
Emit a
`WithdrawalFinalized`
event.
Was this page helpful?
Yes
No
Assistant
Responses are generated using AI and may contain mistakes.