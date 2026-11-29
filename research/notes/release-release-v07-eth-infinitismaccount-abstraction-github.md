---
title: Release Release v0.7 · eth-infinitism/account-abstraction · GitHub
id: release-release-v07-eth-infinitismaccount-abstraction-github
tags:
- erc4337
created: '2026-10-24T10:04:46.601312Z'
source: https://github.com/eth-infinitism/account-abstraction/releases/tag/v0.7.0
source_domain: github.com
fetched_at: '2026-10-24T10:04:46.599930Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

Release Release v0.7 · eth-infinitism/account-abstraction · GitHub
Skip to content
You signed in with another tab or window.
Reload
to refresh your session.
You signed out in another tab or window.
Reload
to refresh your session.
You switched accounts on another tab or window.
Reload
to refresh your session.
Dismiss alert
Release v0.7
Compare
Choose a tag to compare
Sorry, something went wrong.
Filter
Loading
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
No results found
View all tags
drortirosh
released this
22 Feb 17:47
v0.7.0
`7af70c8`
This commit was created on GitHub.com and signed with GitHub’s
verified signature
.
GPG key ID:
B5690EEEBB952194
Verified
Learn about vigilant mode
.
ERC-4337 Version 0.7.0
EntryPoint 0.7 address
0x0000000071727De22E5E9d8BAf0edAc6f37da032
Contract changes:
Simulation functions removed from deployed EntryPoint
.
The simulation methods are meant for off-chain usage, and always revert on-chain. They’re meant to be used only by bundlers. Due to their limited usability, we moved them to a different contract and allowed bundlers to use different methods (e.g. state overrides parameter in eth_call) to simulate the transactions.
Added
`delegateAndRevert()`
helper in EntryPoint to accommodate nodes without state overrides in eth_call and eth_estimateGas
This allows validation and gas estimation on networks without “state overrides” parameter
Added ERC-165 "supportsInterface" to the EntryPoint.
Added a sample TokenPaymaster.
Added a 10% penalty charge for unused execution gas limit.
This change is meant to prevent apps from putting transactions with unnecessarily high gas limits, thereby causing the bundler to pack fewer operations into a bundle, losing potential gain. See a more detailed discussion
here
.
Removed paymaster’s second call to postOp.
The second call to paymaster’s postOp function was deprecated as it wasn’t necessary anymore, and now officially removed.
Now postOp() is called just once. If it reverts, the account’s callData also reverts, but the paymaster still pays for the cost of the execution.
Added validatePaymasterUserOp and postOp gas limits.
These gas limits help both the client to better estimate gas for the user operation, and prevent potential security issues.
Added “gasPrice” parameter to paymaster’s postOp
This parameter simplifies the work for a token paymaster, to calculate the charge in different currencies..
Separated offchain UserOperation and packed UserOperation onchain struct
.
To save calldata when calling without a paymaster and to accommodate the new gas limits added to the onchain struct, we decoupled onchain representation of a UserOperation from the offchain one, similar to the initial eth_sendTransaction rpc request and the eventual encoded transaction that’s put onchain.
This also aligns the structure of ERC-4337 and the future native EIP-7560
Removed deprecated DepositPaymaster.
Removed obsolete gnosis safe modules implementation as it was added
here
.
Added a new optional account contract api method
`executeUserOp()`
.
This addition allows the account to get the full user operation on execution, instead of the original execution, where the account is called directly with the user operation calldata, without having access to the UserOperation metadata during execution phase.
Minor bug fixes
EntryPoint better OOG revert handling in userOp execution.
Various small fixes in the sample contracts
Minor gas optimizations
ERC changes:
Separated validation rules into
its own separate doc
, instead of having a section in the EIP, clearly marking each validation rule <RULE_TYPE>-<RULE_NUMBER>.
where RULE_TYPE is one of:
OP - opcode rules
COD - code rules
STO - storage rules
SREP - staked entity reputation rules
UREP - unstaked entity reputation rules
EREP - entity-specific reputation rules
ALT - alternative mempools rules
Validation rules changes from 0.6.0:
OP-013 Banning unassigned opcodes to prevent future vulnerabilities via new opcodes.
OP-051 Allow calling
`EXTCODESIZE ISZERO`
to allow calling
`depositTo()`
.
OP-054 Forbidding calls to EntryPoint besides
`depositTo()`
.
STO-033 Allowing staked entity reading storage on non-entity contracts.
This relaxation simplifies and extends the usability of paymasters.
EREP-020 Staked factory is accountable for account breaking validation rules.
UREP-* Unstaked reputation rules.
These rules prevent unstaked paymasters from invalidating many user operations at once.
ALT-* Alt mempools/canonical mempool interactions rules.
OP-070 Transient storage rules.
Assets
2
Loading
Uh oh!
There was an error while loading.
Please reload this page
.
👍
3
dikobay, Emadalshamery, and hoangvu-bacoor reacted with thumbs up emoji
🎉
22
grabbytabby, Gooong, V00D00-child, arcticfloyd1984, jayden-sudo, arddluma, carlosfaria94, huaweigu, imqdee, MR-0xZayn, and 12 more reacted with hooray emoji
🚀
15
V00D00-child, arcticfloyd1984, arddluma, carlosfaria94, huaweigu, Aboudjem, iamgauravpant, TheDivic, 0xrubes, carlosfebres, and 5 more reacted with rocket emoji
All reactions
👍
3 reactions
🎉
22 reactions
🚀
15 reactions
25 people reacted
You can’t perform that action at this time.