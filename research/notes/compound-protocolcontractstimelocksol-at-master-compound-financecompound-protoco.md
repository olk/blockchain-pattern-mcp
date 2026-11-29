---
title: compound-protocol/contracts/Timelock.sol at master · compound-finance/compound-protocol
  · GitHub
id: compound-protocolcontractstimelocksol-at-master-compound-financecompound-protoco
tags:
- timelock
created: '2026-10-24T11:30:31.216710Z'
source: https://github.com/compound-finance/compound-protocol/blob/master/contracts/Timelock.sol
source_domain: github.com
fetched_at: '2026-10-24T11:30:31.215671Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

compound-protocol/contracts/Timelock.sol at master · compound-finance/compound-protocol · GitHub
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
Timelock.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
112 lines (81 loc) · 4.62 KB
master
/
Timelock.sol
Copy path
Top
File metadata and controls
Code
Blame
112 lines (81 loc) · 4.62 KB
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
// SPDX-License-Identifier: BSD-3-Clause
pragma solidity
^
0.8.10
;
import
"
./SafeMath.sol
"
;
contract
Timelock
{
using
SafeMath
for
uint
;
event
NewAdmin
(
address
indexed
newAdmin
);
event
NewPendingAdmin
(
address
indexed
newPendingAdmin
);
event
NewDelay
(
uint
indexed
newDelay
);
event
CancelTransaction
(
bytes32
indexed
txHash
,
address
indexed
target
,
uint
value
,
string
signature
,
bytes
data
,
uint
eta
);
event
ExecuteTransaction
(
bytes32
indexed
txHash
,
address
indexed
target
,
uint
value
,
string
signature
,
bytes
data
,
uint
eta
);
event
QueueTransaction
(
bytes32
indexed
txHash
,
address
indexed
target
,
uint
value
,
string
signature
,
bytes
data
,
uint
eta
);
uint
public constant
GRACE_PERIOD
=
14
days
;
uint
public constant
MINIMUM_DELAY
=
2
days
;
uint
public constant
MAXIMUM_DELAY
=
30
days
;
address
public
admin;
address
public
pendingAdmin;
uint
public
delay;
mapping
(
bytes32
=>
bool
)
public
queuedTransactions;
constructor
(
address
admin_
,
uint
delay_
)
public
{
require
(delay_
>=
MINIMUM_DELAY,
"
Timelock::constructor: Delay must exceed minimum delay.
"
);
require
(delay_
<=
MAXIMUM_DELAY,
"
Timelock::setDelay: Delay must not exceed maximum delay.
"
);
admin
=
admin_;
delay
=
delay_;
}
fallback
()
external
payable
{ }
function
setDelay
(
uint
delay_
)
public
{
require
(
msg
.
sender
==
address
(
this
),
"
Timelock::setDelay: Call must come from Timelock.
"
);
require
(delay_
>=
MINIMUM_DELAY,
"
Timelock::setDelay: Delay must exceed minimum delay.
"
);
require
(delay_
<=
MAXIMUM_DELAY,
"
Timelock::setDelay: Delay must not exceed maximum delay.
"
);
delay
=
delay_;
emit
NewDelay
(delay);
}
function
acceptAdmin
()
public
{
require
(
msg
.
sender
==
pendingAdmin,
"
Timelock::acceptAdmin: Call must come from pendingAdmin.
"
);
admin
=
msg
.
sender
;
pendingAdmin
=
address
(
0
);
emit
NewAdmin
(admin);
}
function
setPendingAdmin
(
address
pendingAdmin_
)
public
{
require
(
msg
.
sender
==
address
(
this
),
"
Timelock::setPendingAdmin: Call must come from Timelock.
"
);
pendingAdmin
=
pendingAdmin_;
emit
NewPendingAdmin
(pendingAdmin);
}
function
queueTransaction
(
address
target
,
uint
value
,
string
memory
signature
,
bytes
memory
data
,
uint
eta
)
public
returns
(
bytes32
) {
require
(
msg
.
sender
==
admin,
"
Timelock::queueTransaction: Call must come from admin.
"
);
require
(eta
>=
getBlockTimestamp
().
add
(delay),
"
Timelock::queueTransaction: Estimated execution block must satisfy delay.
"
);
bytes32
txHash
=
keccak256
(
abi.encode
(target, value, signature, data, eta));
queuedTransactions[txHash]
=
true
;
emit
QueueTransaction
(txHash, target, value, signature, data, eta);
return
txHash;
}
function
cancelTransaction
(
address
target
,
uint
value
,
string
memory
signature
,
bytes
memory
data
,
uint
eta
)
public
{
require
(
msg
.
sender
==
admin,
"
Timelock::cancelTransaction: Call must come from admin.
"
);
bytes32
txHash
=
keccak256
(
abi.encode
(target, value, signature, data, eta));
queuedTransactions[txHash]
=
false
;
emit
CancelTransaction
(txHash, target, value, signature, data, eta);
}
function
executeTransaction
(
address
target
,
uint
value
,
string
memory
signature
,
bytes
memory
data
,
uint
eta
)
public
payable
returns
(
bytes
memory
) {
require
(
msg
.
sender
==
admin,
"
Timelock::executeTransaction: Call must come from admin.
"
);
bytes32
txHash
=
keccak256
(
abi.encode
(target, value, signature, data, eta));
require
(queuedTransactions[txHash],
"
Timelock::executeTransaction: Transaction hasn't been queued.
"
);
require
(
getBlockTimestamp
()
>=
eta,
"
Timelock::executeTransaction: Transaction hasn't surpassed time lock.
"
);
require
(
getBlockTimestamp
()
<=
eta.
add
(GRACE_PERIOD),
"
Timelock::executeTransaction: Transaction is stale.
"
);
queuedTransactions[txHash]
=
false
;
bytes
memory
callData;
if
(
bytes
(signature).
length
==
0
) {
callData
=
data;
}
else
{
callData
=
abi.encodePacked
(
bytes4
(
keccak256
(
bytes
(signature))), data);
}
// solium-disable-next-line security/no-call-value
(
bool
success
,
bytes
memory
returnData
)
=
target.
call
{value: value}(callData);
require
(success,
"
Timelock::executeTransaction: Transaction execution reverted.
"
);
emit
ExecuteTransaction
(txHash, target, value, signature, data, eta);
return
returnData;
}
function
getBlockTimestamp
()
internal
view
returns
(
uint
) {
// solium-disable-next-line security/no-block-members
return
block
.
timestamp
;
}
}
You can’t perform that action at this time.