---
title: openzeppelin-contracts/contracts/utils/NoncesKeyed.sol at v5.6.1 · OpenZeppelin/openzeppelin-contracts
  · GitHub
id: openzeppelin-contractscontractsutilsnonceskeyedsol-at-v561-openzeppelinopenzeppe
tags:
- nonce
created: '2026-10-24T10:44:55.534328Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/v5.6.1/contracts/utils/NoncesKeyed.sol
source_domain: github.com
fetched_at: '2026-10-24T10:44:55.533321Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/utils/NoncesKeyed.sol at v5.6.1 · OpenZeppelin/openzeppelin-contracts · GitHub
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
v5.6.1
/
NoncesKeyed.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
74 lines (66 loc) · 3.19 KB
v5.6.1
/
NoncesKeyed.sol
Copy path
Top
File metadata and controls
Code
Blame
74 lines (66 loc) · 3.19 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.2.0) (utils/NoncesKeyed.sol)
pragma solidity
^
0.8.20
;
import
{Nonces}
from
"
./Nonces.sol
"
;
/**
* @dev Alternative to {Nonces}, that supports key-ed nonces.
*
* Follows the https://eips.ethereum.org/EIPS/eip-4337#semi-abstracted-nonce-support[ERC-4337's semi-abstracted nonce system].
*
* NOTE: This contract inherits from {Nonces} and reuses its storage for the first nonce key (i.e. `0`). This
* makes upgrading from {Nonces} to {NoncesKeyed} safe when using their upgradeable versions (e.g. `NoncesKeyedUpgradeable`).
* Doing so will NOT reset the current state of nonces, avoiding replay attacks where a nonce is reused after the upgrade.
*/
abstract
contract
NoncesKeyed
is
Nonces
{
mapping
(
address
owner
=
>
mapping
(
uint192
key
=
>
uint64
))
private
_nonces;
/// @dev Returns the next unused nonce for an address and key. Result contains the key prefix.
function
nonces
(
address
owner
,
uint192
key
)
public
view
virtual
returns
(
uint256
) {
return
key
==
0
?
nonces
(owner)
:
_pack
(key, _nonces[owner][key]);
}
/**
* @dev Consumes the next unused nonce for an address and key.
*
* Returns the current value without the key prefix. Consumed nonce is increased, so calling this function twice
* with the same arguments will return different (sequential) results.
*/
function
_useNonce
(
address
owner
,
uint192
key
)
internal
virtual
returns
(
uint256
) {
// For each account, the nonce has an initial value of 0, can only be incremented by one, and cannot be
// decremented or reset. This guarantees that the nonce never overflows.
unchecked
{
// It is important to do x++ and not ++x here.
return
key
==
0
?
_useNonce
(owner)
:
_pack
(key, _nonces[owner][key]
++
);
}
}
/**
* @dev Same as {_useNonce} but checking that `nonce` is the next valid for `owner`.
*
* This version takes the key and the nonce in a single uint256 parameter:
* - use the first 24 bytes for the key
* - use the last 8 bytes for the nonce
*/
function
_useCheckedNonce
(
address
owner
,
uint256
keyNonce
)
internal
virtual
override
{
(
uint192
key
, )
=
_unpack
(keyNonce);
if
(key
==
0
) {
super
.
_useCheckedNonce
(owner, keyNonce);
}
else
{
uint256
current
=
_useNonce
(owner, key);
if
(keyNonce
!=
current)
revert
InvalidAccountNonce
(owner, current);
}
}
/**
* @dev Same as {_useNonce} but checking that `nonce` is the next valid for `owner`.
*
* This version takes the key and the nonce as two different parameters.
*/
function
_useCheckedNonce
(
address
owner
,
uint192
key
,
uint64
nonce
)
internal
virtual
{
_useCheckedNonce
(owner,
_pack
(key, nonce));
}
/// @dev Pack key and nonce into a keyNonce
function
_pack
(
uint192
key
,
uint64
nonce
)
private
pure
returns
(
uint256
) {
return
(
uint256
(key)
<<
64
)
|
nonce;
}
/// @dev Unpack a keyNonce into its key and nonce components
function
_unpack
(
uint256
keyNonce
)
private
pure
returns
(
uint192
key
,
uint64
nonce
) {
return
(
uint192
(keyNonce
>>
64
),
uint64
(keyNonce));
}
}
You can’t perform that action at this time.