---
title: openzeppelin-contracts/contracts/governance/TimelockController.sol at master
  · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractsgovernancetimelockcontrollersol-at-master-openzep
tags:
- timelock
created: '2026-10-24T11:30:23.153686Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/governance/TimelockController.sol
source_domain: github.com
fetched_at: '2026-10-24T11:30:23.151494Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/governance/TimelockController.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
TimelockController.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
470 lines (422 loc) · 15.9 KB
master
/
TimelockController.sol
Copy path
Top
File metadata and controls
Code
Blame
470 lines (422 loc) · 15.9 KB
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
184
185
186
187
188
189
190
191
192
193
194
195
196
197
198
199
200
201
202
203
204
205
206
207
208
209
210
211
212
213
214
215
216
217
218
219
220
221
222
223
224
225
226
227
228
229
230
231
232
233
234
235
236
237
238
239
240
241
242
243
244
245
246
247
248
249
250
251
252
253
254
255
256
257
258
259
260
261
262
263
264
265
266
267
268
269
270
271
272
273
274
275
276
277
278
279
280
281
282
283
284
285
286
287
288
289
290
291
292
293
294
295
296
297
298
299
300
301
302
303
304
305
306
307
308
309
310
311
312
313
314
315
316
317
318
319
320
321
322
323
324
325
326
327
328
329
330
331
332
333
334
335
336
337
338
339
340
341
342
343
344
345
346
347
348
349
350
351
352
353
354
355
356
357
358
359
360
361
362
363
364
365
366
367
368
369
370
371
372
373
374
375
376
377
378
379
380
381
382
383
384
385
386
387
388
389
390
391
392
393
394
395
396
397
398
399
400
401
402
403
404
405
406
407
408
409
410
411
412
413
414
415
416
417
418
419
420
421
422
423
424
425
426
427
428
429
430
431
432
433
434
435
436
437
438
439
440
441
442
443
444
445
446
447
448
449
450
451
452
453
454
455
456
457
458
459
460
461
462
463
464
465
466
467
468
469
470
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.6.0) (governance/TimelockController.sol)
pragma solidity
^
0.8.20
;
import
{AccessControl}
from
"
../access/AccessControl.sol
"
;
import
{
ERC721Holder
}
from
"
../token/ERC721/utils/ERC721Holder.sol
"
;
import
{
ERC1155Holder
}
from
"
../token/ERC1155/utils/ERC1155Holder.sol
"
;
import
{Address}
from
"
../utils/Address.sol
"
;
/**
* @dev Contract module which acts as a timelocked controller. When set as the
* owner of an `Ownable` smart contract, it enforces a timelock on all
* `onlyOwner` maintenance operations. This gives time for users of the
* controlled contract to exit before a potentially dangerous maintenance
* operation is applied.
*
* By default, this contract is self administered, meaning administration tasks
* have to go through the timelock process. The proposer (resp executor) role
* is in charge of proposing (resp executing) operations. A common use case is
* to position this {TimelockController} as the owner of a smart contract, with
* a multisig or a DAO as the sole proposer.
*/
contract
TimelockController
is
AccessControl
,
ERC721Holder
,
ERC1155Holder
{
bytes32
public constant
PROPOSER_ROLE
=
keccak256
(
"
PROPOSER_ROLE
"
);
bytes32
public constant
EXECUTOR_ROLE
=
keccak256
(
"
EXECUTOR_ROLE
"
);
bytes32
public constant
CANCELLER_ROLE
=
keccak256
(
"
CANCELLER_ROLE
"
);
uint256
internal constant
DONE_TIMESTAMP
=
uint256
(
1
);
mapping
(
bytes32
id
=
>
uint256
)
private
_timestamps;
uint256
private
_minDelay;
enum
OperationState
{
Unset,
Waiting,
Ready,
Done
}
/**
* @dev Mismatch between the parameters length for an operation call.
*/
error
TimelockInvalidOperationLength
(
uint256
targets
,
uint256
payloads
,
uint256
values
);
/**
* @dev The schedule operation doesn't meet the minimum delay.
*/
error
TimelockInsufficientDelay
(
uint256
delay
,
uint256
minDelay
);
/**
* @dev The current state of an operation is not as required.
* The `expectedStates` is a bitmap with the bits enabled for each OperationState enum position
* counting from right to left.
*
* See {_encodeStateBitmap}.
*/
error
TimelockUnexpectedOperationState
(
bytes32
operationId
,
bytes32
expectedStates
);
/**
* @dev The predecessor to an operation not yet done.
*/
error
TimelockUnexecutedPredecessor
(
bytes32
predecessorId
);
/**
* @dev The caller account is not authorized.
*/
error
TimelockUnauthorizedCaller
(
address
caller
);
/**
* @dev Emitted when a call is scheduled as part of operation `id`.
*/
event
CallScheduled
(
bytes32
indexed
id
,
uint256
indexed
index
,
address
target
,
uint256
value
,
bytes
data
,
bytes32
predecessor
,
uint256
delay
);
/**
* @dev Emitted when a call is performed as part of operation `id`.
*/
event
CallExecuted
(
bytes32
indexed
id
,
uint256
indexed
index
,
address
target
,
uint256
value
,
bytes
data
);
/**
* @dev Emitted when new proposal is scheduled with non-zero salt.
*/
event
CallSalt
(
bytes32
indexed
id
,
bytes32
salt
);
/**
* @dev Emitted when operation `id` is cancelled.
*/
event
Cancelled
(
bytes32
indexed
id
);
/**
* @dev Emitted when the minimum delay for future operations is modified.
*/
event
MinDelayChange
(
uint256
oldDuration
,
uint256
newDuration
);
/**
* @dev Initializes the contract with the following parameters:
*
* - `minDelay`: initial minimum delay in seconds for operations
* - `proposers`: accounts to be granted proposer and canceller roles
* - `executors`: accounts to be granted executor role
* - `admin`: optional account to be granted admin role; disable with zero address
*
* IMPORTANT: The optional admin can aid with initial configuration of roles after deployment
* without being subject to delay, but this role should be subsequently renounced in favor of
* administration through timelocked proposals. Previous versions of this contract would assign
* this admin to the deployer automatically and should be renounced as well.
*/
constructor
(
uint256
minDelay
,
address
[]
memory
proposers
,
address
[]
memory
executors
,
address
admin
) {
// self administration
_grantRole
(DEFAULT_ADMIN_ROLE,
address
(
this
));
// optional admin
if
(admin
!=
address
(
0
)) {
_grantRole
(DEFAULT_ADMIN_ROLE, admin);
}
// register proposers and cancellers
for
(
uint256
i
=
0
; i
<
proposers.
length
;
++
i) {
_grantRole
(PROPOSER_ROLE, proposers[i]);
_grantRole
(CANCELLER_ROLE, proposers[i]);
}
// register executors
for
(
uint256
i
=
0
; i
<
executors.
length
;
++
i) {
_grantRole
(EXECUTOR_ROLE, executors[i]);
}
_minDelay
=
minDelay;
emit
MinDelayChange
(
0
, minDelay);
}
/**
* @dev Modifier to make a function callable only by a certain role. In
* addition to checking the sender's role, `address(0)` 's role is also
* considered. Granting a role to `address(0)` is equivalent to enabling
* this role for everyone.
*/
modifier
onlyRoleOrOpenRole
(
bytes32
role
) {
if
(
!
hasRole
(role,
address
(
0
))) {
_checkRole
(role,
_msgSender
());
}
_;
}
/**
* @dev Contract might receive/hold ETH as part of the maintenance process.
*/
receive
()
external
payable
virtual
{}
/// @inheritdoc AccessControl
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
(AccessControl,
ERC1155Holder
)
returns
(
bool
) {
return
super
.
supportsInterface
(interfaceId);
}
/**
* @dev Returns whether an id corresponds to a registered operation. This
* includes both Waiting, Ready, and Done operations.
*/
function
isOperation
(
bytes32
id
)
public
view
returns
(
bool
) {
return
getOperationState
(id)
!=
OperationState.Unset;
}
/**
* @dev Returns whether an operation is pending or not. Note that a "pending" operation may also be "ready".
*/
function
isOperationPending
(
bytes32
id
)
public
view
returns
(
bool
) {
OperationState state
=
getOperationState
(id);
return
state
==
OperationState.Waiting
||
state
==
OperationState.Ready;
}
/**
* @dev Returns whether an operation is ready for execution. Note that a "ready" operation is also "pending".
*/
function
isOperationReady
(
bytes32
id
)
public
view
returns
(
bool
) {
return
getOperationState
(id)
==
OperationState.Ready;
}
/**
* @dev Returns whether an operation is done or not.
*/
function
isOperationDone
(
bytes32
id
)
public
view
returns
(
bool
) {
return
getOperationState
(id)
==
OperationState.Done;
}
/**
* @dev Returns the timestamp at which an operation becomes ready (0 for
* unset operations, 1 for done operations).
*/
function
getTimestamp
(
bytes32
id
)
public
view
virtual
returns
(
uint256
) {
return
_timestamps[id];
}
/**
* @dev Returns operation state.
*/
function
getOperationState
(
bytes32
id
)
public
view
virtual
returns
(OperationState) {
uint256
timestamp
=
getTimestamp
(id);
if
(timestamp
==
0
) {
return
OperationState.Unset;
}
else
if
(timestamp
==
DONE_TIMESTAMP) {
return
OperationState.Done;
}
else
if
(timestamp
>
block
.
timestamp
) {
return
OperationState.Waiting;
}
else
{
return
OperationState.Ready;
}
}
/**
* @dev Returns the minimum delay in seconds for an operation to become valid.
*
* This value can be changed by executing an operation that calls `updateDelay`.
*/
function
getMinDelay
()
public
view
virtual
returns
(
uint256
) {
return
_minDelay;
}
/**
* @dev Returns the identifier of an operation containing a single
* transaction.
*/
function
hashOperation
(
address
target
,
uint256
value
,
bytes
calldata
data
,
bytes32
predecessor
,
bytes32
salt
)
public
pure
virtual
returns
(
bytes32
) {
return
keccak256
(
abi.encode
(target, value, data, predecessor, salt));
}
/**
* @dev Returns the identifier of an operation containing a batch of
* transactions.
*/
function
hashOperationBatch
(
address
[]
calldata
targets
,
uint256
[]
calldata
values
,
bytes
[]
calldata
payloads
,
bytes32
predecessor
,
bytes32
salt
)
public
pure
virtual
returns
(
bytes32
) {
return
keccak256
(
abi.encode
(targets, values, payloads, predecessor, salt));
}
/**
* @dev Schedule an operation containing a single transaction.
*
* Emits {CallSalt} if salt is nonzero, and {CallScheduled}.
*
* Requirements:
*
* - the caller must have the 'proposer' role.
*/
function
schedule
(
address
target
,
uint256
value
,
bytes
calldata
data
,
bytes32
predecessor
,
bytes32
salt
,
uint256
delay
)
public
virtual
onlyRole
(PROPOSER_ROLE) {
bytes32
id
=
hashOperation
(target, value, data, predecessor, salt);
_schedule
(id, delay);
emit
CallScheduled
(id,
0
, target, value, data, predecessor, delay);
if
(salt
!=
bytes32
(
0
)) {
emit
CallSalt
(id, salt);
}
}
/**
* @dev Schedule an operation containing a batch of transactions.
*
* Emits {CallSalt} if salt is nonzero, and one {CallScheduled} event per transaction in the batch.
*
* Requirements:
*
* - the caller must have the 'proposer' role.
*/
function
scheduleBatch
(
address
[]
calldata
targets
,
uint256
[]
calldata
values
,
bytes
[]
calldata
payloads
,
bytes32
predecessor
,
bytes32
salt
,
uint256
delay
)
public
virtual
onlyRole
(PROPOSER_ROLE) {
if
(targets.
length
!=
values.
length
||
targets.
length
!=
payloads.
length
) {
revert
TimelockInvalidOperationLength
(targets.
length
, payloads.
length
, values.
length
);
}
bytes32
id
=
hashOperationBatch
(targets, values, payloads, predecessor, salt);
_schedule
(id, delay);
for
(
uint256
i
=
0
; i
<
targets.
length
;
++
i) {
emit
CallScheduled
(id, i, targets[i], values[i], payloads[i], predecessor, delay);
}
if
(salt
!=
bytes32
(
0
)) {
emit
CallSalt
(id, salt);
}
}
/**
* @dev Schedule an operation that is to become valid after a given delay.
*/
function
_schedule
(
bytes32
id
,
uint256
delay
)
private
{
if
(
isOperation
(id)) {
revert
TimelockUnexpectedOperationState
(id,
_encodeStateBitmap
(OperationState.Unset));
}
uint256
minDelay
=
getMinDelay
();
if
(delay
<
minDelay) {
revert
TimelockInsufficientDelay
(delay, minDelay);
}
_timestamps[id]
=
block
.
timestamp
+
delay;
}
/**
* @dev Cancel an operation.
*
* Requirements:
*
* - the caller must have the 'canceller' role.
*/
function
cancel
(
bytes32
id
)
public
virtual
onlyRole
(CANCELLER_ROLE) {
if
(
!
isOperationPending
(id)) {
revert
TimelockUnexpectedOperationState
(
id,
_encodeStateBitmap
(OperationState.Waiting)
|
_encodeStateBitmap
(OperationState.Ready)
);
}
delete
_timestamps[id];
emit
Cancelled
(id);
}
/**
* @dev Execute a ready operation containing a single transaction.
*
* Emits a {CallExecuted} event.
*
* Requirements:
*
* - the caller must have the 'executor' role.
*/
// This function can reenter, but it doesn't pose a risk because _afterCall checks that the proposal is pending,
// thus any modifications to the operation during reentrancy should be caught.
// slither-disable-next-line reentrancy-eth
function
execute
(
address
target
,
uint256
value
,
bytes
calldata
payload
,
bytes32
predecessor
,
bytes32
salt
)
public
payable
virtual
onlyRoleOrOpenRole
(EXECUTOR_ROLE) {
bytes32
id
=
hashOperation
(target, value, payload, predecessor, salt);
_beforeCall
(id, predecessor);
_execute
(target, value, payload);
emit
CallExecuted
(id,
0
, target, value, payload);
_afterCall
(id);
}
/**
* @dev Execute a ready operation containing a batch of transactions.
*
* Emits one {CallExecuted} event per transaction in the batch.
*
* Requirements:
*
* - the caller must have the 'executor' role.
*/
// This function can reenter, but it doesn't pose a risk because _afterCall checks that the proposal is pending,
// thus any modifications to the operation during reentrancy should be caught.
// slither-disable-next-line reentrancy-eth
function
executeBatch
(
address
[]
calldata
targets
,
uint256
[]
calldata
values
,
bytes
[]
calldata
payloads
,
bytes32
predecessor
,
bytes32
salt
)
public
payable
virtual
onlyRoleOrOpenRole
(EXECUTOR_ROLE) {
if
(targets.
length
!=
values.
length
||
targets.
length
!=
payloads.
length
) {
revert
TimelockInvalidOperationLength
(targets.
length
, payloads.
length
, values.
length
);
}
bytes32
id
=
hashOperationBatch
(targets, values, payloads, predecessor, salt);
_beforeCall
(id, predecessor);
for
(
uint256
i
=
0
; i
<
targets.
length
;
++
i) {
address
target
=
targets[i];
uint256
value
=
values[i];
bytes
calldata
payload
=
payloads[i];
_execute
(target, value, payload);
emit
CallExecuted
(id, i, target, value, payload);
}
_afterCall
(id);
}
/**
* @dev Execute an operation's call.
*/
function
_execute
(
address
target
,
uint256
value
,
bytes
calldata
data
)
internal
virtual
{
(
bool
success
,
bytes
memory
returndata
)
=
target.
call
{value: value}(data);
Address.
verifyCallResult
(success, returndata);
}
/**
* @dev Checks before execution of an operation's calls.
*/
function
_beforeCall
(
bytes32
id
,
bytes32
predecessor
)
private
view
{
if
(
!
isOperationReady
(id)) {
revert
TimelockUnexpectedOperationState
(id,
_encodeStateBitmap
(OperationState.Ready));
}
if
(predecessor
!=
bytes32
(
0
)
&&
!
isOperationDone
(predecessor)) {
revert
TimelockUnexecutedPredecessor
(predecessor);
}
}
/**
* @dev Checks after execution of an operation's calls.
*/
function
_afterCall
(
bytes32
id
)
private
{
if
(
!
isOperationReady
(id)) {
revert
TimelockUnexpectedOperationState
(id,
_encodeStateBitmap
(OperationState.Ready));
}
_timestamps[id]
=
DONE_TIMESTAMP;
}
/**
* @dev Changes the minimum timelock duration for future operations.
*
* Emits a {MinDelayChange} event.
*
* Requirements:
*
* - the caller must be the timelock itself. This can only be achieved by scheduling and later executing
* an operation where the timelock is the target and the data is the ABI-encoded call to this function.
*/
function
updateDelay
(
uint256
newDelay
)
public
virtual
{
address
sender
=
_msgSender
();
if
(sender
!=
address
(
this
)) {
revert
TimelockUnauthorizedCaller
(sender);
}
emit
MinDelayChange
(_minDelay, newDelay);
_minDelay
=
newDelay;
}
/**
* @dev Encodes a `OperationState` into a `bytes32` representation where each bit enabled corresponds to
* the underlying position in the `OperationState` enum. For example:
*
* 0x000...1000
*   ^^^^^^----- ...
*         ^---- Done
*          ^--- Ready
*           ^-- Waiting
*            ^- Unset
*/
function
_encodeStateBitmap
(OperationState
operationState
)
internal
pure
returns
(
bytes32
) {
return
bytes32
(
1
<<
uint8
(operationState));
}
}
You can’t perform that action at this time.