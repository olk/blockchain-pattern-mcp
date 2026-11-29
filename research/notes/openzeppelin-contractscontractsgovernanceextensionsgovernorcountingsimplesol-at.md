---
title: openzeppelin-contracts/contracts/governance/extensions/GovernorCountingSimple.sol
  at master · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractsgovernanceextensionsgovernorcountingsimplesol-at
tags:
- governance
created: '2026-10-24T10:46:56.872043Z'
updated: '2026-10-24T10:48:21.401869Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/governance/extensions/GovernorCountingSimple.sol
source_domain: github.com
fetched_at: '2026-10-24T10:46:56.870603Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'GovernorCountingSimple source: COUNTING_MODE quorum=for,abstain; _quorumReached=forVotes+abstainVotes;
  _voteSucceeded=for>against'
---

openzeppelin-contracts/contracts/governance/extensions/GovernorCountingSimple.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
GovernorCountingSimple.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
94 lines (78 loc) · 3.15 KB
master
/
GovernorCountingSimple.sol
Copy path
Top
File metadata and controls
Code
Blame
94 lines (78 loc) · 3.15 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.4.0) (governance/extensions/GovernorCountingSimple.sol)
pragma solidity
^
0.8.31
;
import
{IGovernor, Governor}
from
"
../Governor.sol
"
;
/**
* @dev Extension of {Governor} for simple, 3 options, vote counting.
*/
abstract
contract
GovernorCountingSimple
is
Governor
{
/**
* @dev Supported vote types. Matches Governor Bravo ordering.
*/
enum
VoteType
{
Against,
For,
Abstain
}
struct
ProposalVote
{
uint256
againstVotes;
uint256
forVotes;
uint256
abstainVotes;
mapping
(
address
voter
=
>
bool
) hasVoted;
}
mapping
(
uint256
proposalId
=
>
ProposalVote)
private
_proposalVotes;
/// @inheritdoc IGovernor
// solhint-disable-next-line func-name-mixedcase
function
COUNTING_MODE
()
public
pure
virtual
override
returns
(
string
memory
) {
return
"
support=bravo&quorum=for,abstain
"
;
}
/// @inheritdoc IGovernor
function
hasVoted
(
uint256
proposalId
,
address
account
)
public
view
virtual
override
returns
(
bool
) {
return
_proposalVotes[proposalId].hasVoted[account];
}
/**
* @dev Accessor to the internal vote counts.
*/
function
proposalVotes
(
uint256
proposalId
)
public
view
virtual
returns
(
uint256
againstVotes
,
uint256
forVotes
,
uint256
abstainVotes
) {
ProposalVote
storage
proposalVote
=
_proposalVotes[proposalId];
return
(proposalVote.againstVotes, proposalVote.forVotes, proposalVote.abstainVotes);
}
/// @inheritdoc Governor
function
_quorumReached
(
uint256
proposalId
)
internal
view
virtual
override
returns
(
bool
) {
ProposalVote
storage
proposalVote
=
_proposalVotes[proposalId];
return
quorum
(
proposalSnapshot
(proposalId))
<=
proposalVote.forVotes
+
proposalVote.abstainVotes;
}
/**
* @dev See {Governor-_voteSucceeded}. In this module, the forVotes must be strictly over the againstVotes.
*/
function
_voteSucceeded
(
uint256
proposalId
)
internal
view
virtual
override
returns
(
bool
) {
ProposalVote
storage
proposalVote
=
_proposalVotes[proposalId];
return
proposalVote.forVotes
>
proposalVote.againstVotes;
}
/**
* @dev See {Governor-_countVote}. In this module, the support follows the `VoteType` enum (from Governor Bravo).
*/
function
_countVote
(
uint256
proposalId
,
address
account
,
uint8
support
,
uint256
totalWeight
,
bytes
memory
// params
)
internal
virtual
override
returns
(
uint256
) {
ProposalVote
storage
proposalVote
=
_proposalVotes[proposalId];
require
(
!
proposalVote.hasVoted[account],
GovernorAlreadyCastVote
(account));
proposalVote.hasVoted[account]
=
true
;
if
(support
==
uint8
(VoteType.Against)) {
proposalVote.againstVotes
+=
totalWeight;
}
else
if
(support
==
uint8
(VoteType.For)) {
proposalVote.forVotes
+=
totalWeight;
}
else
if
(support
==
uint8
(VoteType.Abstain)) {
proposalVote.abstainVotes
+=
totalWeight;
}
else
{
revert
GovernorInvalidVoteType
();
}
return
totalWeight;
}
}
You can’t perform that action at this time.