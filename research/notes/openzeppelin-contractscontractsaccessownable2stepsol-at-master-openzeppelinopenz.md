---
title: openzeppelin-contracts/contracts/access/Ownable2Step.sol at master · OpenZeppelin/openzeppelin-contracts
  · GitHub
id: openzeppelin-contractscontractsaccessownable2stepsol-at-master-openzeppelinopenz
tags:
- ownable
created: '2026-10-24T10:55:33.249516Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/access/Ownable2Step.sol
source_domain: github.com
fetched_at: '2026-10-24T10:55:33.248128Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/access/Ownable2Step.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
Files
Expand file tree
master
/
Ownable2Step.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
67 lines (59 loc) · 2.42 KB
master
/
Ownable2Step.sol
Copy path
Top
File metadata and controls
Code
Blame
67 lines (59 loc) · 2.42 KB
Raw
Copy raw file
Download raw file
Open symbols panel
Edit and raw actions
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.1.0) (access/Ownable2Step.sol)
pragma solidity
^
0.8.20
;
import
{Ownable}
from
"
./Ownable.sol
"
;
/**
* @dev Contract module which provides access control mechanism, where
* there is an account (an owner) that can be granted exclusive access to
* specific functions.
*
* This extension of the {Ownable} contract includes a two-step mechanism to transfer
* ownership, where the new owner must call {acceptOwnership} in order to replace the
* old one. This can help prevent common mistakes, such as transfers of ownership to
* incorrect accounts, or to contracts that are unable to interact with the
* permission system.
*
* The initial owner is specified at deployment time in the constructor for `Ownable`. This
* can later be changed with {transferOwnership} and {acceptOwnership}.
*
* This module is used through inheritance. It will make available all functions
* from parent (Ownable).
*/
abstract
contract
Ownable2Step
is
Ownable
{
address
private
_pendingOwner;
event
OwnershipTransferStarted
(
address
indexed
previousOwner
,
address
indexed
newOwner
);
/**
* @dev Returns the address of the pending owner.
*/
function
pendingOwner
()
public
view
virtual
returns
(
address
) {
return
_pendingOwner;
}
/**
* @dev Starts the ownership transfer of the contract to a new account. Replaces the pending transfer if there is one.
* Can only be called by the current owner.
*
* Setting `newOwner` to the zero address is allowed; this can be used to cancel an initiated ownership transfer.
*/
function
transferOwnership
(
address
newOwner
)
public
virtual
override
onlyOwner {
_pendingOwner
=
newOwner;
emit
OwnershipTransferStarted
(
owner
(), newOwner);
}
/**
* @dev Transfers ownership of the contract to a new account (`newOwner`) and deletes any pending owner.
* Internal function without access restriction.
*/
function
_transferOwnership
(
address
newOwner
)
internal
virtual
override
{
delete
_pendingOwner;
super
.
_transferOwnership
(newOwner);
}
/**
* @dev The new owner accepts the ownership transfer.
*/
function
acceptOwnership
()
public
virtual
{
address
sender
=
_msgSender
();
if
(
pendingOwner
()
!=
sender) {
revert
OwnableUnauthorizedAccount
(sender);
}
_transferOwnership
(sender);
}
}
You can’t perform that action at this time.