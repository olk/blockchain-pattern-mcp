---
title: merkle-distributor/contracts/MerkleDistributor.sol at master · Uniswap/merkle-distributor
  · GitHub
id: merkle-distributorcontractsmerkledistributorsol-at-master-uniswapmerkle-distribu
tags:
- merkle
created: '2026-10-24T10:36:10.433768Z'
source: https://github.com/Uniswap/merkle-distributor/blob/master/contracts/MerkleDistributor.sol
source_domain: github.com
fetched_at: '2026-10-24T10:36:10.432399Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

merkle-distributor/contracts/MerkleDistributor.sol at master · Uniswap/merkle-distributor · GitHub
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
This repository was archived by the owner on Jul 7, 2026. It is now read-only.
Files
Expand file tree
master
/
MerkleDistributor.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
56 lines (44 loc) · 1.9 KB
master
/
MerkleDistributor.sol
Copy path
Top
File metadata and controls
Code
Blame
56 lines (44 loc) · 1.9 KB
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
// SPDX-License-Identifier: GPL-3.0-or-later
pragma solidity
=
0.8.17
;
import
{
IERC20
, SafeERC20}
from
"
@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol
"
;
import
{MerkleProof}
from
"
@openzeppelin/contracts/utils/cryptography/MerkleProof.sol
"
;
import
{IMerkleDistributor}
from
"
./interfaces/IMerkleDistributor.sol
"
;
error
AlreadyClaimed
();
error
InvalidProof
();
contract
MerkleDistributor
is
IMerkleDistributor
{
using
SafeERC20
for
IERC20
;
address
public
immutable
override
token;
bytes32
public
immutable
override
merkleRoot;
// This is a packed array of booleans.
mapping
(
uint256
=>
uint256
)
private
claimedBitMap;
constructor
(
address
token_
,
bytes32
merkleRoot_
) {
token
=
token_;
merkleRoot
=
merkleRoot_;
}
function
isClaimed
(
uint256
index
)
public
view
override
returns
(
bool
) {
uint256
claimedWordIndex
=
index
/
256
;
uint256
claimedBitIndex
=
index
%
256
;
uint256
claimedWord
=
claimedBitMap[claimedWordIndex];
uint256
mask
=
(
1
<<
claimedBitIndex);
return
claimedWord
&
mask
==
mask;
}
function
_setClaimed
(
uint256
index
)
private
{
uint256
claimedWordIndex
=
index
/
256
;
uint256
claimedBitIndex
=
index
%
256
;
claimedBitMap[claimedWordIndex]
=
claimedBitMap[claimedWordIndex]
|
(
1
<<
claimedBitIndex);
}
function
claim
(
uint256
index
,
address
account
,
uint256
amount
,
bytes32
[]
calldata
merkleProof
)
public
virtual
override
{
if
(
isClaimed
(index))
revert
AlreadyClaimed
();
// Verify the merkle proof.
bytes32
node
=
keccak256
(
abi.encodePacked
(index, account, amount));
if
(
!
MerkleProof.
verify
(merkleProof, merkleRoot, node))
revert
InvalidProof
();
// Mark it claimed and send the token.
_setClaimed
(index);
IERC20
(token).
safeTransfer
(account, amount);
emit
Claimed
(index, account, amount);
}
}
You can’t perform that action at this time.