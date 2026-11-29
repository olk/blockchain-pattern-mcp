---
title: openzeppelin-contracts/contracts/token/ERC20/extensions/ERC20Votes.sol at master
  · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractstokenerc20extensionserc20votessol-at-master-openz
tags:
- timelock
created: '2026-10-24T11:32:20.997485Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC20/extensions/ERC20Votes.sol
source_domain: github.com
fetched_at: '2026-10-24T11:32:20.996017Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/token/ERC20/extensions/ERC20Votes.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
ERC20Votes.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
81 lines (73 loc) · 3.49 KB
master
/
ERC20Votes.sol
Copy path
Top
File metadata and controls
Code
Blame
81 lines (73 loc) · 3.49 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.5.0) (token/ERC20/extensions/ERC20Votes.sol)
pragma solidity
^
0.8.31
;
import
{Votes}
from
"
../../../governance/utils/Votes.sol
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
ERC20
}
from
"
../ERC20.sol
"
;
/**
* @dev Extension of ERC-20 to support Compound-like voting and delegation. This version is more generic than Compound's,
* and supports token supply up to 2^208^ - 1, while COMP is limited to 2^96^ - 1.
*
* NOTE: This contract does not provide interface compatibility with Compound's COMP token.
*
* This extension keeps a history (checkpoints) of each account's vote power. Vote power can be delegated either
* by calling the {Votes-delegate} function directly, or by providing a signature to be used with {Votes-delegateBySig}. Voting
* power can be queried through the public accessors {Votes-getVotes} and {Votes-getPastVotes}.
*
* By default, token balance does not account for voting power. This makes transfers cheaper. The downside is that it
* requires users to delegate to themselves in order to activate checkpoints and have their voting power tracked.
*/
abstract
contract
ERC20Votes
is
ERC20
,
Votes
{
/**
* @dev Total supply cap has been exceeded, introducing a risk of votes overflowing.
*/
error
ERC20ExceededSafeSupply
(
uint256
increasedSupply
,
uint256
cap
);
/**
* @dev Maximum token supply. Defaults to `type(uint208).max` (2^208^ - 1).
*
* This maximum is enforced in {_update}. It limits the total supply of the token, which is otherwise a uint256,
* so that checkpoints can be stored in the Trace208 structure used by {Votes}. Increasing this value will not
* remove the underlying limitation, and will cause {_update} to fail because of a math overflow in
* {Votes-_transferVotingUnits}. An override could be used to further restrict the total supply (to a lower value) if
* additional logic requires it. When resolving override conflicts on this function, the minimum should be
* returned.
*/
function
_maxSupply
()
internal
view
virtual
returns
(
uint256
) {
return
type
(
uint208
).max;
}
/**
* @dev Move voting power when tokens are transferred.
*
* Emits a {IVotes-DelegateVotesChanged} event.
*/
function
_update
(
address
from
,
address
to
,
uint256
value
)
internal
virtual
override
{
super
.
_update
(from, to, value);
if
(from
==
address
(
0
)) {
uint256
supply
=
totalSupply
();
uint256
cap
=
_maxSupply
();
require
(supply
<=
cap,
ERC20ExceededSafeSupply
(supply, cap));
}
_transferVotingUnits
(from, to, value);
}
/**
* @dev Returns the voting units of an `account`.
*
* WARNING: Overriding this function may compromise the internal vote accounting.
* `ERC20Votes` assumes tokens map to voting units 1:1 and this is not easy to change.
*/
function
_getVotingUnits
(
address
account
)
internal
view
virtual
override
returns
(
uint256
) {
return
balanceOf
(account);
}
/**
* @dev Get number of checkpoints for `account`.
*/
function
numCheckpoints
(
address
account
)
public
view
virtual
returns
(
uint32
) {
return
_numCheckpoints
(account);
}
/**
* @dev Get the `pos`-th checkpoint for `account`.
*/
function
checkpoints
(
address
account
,
uint32
pos
)
public
view
virtual
returns
(Checkpoints.Checkpoint208
memory
) {
return
_checkpoints
(account, pos);
}
}
You can’t perform that action at this time.