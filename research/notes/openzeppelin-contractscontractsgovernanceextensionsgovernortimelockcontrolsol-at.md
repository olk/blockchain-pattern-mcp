---
title: openzeppelin-contracts/contracts/governance/extensions/GovernorTimelockControl.sol
  at master · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractsgovernanceextensionsgovernortimelockcontrolsol-at
tags:
- timelock
created: '2026-10-24T11:30:27.964828Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/governance/extensions/GovernorTimelockControl.sol
source_domain: github.com
fetched_at: '2026-10-24T11:30:27.963601Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/governance/extensions/GovernorTimelockControl.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
GovernorTimelockControl.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
167 lines (146 loc) · 6.46 KB
master
/
GovernorTimelockControl.sol
Copy path
Top
File metadata and controls
Code
Blame
167 lines (146 loc) · 6.46 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.5.0) (governance/extensions/GovernorTimelockControl.sol)
pragma solidity
^
0.8.31
;
import
{SafeCast}
from
"
../../utils/math/SafeCast.sol
"
;
import
{IGovernor, Governor}
from
"
../Governor.sol
"
;
import
{TimelockController}
from
"
../TimelockController.sol
"
;
/**
* @dev Extension of {Governor} that binds the execution process to an instance of {TimelockController}. This adds a
* delay, enforced by the {TimelockController} to all successful proposals (in addition to the voting duration). The
* {Governor} needs the proposer (and ideally the executor and canceller) roles for the {Governor} to work properly.
*
* Using this model means the proposal will be operated by the {TimelockController} and not by the {Governor}. Thus,
* the assets and permissions must be attached to the {TimelockController}. Any asset sent to the {Governor} will be
* inaccessible from a proposal, unless executed via {Governor-relay}.
*
* WARNING: Setting up the TimelockController to have additional proposers or cancelers besides the governor is very
* risky, as it grants them the ability to: 1) execute operations as the timelock, and thus possibly performing
* operations or accessing funds that are expected to only be accessible through a vote, and 2) block governance
* proposals that have been approved by the voters, effectively executing a Denial of Service attack.
*/
abstract
contract
GovernorTimelockControl
is
Governor
{
TimelockController
private
_timelock;
mapping
(
uint256
proposalId
=
>
bytes32
)
private
_timelockIds;
/**
* @dev Emitted when the timelock controller used for proposal execution is modified.
*/
event
TimelockChange
(
address
oldTimelock
,
address
newTimelock
);
/**
* @dev Set the timelock.
*/
constructor
(TimelockController
timelockAddress
) {
_updateTimelock
(timelockAddress);
}
/**
* @dev Overridden version of the {Governor-state} function that considers the status reported by the timelock.
*/
function
state
(
uint256
proposalId
)
public
view
virtual
override
returns
(ProposalState) {
ProposalState currentState
=
super
.
state
(proposalId);
if
(currentState
!=
ProposalState.Queued) {
return
currentState;
}
bytes32
queueId
=
_timelockIds[proposalId];
if
(_timelock.
isOperationPending
(queueId)) {
return
ProposalState.Queued;
}
else
if
(_timelock.
isOperationDone
(queueId)) {
// This can happen if the proposal is executed directly on the timelock.
return
ProposalState.Executed;
}
else
{
// This can happen if the proposal is canceled directly on the timelock.
return
ProposalState.Canceled;
}
}
/**
* @dev Public accessor to check the address of the timelock
*/
function
timelock
()
public
view
virtual
returns
(
address
) {
return
address
(_timelock);
}
/// @inheritdoc IGovernor
function
proposalNeedsQueuing
(
uint256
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
true
;
}
/**
* @dev Function to queue a proposal to the timelock.
*/
function
_queueOperations
(
uint256
proposalId
,
address
[]
memory
targets
,
uint256
[]
memory
values
,
bytes
[]
memory
calldatas
,
bytes32
descriptionHash
)
internal
virtual
override
returns
(
uint48
) {
uint256
delay
=
_timelock.
getMinDelay
();
bytes32
salt
=
_timelockSalt
(descriptionHash);
_timelockIds[proposalId]
=
_timelock.
hashOperationBatch
(targets, values, calldatas,
0
, salt);
_timelock.
scheduleBatch
(targets, values, calldatas,
0
, salt, delay);
return
SafeCast.
toUint48
(
block
.
timestamp
+
delay);
}
/**
* @dev Overridden version of the {Governor-_executeOperations} function that runs the already queued proposal
* through the timelock.
*/
function
_executeOperations
(
uint256
proposalId
,
address
[]
memory
targets
,
uint256
[]
memory
values
,
bytes
[]
memory
calldatas
,
bytes32
descriptionHash
)
internal
virtual
override
{
// execute
_timelock.
executeBatch
{value:
msg
.
value
}(targets, values, calldatas,
0
,
_timelockSalt
(descriptionHash));
// cleanup for refund
delete
_timelockIds[proposalId];
}
/**
* @dev Overridden version of the {Governor-_cancel} function to cancel the timelocked proposal if it has already
* been queued.
*/
// This function can reenter through the external call to the timelock, but we assume the timelock is trusted and
// well behaved (according to TimelockController) and this will not happen.
// slither-disable-next-line reentrancy-no-eth
function
_cancel
(
address
[]
memory
targets
,
uint256
[]
memory
values
,
bytes
[]
memory
calldatas
,
bytes32
descriptionHash
)
internal
virtual
override
returns
(
uint256
) {
uint256
proposalId
=
super
.
_cancel
(targets, values, calldatas, descriptionHash);
bytes32
timelockId
=
_timelockIds[proposalId];
if
(timelockId
!=
0
) {
// cancel
_timelock.
cancel
(timelockId);
// cleanup
delete
_timelockIds[proposalId];
}
return
proposalId;
}
/**
* @dev Address through which the governor executes action. In this case, the timelock.
*/
function
_executor
()
internal
view
virtual
override
returns
(
address
) {
return
address
(_timelock);
}
/**
* @dev Public endpoint to update the underlying timelock instance. Restricted to the timelock itself, so updates
* must be proposed, scheduled, and executed through governance proposals.
*
* CAUTION: It is not recommended to change the timelock while there are other queued governance proposals.
*/
function
updateTimelock
(TimelockController
newTimelock
)
public
virtual
onlyGovernance {
_updateTimelock
(newTimelock);
}
function
_updateTimelock
(TimelockController
newTimelock
)
private
{
emit
TimelockChange
(
address
(_timelock),
address
(newTimelock));
_timelock
=
newTimelock;
}
/**
* @dev Computes the {TimelockController} operation salt.
*
* It is computed with the governor address itself to avoid collisions across governor instances using the
* same timelock.
*/
function
_timelockSalt
(
bytes32
descriptionHash
)
private
view
returns
(
bytes32
) {
return
bytes20
(
address
(
this
))
^
descriptionHash;
}
}
You can’t perform that action at this time.