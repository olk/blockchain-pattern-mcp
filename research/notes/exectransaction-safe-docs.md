---
title: execTransaction – Safe Docs
id: exectransaction-safe-docs
tags:
- multisig
created: '2026-10-24T10:43:36.355489Z'
source: https://docs.safe.global/reference-smart-account/transactions/execTransaction
source_domain: docs.safe.global
fetched_at: '2026-10-24T10:43:36.354590Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

execTransaction – Safe Docs
Smart Account Reference
Transactions
execTransaction
`execTransaction`
Executes a Safe transaction to
`to`
with
`value`
(native currency) and pays
`gasPrice`
*
`gasLimit`
in
`gasToken`
token to
`refundReceiver`
.
⚠️
The fees are always transferred, even if the user transaction fails. This
method doesn't perform any sanity check of the transaction, such as if the
contract at
`to`
address has code or not. It is the responsibility of the
caller to perform such checks.
Usage
example.sol
`_31interface ISafe {_31    function execTransaction(_31        address to,_31        uint256 value,_31        bytes data,_31        Enum.Operation operation,_31        uint256 safeTxGas,_31        uint256 baseGas,_31        uint256 gasPrice,_31        address gasToken,_31        address payable refundReceiver,_31        bytes signatures_31    ) external payable returns (bool success);_31}_31_31contract Example {_31    function example() ... {_31        (ISafe safe).execTransaction(_31            0x...,_31            0,_31            "0x...",_31            Enum.Operation.Call,_31            0,_31            0,_31            0,_31            0x...,_31            0x...,_31            "0x..."_31        );_31    }_31}`
Returns
Type:
`bool`
Boolean indicating transaction's success.
Parameters
`to`
Type:
`address`
Destination address of Safe transaction.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`value`
Type:
`uint256`
Native token value of Safe transaction.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`data`
Type:
`bytes`
Data payload of Safe transaction.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`operation`
Type:
`Enum.Operation`
Operation type of Safe transaction.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`safeTxGas`
Type:
`uint256`
Gas that should be used for the Safe transaction.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`baseGas`
Type:
`uint256`
Gas costs that are independent of the transaction execution (for example, the base transaction fee, signature check, and refund payment).
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`gasPrice`
Type:
`uint256`
Gas price that should be used for the payment calculation.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`gasToken`
Type:
`address`
Token address (or
`0x`
if native token) that is used for the payment.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`refundReceiver`
Type:
`address payable`
Address of receiver of gas payment (or
`0`
if
`tx.origin`
).
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
`signatures`
Type:
`bytes`
Signature data that should be verified. Can be packed ECDSA signature
`((bytes32 r)(bytes32 s)(uint8 v))`
, contract signature (
EIP-1271
), or approved hash.
`_12(ISafe safe).execTransaction(_12    0x...,_12    0,_12    "0x...",_12    Enum.Operation.Call,_12    0,_12    0,_12    0,_12    0x...,_12    0x...,_12    "0x..."_12);`
Events
`ExecutionSuccess`
`_10event ExecutionSuccess(bytes32 txHash, uint256 payment);`
Emitted when a transaction is executed successfully.
`ExecutionFailure`
`_10event ExecutionFailure(bytes32 txHash, uint256 payment);`
Emitted when a transaction fails.
encodeTransactionData
getTransactionHash
Was this page helpful?
Report issue