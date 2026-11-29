---
title: openzeppelin-contracts/contracts/token/ERC721/extensions/ERC721Enumerable.sol
  at master · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractstokenerc721extensionserc721enumerablesol-at-maste
tags:
- erc721enumerable
created: '2026-10-24T10:09:11.519102Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC721/extensions/ERC721Enumerable.sol
source_domain: github.com
fetched_at: '2026-10-24T10:09:11.517953Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/token/ERC721/extensions/ERC721Enumerable.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
ERC721Enumerable.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
159 lines (132 loc) · 7.03 KB
master
/
ERC721Enumerable.sol
Copy path
Top
File metadata and controls
Code
Blame
159 lines (132 loc) · 7.03 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.6.0) (token/ERC721/extensions/ERC721Enumerable.sol)
pragma solidity
^
0.8.31
;
import
{
IERC165
}
from
"
../../../utils/introspection/ERC165.sol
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
import
{
IERC721Enumerable
}
from
"
./IERC721Enumerable.sol
"
;
/**
* @dev This implements an optional extension of {ERC721} defined in the ERC that adds enumerability
* of all the token ids in the contract as well as all token ids owned by each account.
*
* CAUTION: {ERC721} extensions that implement custom `balanceOf` logic, such as {ERC721Consecutive},
* interfere with enumerability and should not be used together with {ERC721Enumerable}.
*/
abstract
contract
ERC721Enumerable
is
ERC721
,
IERC721Enumerable
{
mapping
(
address
owner
=
>
mapping
(
uint256
index
=
>
uint256
))
private
_ownedTokens;
mapping
(
uint256
tokenId
=
>
uint256
)
private
_ownedTokensIndex;
uint256
[]
private
_allTokens;
mapping
(
uint256
tokenId
=
>
uint256
)
private
_allTokensIndex;
/**
* @dev An `owner`'s token query was out of bounds for `index`.
*
* NOTE: The owner being `address(0)` indicates a global out of bounds index.
*/
error
ERC721OutOfBoundsIndex
(
address
owner
,
uint256
index
);
/**
* @dev Batch mint is not allowed.
*/
error
ERC721EnumerableForbiddenBatchMint
();
/// @inheritdoc IERC165
function
supportsInterface
(
bytes4
interfaceId
)
public
view
virtual
override
(
IERC165
,
ERC721
)
returns
(
bool
) {
return
interfaceId
==
type
(
IERC721Enumerable
).interfaceId
||
super
.
supportsInterface
(interfaceId);
}
/// @inheritdoc IERC721Enumerable
function
tokenOfOwnerByIndex
(
address
owner
,
uint256
index
)
public
view
virtual
returns
(
uint256
) {
require
(index
<
balanceOf
(owner),
ERC721OutOfBoundsIndex
(owner, index));
return
_ownedTokens[owner][index];
}
/// @inheritdoc IERC721Enumerable
function
totalSupply
()
public
view
virtual
returns
(
uint256
) {
return
_allTokens.
length
;
}
/// @inheritdoc IERC721Enumerable
function
tokenByIndex
(
uint256
index
)
public
view
virtual
returns
(
uint256
) {
require
(index
<
totalSupply
(),
ERC721OutOfBoundsIndex
(
address
(
0
), index));
return
_allTokens[index];
}
/// @inheritdoc ERC721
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
if
(previousOwner
==
address
(
0
)) {
_addTokenToAllTokensEnumeration
(tokenId);
}
else
if
(previousOwner
!=
to) {
_removeTokenFromOwnerEnumeration
(previousOwner, tokenId);
}
if
(to
==
address
(
0
)) {
_removeTokenFromAllTokensEnumeration
(tokenId);
}
else
if
(previousOwner
!=
to) {
_addTokenToOwnerEnumeration
(to, tokenId);
}
return
previousOwner;
}
/**
* @dev Private function to add a token to this extension's ownership-tracking data structures.
* @param to address representing the new owner of the given token ID
* @param tokenId uint256 ID of the token to be added to the tokens list of the given address
*/
function
_addTokenToOwnerEnumeration
(
address
to
,
uint256
tokenId
)
private
{
uint256
length
=
balanceOf
(to)
-
1
;
_ownedTokens[to][length]
=
tokenId;
_ownedTokensIndex[tokenId]
=
length;
}
/**
* @dev Private function to add a token to this extension's token tracking data structures.
* @param tokenId uint256 ID of the token to be added to the tokens list
*/
function
_addTokenToAllTokensEnumeration
(
uint256
tokenId
)
private
{
_allTokensIndex[tokenId]
=
_allTokens.
length
;
_allTokens.
push
(tokenId);
}
/**
* @dev Private function to remove a token from this extension's ownership-tracking data structures. Note that
* while the token is not assigned a new owner, the `_ownedTokensIndex` mapping is _not_ updated: this allows for
* gas optimizations e.g. when performing a transfer operation (avoiding double writes).
* This has O(1) time complexity, but alters the order of the _ownedTokens array.
* @param from address representing the previous owner of the given token ID
* @param tokenId uint256 ID of the token to be removed from the tokens list of the given address
*/
function
_removeTokenFromOwnerEnumeration
(
address
from
,
uint256
tokenId
)
private
{
// To prevent a gap in from's tokens array, we store the last token in the index of the token to delete, and
// then delete the last slot (swap and pop).
uint256
lastTokenIndex
=
balanceOf
(from);
uint256
tokenIndex
=
_ownedTokensIndex[tokenId];
mapping
(
uint256
index
=
>
uint256
)
storage
_ownedTokensByOwner
=
_ownedTokens[from];
// When the token to delete is the last token, the swap operation is unnecessary
if
(tokenIndex
!=
lastTokenIndex) {
uint256
lastTokenId
=
_ownedTokensByOwner[lastTokenIndex];
_ownedTokensByOwner[tokenIndex]
=
lastTokenId;
// Move the last token to the slot of the to-delete token
_ownedTokensIndex[lastTokenId]
=
tokenIndex;
// Update the moved token's index
}
// This also deletes the contents at the last position of the array
delete
_ownedTokensIndex[tokenId];
delete
_ownedTokensByOwner[lastTokenIndex];
}
/**
* @dev Private function to remove a token from this extension's token tracking data structures.
* This has O(1) time complexity, but alters the order of the _allTokens array.
* @param tokenId uint256 ID of the token to be removed from the tokens list
*/
function
_removeTokenFromAllTokensEnumeration
(
uint256
tokenId
)
private
{
// To prevent a gap in the tokens array, we store the last token in the index of the token to delete, and
// then delete the last slot (swap and pop).
uint256
lastTokenIndex
=
_allTokens.
length
-
1
;
uint256
tokenIndex
=
_allTokensIndex[tokenId];
// When the token to delete is the last token, the swap operation is unnecessary. However, since this occurs so
// rarely (when the last minted token is burnt) that we still do the swap here to avoid the gas cost of adding
// an 'if' statement (like in _removeTokenFromOwnerEnumeration)
uint256
lastTokenId
=
_allTokens[lastTokenIndex];
_allTokens[tokenIndex]
=
lastTokenId;
// Move the last token to the slot of the to-delete token
_allTokensIndex[lastTokenId]
=
tokenIndex;
// Update the moved token's index
// This also deletes the contents at the last position of the array
delete
_allTokensIndex[tokenId];
_allTokens.
pop
();
}
/**
* See {ERC721-_increaseBalance}. We need to forbid batch minting because the enumeration
* extension does not support it.
*/
function
_increaseBalance
(
address
account
,
uint128
amount
)
internal
virtual
override
{
require
(amount
==
0
,
ERC721EnumerableForbiddenBatchMint
());
super
.
_increaseBalance
(account, amount);
}
}
You can’t perform that action at this time.