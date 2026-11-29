---
title: openzeppelin-contracts/contracts/access/Ownable.sol at master · OpenZeppelin/openzeppelin-contracts
  · GitHub
id: openzeppelin-contractscontractsaccessownablesol-at-master-openzeppelinopenzeppel
tags:
- ownable
created: '2026-10-24T10:55:29.115500Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/access/Ownable.sol
source_domain: github.com
fetched_at: '2026-10-24T10:55:29.114118Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/access/Ownable.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
Ownable.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
100 lines (87 loc) · 3.03 KB
master
/
Ownable.sol
Copy path
Top
File metadata and controls
Code
Blame
100 lines (87 loc) · 3.03 KB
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
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.0.0) (access/Ownable.sol)
pragma solidity
^
0.8.20
;
import
{Context}
from
"
../utils/Context.sol
"
;
/**
* @dev Contract module which provides a basic access control mechanism, where
* there is an account (an owner) that can be granted exclusive access to
* specific functions.
*
* The initial owner is set to the address provided by the deployer. This can
* later be changed with {transferOwnership}.
*
* This module is used through inheritance. It will make available the modifier
* `onlyOwner`, which can be applied to your functions to restrict their use to
* the owner.
*/
abstract
contract
Ownable
is
Context
{
address
private
_owner;
/**
* @dev The caller account is not authorized to perform an operation.
*/
error
OwnableUnauthorizedAccount
(
address
account
);
/**
* @dev The owner is not a valid owner account. (eg. `address(0)`)
*/
error
OwnableInvalidOwner
(
address
owner
);
event
OwnershipTransferred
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
* @dev Initializes the contract setting the address provided by the deployer as the initial owner.
*/
constructor
(
address
initialOwner
) {
if
(initialOwner
==
address
(
0
)) {
revert
OwnableInvalidOwner
(
address
(
0
));
}
_transferOwnership
(initialOwner);
}
/**
* @dev Throws if called by any account other than the owner.
*/
modifier
onlyOwner
() {
_checkOwner
();
_;
}
/**
* @dev Returns the address of the current owner.
*/
function
owner
()
public
view
virtual
returns
(
address
) {
return
_owner;
}
/**
* @dev Throws if the sender is not the owner.
*/
function
_checkOwner
()
internal
view
virtual
{
if
(
owner
()
!=
_msgSender
()) {
revert
OwnableUnauthorizedAccount
(
_msgSender
());
}
}
/**
* @dev Leaves the contract without owner. It will not be possible to call
* `onlyOwner` functions. Can only be called by the current owner.
*
* NOTE: Renouncing ownership will leave the contract without an owner,
* thereby disabling any functionality that is only available to the owner.
*/
function
renounceOwnership
()
public
virtual
onlyOwner {
_transferOwnership
(
address
(
0
));
}
/**
* @dev Transfers ownership of the contract to a new account (`newOwner`).
* Can only be called by the current owner.
*/
function
transferOwnership
(
address
newOwner
)
public
virtual
onlyOwner {
if
(newOwner
==
address
(
0
)) {
revert
OwnableInvalidOwner
(
address
(
0
));
}
_transferOwnership
(newOwner);
}
/**
* @dev Transfers ownership of the contract to a new account (`newOwner`).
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
{
address
oldOwner
=
_owner;
_owner
=
newOwner;
emit
OwnershipTransferred
(oldOwner, newOwner);
}
}
You can’t perform that action at this time.