---
title: openzeppelin-contracts/contracts/proxy/Clones.sol at v4.7.3 · OpenZeppelin/openzeppelin-contracts
  · GitHub
id: openzeppelin-contractscontractsproxyclonessol-at-v473-openzeppelinopenzeppelin-c
tags:
- smart-contract
created: '2026-10-24T11:19:13.179278Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/v4.7.3/contracts/proxy/Clones.sol
source_domain: github.com
fetched_at: '2026-10-24T11:19:13.177842Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/proxy/Clones.sol at v4.7.3 · OpenZeppelin/openzeppelin-contracts · GitHub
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
v4.7.3
/
Clones.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
87 lines (82 loc) · 3.62 KB
v4.7.3
/
Clones.sol
Copy path
Top
File metadata and controls
Code
Blame
87 lines (82 loc) · 3.62 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v4.7.0) (proxy/Clones.sol)
pragma solidity
^
0.8.0
;
/**
* @dev https://eips.ethereum.org/EIPS/eip-1167[EIP 1167] is a standard for
* deploying minimal proxy contracts, also known as "clones".
*
* > To simply and cheaply clone contract functionality in an immutable way, this standard specifies
* > a minimal bytecode implementation that delegates all calls to a known, fixed address.
*
* The library includes functions to deploy a proxy using either `create` (traditional deployment) or `create2`
* (salted deterministic deployment). It also includes functions to predict the addresses of clones deployed using the
* deterministic method.
*
* _Available since v3.4._
*/
library
Clones
{
/**
* @dev Deploys and returns the address of a clone that mimics the behaviour of `implementation`.
*
* This function uses the create opcode, which should never revert.
*/
function
clone
(
address
implementation
)
internal
returns
(
address
instance
) {
/// @solidity memory-safe-assembly
assembly
{
let
ptr
:=
mload
(
0x40
)
mstore
(ptr,
0x3d602d80600a3d3981f3363d3d373d3d3d363d73000000000000000000000000
)
mstore
(
add
(ptr,
0x14
),
shl
(
0x60
, implementation))
mstore
(
add
(ptr,
0x28
),
0x5af43d82803e903d91602b57fd5bf30000000000000000000000000000000000
)
instance
:=
create
(
0
, ptr,
0x37
)
}
require
(instance
!=
address
(
0
),
"
ERC1167: create failed
"
);
}
/**
* @dev Deploys and returns the address of a clone that mimics the behaviour of `implementation`.
*
* This function uses the create2 opcode and a `salt` to deterministically deploy
* the clone. Using the same `implementation` and `salt` multiple time will revert, since
* the clones cannot be deployed twice at the same address.
*/
function
cloneDeterministic
(
address
implementation
,
bytes32
salt
)
internal
returns
(
address
instance
) {
/// @solidity memory-safe-assembly
assembly
{
let
ptr
:=
mload
(
0x40
)
mstore
(ptr,
0x3d602d80600a3d3981f3363d3d373d3d3d363d73000000000000000000000000
)
mstore
(
add
(ptr,
0x14
),
shl
(
0x60
, implementation))
mstore
(
add
(ptr,
0x28
),
0x5af43d82803e903d91602b57fd5bf30000000000000000000000000000000000
)
instance
:=
create2
(
0
, ptr,
0x37
, salt)
}
require
(instance
!=
address
(
0
),
"
ERC1167: create2 failed
"
);
}
/**
* @dev Computes the address of a clone deployed using {Clones-cloneDeterministic}.
*/
function
predictDeterministicAddress
(
address
implementation
,
bytes32
salt
,
address
deployer
)
internal
pure
returns
(
address
predicted
) {
/// @solidity memory-safe-assembly
assembly
{
let
ptr
:=
mload
(
0x40
)
mstore
(ptr,
0x3d602d80600a3d3981f3363d3d373d3d3d363d73000000000000000000000000
)
mstore
(
add
(ptr,
0x14
),
shl
(
0x60
, implementation))
mstore
(
add
(ptr,
0x28
),
0x5af43d82803e903d91602b57fd5bf3ff00000000000000000000000000000000
)
mstore
(
add
(ptr,
0x38
),
shl
(
0x60
, deployer))
mstore
(
add
(ptr,
0x4c
), salt)
mstore
(
add
(ptr,
0x6c
),
keccak256
(ptr,
0x37
))
predicted
:=
keccak256
(
add
(ptr,
0x37
),
0x55
)
}
}
/**
* @dev Computes the address of a clone deployed using {Clones-cloneDeterministic}.
*/
function
predictDeterministicAddress
(
address
implementation
,
bytes32
salt
)
internal
view
returns
(
address
predicted
)
{
return
predictDeterministicAddress
(implementation, salt,
address
(
this
));
}
}
You can’t perform that action at this time.