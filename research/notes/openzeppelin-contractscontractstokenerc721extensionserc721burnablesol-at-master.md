---
title: openzeppelin-contracts/contracts/token/ERC721/extensions/ERC721Burnable.sol
  at master · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractstokenerc721extensionserc721burnablesol-at-master
tags:
- erc721burnable
created: '2026-10-24T10:08:36.646982Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC721/extensions/ERC721Burnable.sol
source_domain: github.com
fetched_at: '2026-10-24T10:08:36.646041Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/token/ERC721/extensions/ERC721Burnable.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
ERC721Burnable.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
26 lines (23 loc) · 880 Bytes
master
/
ERC721Burnable.sol
Copy path
Top
File metadata and controls
Code
Blame
26 lines (23 loc) · 880 Bytes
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.5.0) (token/ERC721/extensions/ERC721Burnable.sol)
pragma solidity
^
0.8.31
;
import
{Context}
from
"
../../../utils/Context.sol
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
* @title ERC-721 Burnable Token
* @dev ERC-721 Token that can be burned (destroyed).
*/
abstract
contract
ERC721Burnable
is
Context
,
ERC721
{
/**
* @dev Burns `tokenId`. See {ERC721-_burn}.
*
* Requirements:
*
* - The caller must own `tokenId` or be an approved operator.
*/
function
burn
(
uint256
tokenId
)
public
virtual
{
// Setting an "auth" arguments enables the `_isAuthorized` check which verifies that the token exists
// (from != 0). Therefore, it is not needed to verify that the return value is not 0 here.
_update
(
address
(
0
), tokenId,
_msgSender
());
}
}
You can’t perform that action at this time.