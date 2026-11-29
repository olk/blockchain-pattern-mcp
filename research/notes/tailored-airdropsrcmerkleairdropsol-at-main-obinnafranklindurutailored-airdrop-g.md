---
title: tailored-airdrop/src/MerkleAirdrop.sol at main · obinnafranklinduru/tailored-airdrop
  · GitHub
id: tailored-airdropsrcmerkleairdropsol-at-main-obinnafranklindurutailored-airdrop-g
tags:
- erc2771
created: '2026-10-24T10:35:35.586829Z'
source: https://github.com/obinnafranklinduru/tailored-airdrop/blob/main/src/MerkleAirdrop.sol
source_domain: github.com
fetched_at: '2026-10-24T10:35:35.585111Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

tailored-airdrop/src/MerkleAirdrop.sol at main · obinnafranklinduru/tailored-airdrop · GitHub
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
main
/
MerkleAirdrop.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
183 lines (161 loc) · 7.72 KB
main
/
MerkleAirdrop.sol
Copy path
Top
File metadata and controls
Code
Blame
183 lines (161 loc) · 7.72 KB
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
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161
162
163
164
165
166
167
168
169
170
171
172
173
174
175
176
177
178
179
180
181
182
183
// SPDX-License-Identifier: MIT
pragma solidity
^
0.8.24
;
import
{MerkleProof}
from
"
@openzeppelin/contracts/utils/cryptography/MerkleProof.sol
"
;
import
{BitMaps}
from
"
@openzeppelin/contracts/utils/structs/BitMaps.sol
"
;
import
{
ERC2771Context
}
from
"
@openzeppelin/contracts/metatx/ERC2771Context.sol
"
;
import
{ReentrancyGuard}
from
"
@openzeppelin/contracts/utils/ReentrancyGuard.sol
"
;
import
{Context}
from
"
@openzeppelin/contracts/utils/Context.sol
"
;
import
{
IERC20
}
from
"
@openzeppelin/contracts/token/ERC20/IERC20.sol
"
;
import
{
IERC721
}
from
"
@openzeppelin/contracts/token/ERC721/IERC721.sol
"
;
import
{IAirdrop}
from
"
./interfaces/IAirdrop.sol
"
;
/**
* @title MerkleAirdrop
* @author BinnaDev (Obinna Franklin Duru)
* @notice A modular, secure contract for airdrops verified by a Merkle tree.
* @dev This contract acts as a token vault. It holds the airdrop tokens
* and allows users to claim them by providing a valid Merkle proof.
* - It uses a bitmap for gas-efficient, indexed claim tracking.
* - It is `ERC2771Context` compatible for gasless claims.
* - The Merkle root is `immutable` for maximum trust.
*/
contract
MerkleAirdrop
is
IAirdrop
,
ERC2771Context
,
ReentrancyGuard
{
using
BitMaps
for
BitMaps.BitMap;
/**
* @notice The MerMonitor's root of the Merkle tree containing all allocations.
* @dev This is immutable, meaning it can only be set once at deployment.
* This is a critical security feature to build trust with users,
* as the rules of the airdrop can never change.
*/
bytes32
public
immutable
MERKLE_ROOT;
/**
* @notice The maximum allowed depth for a Merkle proof.
* @dev This is a security measure to prevent gas-griefing (DOS) attacks
* where an attacker might submit an excessively long (but valid) proof.
* 32 is a safe and generous default.
*/
uint256
public constant
MAX_PROOF_DEPTH
=
32
;
/**
* @notice The bitmap storage that tracks all claimed indices.
* @dev We use the `BitMaps` library (composition) rather than inheriting
* (inheritance) for better modularity and clarity.
*/
BitMaps.BitMap
internal
claimedBitmap;
/**
* @notice Initializes the contract with the airdrop's Merkle root
* and the trusted forwarder for gasless transactions.
* @param merkleRoot The `bytes32` root of the Merkle tree.
* @param trustedForwarder The address of the ERC-2771 trusted forwarder.
* Pass `address(0)` if gasless support is not needed.
*/
constructor
(
bytes32
merkleRoot
,
address
trustedForwarder
)
ERC2771Context
(trustedForwarder) {
MERKLE_ROOT
=
merkleRoot;
}
/**
* @notice Claims an airdrop allocation by providing a valid Merkle proof.
* @dev This function follows the Checks-Effects-Interactions pattern.
* It uses `_msgSender()` to support both direct calls and gasless claims.
* @param index The unique claim index for this user (from the Merkle tree data).
* @param claimant The address that is eligible for the claim.
* @param tokenContract The address of the ERC20 or ERC721 token.
* @param tokenId The ID of the token (for ERC721); must be 0 for ERC20.
* @param amount The amount of tokens (for ERC20); typically 1 for ERC721.
* @param proof The Merkle proof (`bytes32[]`) showing the leaf is in the tree.
*/
function
claim
(
uint256
index
,
address
claimant
,
address
tokenContract
,
uint256
tokenId
,
uint256
amount
,
bytes32
[]
calldata
proof
)
external
nonReentrant {
// --- CHECKS ---
// 1. Check if this index is already claimed (Bitmap check).
// This is the cheapest check and should come first.
if
(claimedBitmap.
get
(index)) {
revert
MerkleAirdrop_AlreadyClaimed
(index);
}
// 2. Check for proof length (Gas-griefing DOS protection).
if
(proof.
length
>
MAX_PROOF_DEPTH) {
revert
MerkleAirdrop_ProofTooLong
(proof.
length
, MAX_PROOF_DEPTH);
}
// 3. Check that the sender is the rightful claimant.
// We use `_msgSender()` to transparently support ERC-2771.
address
sender
=
_msgSender
();
if
(claimant
!=
sender) {
revert
MerkleAirdrop_NotClaimant
(claimant, sender);
}
// 4. Reconstruct the leaf on-chain.
// This is a critical security step. We NEVER trust the client
// to provide the leaf hash directly.
bytes32
leaf
=
_hashLeaf
(index, claimant, tokenContract, tokenId, amount);
// 5. Verify the proof (Most expensive check).
if
(
!
MerkleProof.
verify
(proof, MERKLE_ROOT, leaf)) {
revert
MerkleAirdrop_InvalidProof
();
}
// --- EFFECTS ---
// 6. Mark the index as claimed *before* the interaction.
// This satisfies the Checks-Effects-Interactions pattern and
// mitigates reentrancy risk.
claimedBitmap.
set
(index);
// --- INTERACTIONS ---
// 7. Dispatch the token.
_dispatchToken
(tokenContract, claimant, tokenId, amount);
// 8. Emit the standardized event.
emit
Claimed
(
"
Merkle
"
, index, claimant, tokenContract, tokenId, amount);
}
/**
* @notice Public view function to check if an index has been claimed.
* @param index The index to check.
* @return bool True if the index is claimed, false otherwise.
*/
function
isClaimed
(
uint256
index
)
public
view
returns
(
bool
) {
return
claimedBitmap.
get
(index);
}
/**
* @notice Internal function to hash the leaf data.
* @dev Must match the exact hashing scheme used in the off-chain
* generator script. We use a double-hash (H(H(data))) pattern
* with `abi.encode` for maximum security and standardization.
* `abi.encode` is safer than `abi.encodePacked` as it pads elements.
*/
function
_hashLeaf
(
uint256
index
,
address
claimant
,
address
tokenContract
,
uint256
tokenId
,
uint256
amount
)
internal
pure
returns
(
bytes32
)
{
// First hash: abi.encode() is safer than abi.encodePacked()
// as it pads all elements, preventing ambiguity.
bytes32
innerHash
=
keccak256
(
abi.encode
(index, claimant, tokenContract, tokenId, amount));
// Second hash: This is a standard pattern to ensure all leaves
// are a uniform hash-of-a-hash.
return
keccak256
(
abi.encode
(innerHash));
}
/**
* @notice Internal function to dispatch the tokens (ERC20 or ERC721).
* @dev Assumes this contract holds the full supply of airdrop tokens.
*/
function
_dispatchToken
(
address
tokenContract
,
address
to
,
uint256
tokenId
,
uint256
amount
)
internal
{
if
(tokenId
==
0
) {
// This is an ERC20 transfer.
if
(amount
==
0
)
revert
Airdrop_InvalidAllocation
();
bool
success
=
IERC20
(tokenContract).
transfer
(to, amount);
if
(
!
success)
revert
Airdrop_TransferFailed
();
}
else
{
// This is an ERC721 transfer.
// The `amount` parameter is ignored (implicitly 1).
// `safeTransferFrom` is used for security, and our `nonReentrant`
// guard on `claim()` protects against reentrancy attacks.
IERC721
(tokenContract).
safeTransferFrom
(
address
(
this
), to, tokenId);
}
}
/**
* @dev Overrides the `_msgSender()` from `ERC2771Context` to enable
* meta-transactions. This is the heart of our gasless support.
*
* Why do this? Because we're also inheriting from other contracts (ReentrancyGuard, IAirdrop) and Solidity requires you to explicitly choose which parent's `_msgSender()` to use when there's potential ambiguity.
*/
function
_msgSender
()
internal
view
override
(
ERC2771Context
)
returns
(
address
) {
return
ERC2771Context
.
_msgSender
();
}
}
You can’t perform that action at this time.