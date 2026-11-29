---
title: masterchef/contracts/MasterChefV2.sol at 4153a98c34e06ee3c373fcff566d1048dcd01666
  · sushiswap/masterchef · GitHub
id: masterchefcontractsmasterchefv2sol-at-4153a98c34e06ee3c373fcff566d1048dcd01666-s
tags:
- staking
created: '2026-10-24T11:22:47.194975Z'
source: https://github.com/sushiswap/masterchef/blob/4153a98c34e06ee3c373fcff566d1048dcd01666/contracts/MasterChefV2.sol
source_domain: github.com
fetched_at: '2026-10-24T11:22:47.193001Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

masterchef/contracts/MasterChefV2.sol at 4153a98c34e06ee3c373fcff566d1048dcd01666 · sushiswap/masterchef · GitHub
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
4153a98c34e06ee3c373fcff566d1048dcd01666
/
MasterChefV2.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
328 lines (280 loc) · 14.7 KB
4153a98
/
MasterChefV2.sol
Copy path
Top
File metadata and controls
Code
Blame
328 lines (280 loc) · 14.7 KB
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
// SPDX-License-Identifier: MIT
pragma solidity
0.6.12
;
pragma experimental
ABIEncoderV2;
import
"
@boringcrypto/boring-solidity/contracts/libraries/BoringMath.sol
"
;
import
"
@boringcrypto/boring-solidity/contracts/BoringBatchable.sol
"
;
import
"
@boringcrypto/boring-solidity/contracts/BoringOwnable.sol
"
;
import
"
./libraries/SignedSafeMath.sol
"
;
import
"
./interfaces/IRewarder.sol
"
;
import
"
./interfaces/IMasterChef.sol
"
;
interface
IMigratorChef
{
// Take the current LP token address and return the new LP token address.
// Migrator should have full access to the caller's LP token.
function
migrate
(
IERC20
token
)
external
returns
(
IERC20
);
}
/// @notice The (older) MasterChef contract gives out a constant number of SUSHI tokens per block.
/// It is the only address with minting rights for SUSHI.
/// The idea for this MasterChef V2 (MCV2) contract is therefore to be the owner of a dummy token
/// that is deposited into the MasterChef V1 (MCV1) contract.
/// The allocation point for this pool on MCV1 is the total allocation point for all pools that receive double incentives.
contract
MasterChefV2
is
BoringOwnable
,
BoringBatchable
{
using
BoringMath
for
uint256
;
using
BoringMath128
for
uint128
;
using
BoringERC20
for
IERC20
;
using
SignedSafeMath
for
int256
;
/// @notice Info of each MCV2 user.
/// `amount` LP token amount the user has provided.
/// `rewardDebt` The amount of SUSHI entitled to the user.
struct
UserInfo
{
uint256
amount;
int256
rewardDebt;
}
/// @notice Info of each MCV2 pool.
/// `allocPoint` The amount of allocation points assigned to the pool.
/// Also known as the amount of SUSHI to distribute per block.
struct
PoolInfo
{
uint128
accSushiPerShare;
uint64
lastRewardBlock;
uint64
allocPoint;
}
/// @notice Address of MCV1 contract.
IMasterChef
public
immutable
MASTER_CHEF;
/// @notice Address of SUSHI contract.
IERC20
public
immutable
SUSHI;
/// @notice The index of MCV2 master pool in MCV1.
uint256
public
immutable
MASTER_PID;
// @notice The migrator contract. It has a lot of power. Can only be set through governance (owner).
IMigratorChef
public
migrator;
/// @notice Info of each MCV2 pool.
PoolInfo[]
public
poolInfo;
/// @notice Address of the LP token for each MCV2 pool.
IERC20
[]
public
lpToken;
/// @notice Address of each `IRewarder` contract in MCV2.
IRewarder[]
public
rewarder;
/// @notice Info of each user that stakes LP tokens.
mapping
(
uint256
=>
mapping
(
address
=>
UserInfo))
public
userInfo;
/// @dev Total allocation points. Must be the sum of all allocation points in all pools.
uint256
public
totalAllocPoint;
uint256
private constant
MASTERCHEF_SUSHI_PER_BLOCK
=
1e20
;
uint256
private constant
ACC_SUSHI_PRECISION
=
1e12
;
event
Deposit
(
address
indexed
user
,
uint256
indexed
pid
,
uint256
amount
,
address
indexed
to
);
event
Withdraw
(
address
indexed
user
,
uint256
indexed
pid
,
uint256
amount
,
address
indexed
to
);
event
EmergencyWithdraw
(
address
indexed
user
,
uint256
indexed
pid
,
uint256
amount
,
address
indexed
to
);
event
Harvest
(
address
indexed
user
,
uint256
indexed
pid
,
uint256
amount
);
event
LogPoolAddition
(
uint256
indexed
pid
,
uint256
allocPoint
,
IERC20
indexed
lpToken
, IRewarder
indexed
rewarder
);
event
LogSetPool
(
uint256
indexed
pid
,
uint256
allocPoint
, IRewarder
indexed
rewarder
,
bool
overwrite
);
event
LogUpdatePool
(
uint256
indexed
pid
,
uint64
lastRewardBlock
,
uint256
lpSupply
,
uint256
accSushiPerShare
);
event
LogInit
();
/// @param _MASTER_CHEF The SushiSwap MCV1 contract address.
/// @param _sushi The SUSHI token contract address.
/// @param _MASTER_PID The pool ID of the dummy token on the base MCV1 contract.
constructor
(IMasterChef
_MASTER_CHEF
,
IERC20
_sushi
,
uint256
_MASTER_PID
)
public
{
MASTER_CHEF
=
_MASTER_CHEF;
SUSHI
=
_sushi;
MASTER_PID
=
_MASTER_PID;
}
/// @notice Deposits a dummy token to `MASTER_CHEF` MCV1. This is required because MCV1 holds the minting rights for SUSHI.
/// Any balance of transaction sender in `dummyToken` is transferred.
/// The allocation point for the pool on MCV1 is the total allocation point for all pools that receive double incentives.
/// @param dummyToken The address of the ERC-20 token to deposit into MCV1.
function
init
(
IERC20
dummyToken
)
external
{
uint256
balance
=
dummyToken.
balanceOf
(
msg
.
sender
);
require
(balance
!=
0
,
"
MasterChefV2: Balance must exceed 0
"
);
dummyToken.
safeTransferFrom
(
msg
.
sender
,
address
(
this
), balance);
dummyToken.
approve
(
address
(MASTER_CHEF), balance);
MASTER_CHEF.
deposit
(MASTER_PID, balance);
emit
LogInit
();
}
/// @notice Returns the number of MCV2 pools.
function
poolLength
()
public
view
returns
(
uint256
pools
) {
pools
=
poolInfo.
length
;
}
/// @notice Add a new LP to the pool. Can only be called by the owner.
/// DO NOT add the same LP token more than once. Rewards will be messed up if you do.
/// @param allocPoint AP of the new pool.
/// @param _lpToken Address of the LP ERC-20 token.
/// @param _rewarder Address of the rewarder delegate.
function
add
(
uint256
allocPoint
,
IERC20
_lpToken
, IRewarder
_rewarder
)
public
onlyOwner {
uint256
lastRewardBlock
=
block
.
number
;
totalAllocPoint
=
totalAllocPoint.
add
(allocPoint);
lpToken.
push
(_lpToken);
rewarder.
push
(_rewarder);
poolInfo.
push
(
PoolInfo
({
allocPoint: allocPoint.
to64
(),
lastRewardBlock: lastRewardBlock.
to64
(),
accSushiPerShare:
0
}));
emit
LogPoolAddition
(lpToken.
length
.
sub
(
1
), allocPoint, _lpToken, _rewarder);
}
/// @notice Update the given pool's SUSHI allocation point and `IRewarder` contract. Can only be called by the owner.
/// @param _pid The index of the pool. See `poolInfo`.
/// @param _allocPoint New AP of the pool.
/// @param _rewarder Address of the rewarder delegate.
/// @param overwrite True if _rewarder should be `set`. Otherwise `_rewarder` is ignored.
function
set
(
uint256
_pid
,
uint256
_allocPoint
, IRewarder
_rewarder
,
bool
overwrite
)
public
onlyOwner {
totalAllocPoint
=
totalAllocPoint.
sub
(poolInfo[_pid].allocPoint).
add
(_allocPoint);
poolInfo[_pid].allocPoint
=
_allocPoint.
to64
();
if
(overwrite) { rewarder[_pid]
=
_rewarder; }
emit
LogSetPool
(_pid, _allocPoint, overwrite
?
_rewarder
:
rewarder[_pid], overwrite);
}
/// @notice Set the `migrator` contract. Can only be called by the owner.
/// @param _migrator The contract address to set.
function
setMigrator
(IMigratorChef
_migrator
)
public
onlyOwner {
migrator
=
_migrator;
}
/// @notice Migrate LP token to another LP contract through the `migrator` contract.
/// @param _pid The index of the pool. See `poolInfo`.
function
migrate
(
uint256
_pid
)
public
{
require
(
address
(migrator)
!=
address
(
0
),
"
MasterChefV2: no migrator set
"
);
IERC20
_lpToken
=
lpToken[_pid];
uint256
bal
=
_lpToken.
balanceOf
(
address
(
this
));
_lpToken.
approve
(
address
(migrator), bal);
IERC20
newLpToken
=
migrator.
migrate
(_lpToken);
require
(bal
==
newLpToken.
balanceOf
(
address
(
this
)),
"
MasterChefV2: migrated balance must match
"
);
lpToken[_pid]
=
newLpToken;
}
/// @notice View function to see pending SUSHI on frontend.
/// @param _pid The index of the pool. See `poolInfo`.
/// @param _user Address of user.
/// @return pending SUSHI reward for a given user.
function
pendingSushi
(
uint256
_pid
,
address
_user
)
external
view
returns
(
uint256
pending
) {
PoolInfo
memory
pool
=
poolInfo[_pid];
UserInfo
storage
user
=
userInfo[_pid][_user];
uint256
accSushiPerShare
=
pool.accSushiPerShare;
uint256
lpSupply
=
lpToken[_pid].
balanceOf
(
address
(
this
));
if
(
block
.
number
>
pool.lastRewardBlock
&&
lpSupply
!=
0
) {
uint256
blocks
=
block
.
number
.
sub
(pool.lastRewardBlock);
uint256
sushiReward
=
blocks.
mul
(
sushiPerBlock
()).
mul
(pool.allocPoint)
/
totalAllocPoint;
accSushiPerShare
=
accSushiPerShare.
add
(sushiReward.
mul
(ACC_SUSHI_PRECISION)
/
lpSupply);
}
pending
=
int256
(user.amount.
mul
(accSushiPerShare)
/
ACC_SUSHI_PRECISION).
sub
(user.rewardDebt).
toUInt256
();
}
/// @notice Update reward variables for all pools. Be careful of gas spending!
/// @param pids Pool IDs of all to be updated. Make sure to update all active pools.
function
massUpdatePools
(
uint256
[]
calldata
pids
)
external
{
uint256
len
=
pids.
length
;
for
(
uint256
i
=
0
; i
<
len;
++
i) {
updatePool
(pids[i]);
}
}
/// @notice Calculates and returns the `amount` of SUSHI per block.
function
sushiPerBlock
()
public
view
returns
(
uint256
amount
) {
amount
=
uint256
(MASTERCHEF_SUSHI_PER_BLOCK)
.
mul
(MASTER_CHEF.
poolInfo
(MASTER_PID).allocPoint)
/
MASTER_CHEF.
totalAllocPoint
();
}
/// @notice Update reward variables of the given pool.
/// @param pid The index of the pool. See `poolInfo`.
/// @return pool Returns the pool that was updated.
function
updatePool
(
uint256
pid
)
public
returns
(PoolInfo
memory
pool
) {
pool
=
poolInfo[pid];
if
(
block
.
number
>
pool.lastRewardBlock) {
uint256
lpSupply
=
lpToken[pid].
balanceOf
(
address
(
this
));
if
(lpSupply
>
0
) {
uint256
blocks
=
block
.
number
.
sub
(pool.lastRewardBlock);
uint256
sushiReward
=
blocks.
mul
(
sushiPerBlock
()).
mul
(pool.allocPoint)
/
totalAllocPoint;
pool.accSushiPerShare
=
pool.accSushiPerShare.
add
((sushiReward.
mul
(ACC_SUSHI_PRECISION)
/
lpSupply).
to128
());
}
pool.lastRewardBlock
=
block
.
number
.
to64
();
poolInfo[pid]
=
pool;
emit
LogUpdatePool
(pid, pool.lastRewardBlock, lpSupply, pool.accSushiPerShare);
}
}
/// @notice Deposit LP tokens to MCV2 for SUSHI allocation.
/// @param pid The index of the pool. See `poolInfo`.
/// @param amount LP token amount to deposit.
/// @param to The receiver of `amount` deposit benefit.
function
deposit
(
uint256
pid
,
uint256
amount
,
address
to
)
public
{
PoolInfo
memory
pool
=
updatePool
(pid);
UserInfo
storage
user
=
userInfo[pid][to];
// Effects
user.amount
=
user.amount.
add
(amount);
user.rewardDebt
=
user.rewardDebt.
add
(
int256
(amount.
mul
(pool.accSushiPerShare)
/
ACC_SUSHI_PRECISION));
// Interactions
IRewarder _rewarder
=
rewarder[pid];
if
(
address
(_rewarder)
!=
address
(
0
)) {
_rewarder.
onSushiReward
(pid, to, to,
0
, user.amount);
}
lpToken[pid].
safeTransferFrom
(
msg
.
sender
,
address
(
this
), amount);
emit
Deposit
(
msg
.
sender
, pid, amount, to);
}
/// @notice Withdraw LP tokens from MCV2.
/// @param pid The index of the pool. See `poolInfo`.
/// @param amount LP token amount to withdraw.
/// @param to Receiver of the LP tokens.
function
withdraw
(
uint256
pid
,
uint256
amount
,
address
to
)
public
{
PoolInfo
memory
pool
=
updatePool
(pid);
UserInfo
storage
user
=
userInfo[pid][
msg
.
sender
];
// Effects
user.rewardDebt
=
user.rewardDebt.
sub
(
int256
(amount.
mul
(pool.accSushiPerShare)
/
ACC_SUSHI_PRECISION));
user.amount
=
user.amount.
sub
(amount);
// Interactions
IRewarder _rewarder
=
rewarder[pid];
if
(
address
(_rewarder)
!=
address
(
0
)) {
_rewarder.
onSushiReward
(pid,
msg
.
sender
, to,
0
, user.amount);
}
lpToken[pid].
safeTransfer
(to, amount);
emit
Withdraw
(
msg
.
sender
, pid, amount, to);
}
/// @notice Harvest proceeds for transaction sender to `to`.
/// @param pid The index of the pool. See `poolInfo`.
/// @param to Receiver of SUSHI rewards.
function
harvest
(
uint256
pid
,
address
to
)
public
{
PoolInfo
memory
pool
=
updatePool
(pid);
UserInfo
storage
user
=
userInfo[pid][
msg
.
sender
];
int256
accumulatedSushi
=
int256
(user.amount.
mul
(pool.accSushiPerShare)
/
ACC_SUSHI_PRECISION);
uint256
_pendingSushi
=
accumulatedSushi.
sub
(user.rewardDebt).
toUInt256
();
// Effects
user.rewardDebt
=
accumulatedSushi;
// Interactions
if
(_pendingSushi
!=
0
) {
SUSHI.
safeTransfer
(to, _pendingSushi);
}
IRewarder _rewarder
=
rewarder[pid];
if
(
address
(_rewarder)
!=
address
(
0
)) {
_rewarder.
onSushiReward
( pid,
msg
.
sender
, to, _pendingSushi, user.amount);
}
emit
Harvest
(
msg
.
sender
, pid, _pendingSushi);
}
/// @notice Withdraw LP tokens from MCV2 and harvest proceeds for transaction sender to `to`.
/// @param pid The index of the pool. See `poolInfo`.
/// @param amount LP token amount to withdraw.
/// @param to Receiver of the LP tokens and SUSHI rewards.
function
withdrawAndHarvest
(
uint256
pid
,
uint256
amount
,
address
to
)
public
{
PoolInfo
memory
pool
=
updatePool
(pid);
UserInfo
storage
user
=
userInfo[pid][
msg
.
sender
];
int256
accumulatedSushi
=
int256
(user.amount.
mul
(pool.accSushiPerShare)
/
ACC_SUSHI_PRECISION);
uint256
_pendingSushi
=
accumulatedSushi.
sub
(user.rewardDebt).
toUInt256
();
// Effects
user.rewardDebt
=
accumulatedSushi.
sub
(
int256
(amount.
mul
(pool.accSushiPerShare)
/
ACC_SUSHI_PRECISION));
user.amount
=
user.amount.
sub
(amount);
// Interactions
SUSHI.
safeTransfer
(to, _pendingSushi);
IRewarder _rewarder
=
rewarder[pid];
if
(
address
(_rewarder)
!=
address
(
0
)) {
_rewarder.
onSushiReward
(pid,
msg
.
sender
, to, _pendingSushi, user.amount);
}
lpToken[pid].
safeTransfer
(to, amount);
emit
Withdraw
(
msg
.
sender
, pid, amount, to);
emit
Harvest
(
msg
.
sender
, pid, _pendingSushi);
}
/// @notice Harvests SUSHI from `MASTER_CHEF` MCV1 and pool `MASTER_PID` to this MCV2 contract.
function
harvestFromMasterChef
()
public
{
MASTER_CHEF.
deposit
(MASTER_PID,
0
);
}
/// @notice Withdraw without caring about rewards. EMERGENCY ONLY.
/// @param pid The index of the pool. See `poolInfo`.
/// @param to Receiver of the LP tokens.
function
emergencyWithdraw
(
uint256
pid
,
address
to
)
public
{
UserInfo
storage
user
=
userInfo[pid][
msg
.
sender
];
uint256
amount
=
user.amount;
user.amount
=
0
;
user.rewardDebt
=
0
;
IRewarder _rewarder
=
rewarder[pid];
if
(
address
(_rewarder)
!=
address
(
0
)) {
_rewarder.
onSushiReward
(pid,
msg
.
sender
, to,
0
,
0
);
}
// Note: transfer can fail or succeed if `amount` is zero.
lpToken[pid].
safeTransfer
(to, amount);
emit
EmergencyWithdraw
(
msg
.
sender
, pid, amount, to);
}
}
You can’t perform that action at this time.