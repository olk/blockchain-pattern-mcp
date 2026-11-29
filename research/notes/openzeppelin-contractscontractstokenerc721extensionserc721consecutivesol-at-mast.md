---
title: openzeppelin-contracts/contracts/token/ERC721/extensions/ERC721Consecutive.sol
  at master · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractstokenerc721extensionserc721consecutivesol-at-mast
tags:
- semifungible
created: '2026-10-24T11:15:55.356829Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC721/extensions/ERC721Consecutive.sol
source_domain: github.com
fetched_at: '2026-10-24T11:15:55.355630Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/token/ERC721/extensions/ERC721Consecutive.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
ERC721Consecutive.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
168 lines (143 loc) · 7.11 KB
master
/
ERC721Consecutive.sol
Copy path
Top
File metadata and controls
Code
Blame
168 lines (143 loc) · 7.11 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.7.0) (token/ERC721/extensions/ERC721Consecutive.sol)
pragma solidity
^
0.8.31
;
import
{
IERC2309
}
from
"
../../../interfaces/IERC2309.sol
"
;
import
{BitMaps}
from
"
../../../utils/structs/BitMaps.sol
"
;
import
{Checkpoints}
from
"
../../../utils/structs/Checkpoints.sol
"
;
import
{
ERC721
}
from
"
../ERC721.sol
"
;
/**
* @dev Implementation of the ERC-2309 "Consecutive Transfer Extension" as defined in
* https://eips.ethereum.org/EIPS/eip-2309[ERC-2309].
*
* This extension allows the minting of large batches of tokens, during contract construction only. For upgradeable
* contracts this implies that batch minting is only available during proxy deployment, and not in subsequent upgrades.
* These batches are limited to 5000 tokens at a time by default to accommodate off-chain indexers.
*
* Using this extension removes the ability to mint single tokens during contract construction. This ability is
* regained after construction. During construction, only batch minting is allowed.
*
* IMPORTANT: This extension does not call the {_update} function for tokens minted in batch. Any logic added to this
* function through overrides will not be triggered when tokens are minted in batch. You may want to also override
* {_increaseBalance} or {_mintConsecutive} to account for these mints.
*
* IMPORTANT: When overriding {_mintConsecutive}, be careful about call ordering. {ownerOf} may return invalid
* values during the {_mintConsecutive} execution if the super call is not called first. To be safe, execute the
* super call before your custom logic.
*/
abstract
contract
ERC721Consecutive
is
IERC2309
,
ERC721
{
using
BitMaps
for
BitMaps.BitMap;
using
Checkpoints
for
Checkpoints.Trace160;
Checkpoints.Trace160
private
_sequentialOwnership;
BitMaps.BitMap
private
_sequentialBurn;
/**
* @dev Batch mint is restricted to the constructor.
* Any batch mint not emitting the {IERC721-Transfer} event outside of the constructor
* is non ERC-721 compliant.
*/
error
ERC721ForbiddenBatchMint
();
/**
* @dev Exceeds the max amount of mints per batch.
*/
error
ERC721ExceededMaxBatchMint
(
uint256
batchSize
,
uint256
maxBatch
);
/**
* @dev Individual minting is not allowed.
*/
error
ERC721ForbiddenMint
();
/**
* @dev Batch burn is not supported.
*/
error
ERC721ForbiddenBatchBurn
();
/**
* @dev Maximum size of a batch of consecutive tokens. This is designed to limit stress on off-chain indexing
* services that have to record one entry per token, and have protections against "unreasonably large" batches of
* tokens.
*
* NOTE: Overriding the default value of 5000 will not cause on-chain issues, but may result in the asset not being
* correctly supported by off-chain indexing services (including marketplaces).
*/
function
_maxBatchSize
()
internal
view
virtual
returns
(
uint96
) {
return
5000
;
}
/**
* @dev See {ERC721-_ownerOf}. Override that checks the sequential ownership structure for tokens that have
* been minted as part of a batch, and not yet transferred.
*/
function
_ownerOf
(
uint256
tokenId
)
internal
view
virtual
override
returns
(
address
) {
address
owner
=
super
.
_ownerOf
(tokenId);
// If token is owned by the core, or beyond consecutive range, return base value
if
(owner
!=
address
(
0
)
||
tokenId
>
type
(
uint96
).max
||
tokenId
<
_firstConsecutiveId
()) {
return
owner;
}
// Otherwise, check the token was not burned, and fetch ownership from the anchors
// Note: no need for safe cast, we know that tokenId <= type(uint96).max
return
_sequentialBurn.
get
(tokenId)
?
address
(
0
)
:
address
(_sequentialOwnership.
lowerLookup
(
uint96
(tokenId)));
}
/**
* @dev Mint a batch of tokens of length `batchSize` for `to`. Returns the token id of the first token minted in the
* batch; if `batchSize` is 0, returns the next token id to be minted consecutively.
*
* Requirements:
*
* - `batchSize` must not be greater than {_maxBatchSize}.
* - The function is called in the constructor of the contract (directly or indirectly).
*
* CAUTION: Does not emit a `Transfer` event. This is ERC-721 compliant as long as it is done inside of the
* constructor, which is enforced by this function.
*
* CAUTION: Does not invoke `onERC721Received` on the receiver.
*
* Emits a {IERC2309-ConsecutiveTransfer} event.
*/
function
_mintConsecutive
(
address
to
,
uint96
batchSize
)
internal
virtual
returns
(
uint96
) {
uint96
next
=
_nextConsecutiveId
();
// minting a batch of size 0 is a no-op
if
(batchSize
>
0
) {
require
(
address
(
this
).code.
length
==
0
,
ERC721ForbiddenBatchMint
());
require
(to
!=
address
(
0
),
ERC721InvalidReceiver
(
address
(
0
)));
uint256
maxBatchSize
=
_maxBatchSize
();
require
(batchSize
<=
maxBatchSize,
ERC721ExceededMaxBatchMint
(batchSize, maxBatchSize));
// push an ownership checkpoint & emit event
uint96
last
=
next
+
batchSize
-
1
;
_sequentialOwnership.
push
(last,
uint160
(to));
// The invariant required by this function is preserved because the new sequentialOwnership checkpoint
// is attributing ownership of `batchSize` new tokens to account `to`.
_increaseBalance
(to, batchSize);
emit
ConsecutiveTransfer
(next, last,
address
(
0
), to);
}
return
next;
}
/**
* @dev See {ERC721-_update}. Override version that restricts normal minting to after construction.
*
* WARNING: Using {ERC721Consecutive} prevents minting during construction in favor of {_mintConsecutive}.
* After construction, {_mintConsecutive} is no longer available and minting through {_update} becomes available.
*/
function
_update
(
address
to
,
uint256
tokenId
,
address
auth
)
internal
virtual
override
returns
(
address
) {
address
previousOwner
=
super
.
_update
(to, tokenId, auth);
// only mint after construction
require
(previousOwner
!=
address
(
0
)
||
address
(
this
).code.
length
>
0
,
ERC721ForbiddenMint
());
// record burn
if
(
to
==
address
(
0
)
&&
// if we burn
tokenId
<
_nextConsecutiveId
()
&&
// and the tokenId was minted in a batch
!
_sequentialBurn.
get
(tokenId)
// and the token was never marked as burnt
) {
_sequentialBurn.
set
(tokenId);
}
return
previousOwner;
}
/**
* @dev Used to offset the first token id in `_nextConsecutiveId`
*/
function
_firstConsecutiveId
()
internal
view
virtual
returns
(
uint96
) {
return
0
;
}
/**
* @dev Returns the next tokenId to mint using {_mintConsecutive}. It will return {_firstConsecutiveId}
* if no consecutive tokenId has been minted before.
*/
function
_nextConsecutiveId
()
private
view
returns
(
uint96
) {
(
bool
exists
,
uint96
latestId
, )
=
_sequentialOwnership.
latestCheckpoint
();
return
exists
?
latestId
+
1
:
_firstConsecutiveId
();
}
}
You can’t perform that action at this time.