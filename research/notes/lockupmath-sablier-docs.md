---
title: LockupMath | Sablier Docs
id: lockupmath-sablier-docs
tags:
- sablier
created: '2026-10-24T11:28:56.436993Z'
source: https://docs.sablier.com/reference/lockup/contracts/libraries/library.LockupMath
source_domain: docs.sablier.com
fetched_at: '2026-10-24T11:28:56.435890Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

LockupMath | Sablier Docs
Skip to main content
Copy for LLM
On this page
Git Source
Title:
LockupMath
Provides functions for calculating the streamed amounts in Lockup streams. Note that 'streamed' is synonymous with
'vested'.
Functions
​
calculateStreamedAmountLD
​
Calculates the streamed amount of LD streams.
The LD streaming model uses the following distribution function:
f
(
x
)
=
x
e
x
p
⋅
c
s
a
+
Σ
(
e
s
a
)
f(x) = x^{exp} \cdot csa + \Sigma(esa)
f
(
x
)
=
x
e
x
p
⋅
cs
a
+
Σ
(
es
a
)
Where:
x
x
x
is the elapsed time divided by the total duration of the current segment.
e
x
p
exp
e
x
p
is the current segment exponent.
c
s
a
csa
cs
a
is the current segment amount.
Σ
(
e
s
a
)
\Sigma(esa)
Σ
(
es
a
)
is the sum of all streamed segments' amounts. Notes:
Normalization to 18 decimals is not needed because there is no mix of amounts with different decimals.
The stream's start time must be in the past so that the calculations below do not overflow.
The stream's end time must be in the future so that the loop below does not panic with an "index out of bounds"
error. Assumptions:
The sum of all segment amounts does not overflow uint128 and equals the deposited amount.
The first segment's timestamp is greater than the start time.
The last segment's timestamp equals the end time.
The segment timestamps are arranged in ascending order.
```
function calculateStreamedAmountLD(    uint128 depositedAmount,    uint40 endTime,    LockupDynamic.Segment[] calldata segments,    uint40 startTime,    uint128 withdrawnAmount)    external    view    returns (uint128);
```
calculateStreamedAmountLL
​
Calculates the streamed amount of LL streams.
The LL streaming model uses the following distribution function:
f
(
x
)
=
{
s
if block timestamp
<
cliff time
x
⋅
s
a
+
s
+
c
if block timestamp
≥
cliff time
f(x) = \begin{cases} s & \text{if block timestamp} < \text{cliff time} \\ x \cdot sa + s + c & \text{if block timestamp} \geq \text{cliff time} \end{cases}
f
(
x
)
=
{
s
x
⋅
s
a
+
s
+
c
​
if block timestamp
<
cliff time
if block timestamp
≥
cliff time
​
Where:
s
a
sa
s
a
is the streamable amount, i.e. deposited amount minus unlock amounts' sum.
s
s
s
is the start unlock amount.
c
c
c
is the cliff unlock amount.
x
x
x
is the elapsed time percentage with discrete unlocks:
x
=
⌊
time elapsed
/
granularity
⌋
⋅
granularity
streamable time
x = \frac{\lfloor \text{time elapsed} / \text{granularity} \rfloor \cdot \text{granularity}}{\text{streamable time}}
x
=
streamable time
⌊
time elapsed
/
granularity
⌋
⋅
granularity
​
The floor division in the numerator creates discrete unlock steps at every granularity seconds. Assumptions:
The sum of the unlock amounts (start and cliff) does not overflow uint128 and is less than or equal to the deposit
amount.
The start time is before the end time.
If the cliff time is not zero, it is after the start time and before the end time.
Granularity is less than or equal to the streamable range.
Granularity is not zero.
```
function calculateStreamedAmountLL(    uint40 cliffTime,    uint128 depositedAmount,    uint40 endTime,    uint40 granularity,    uint40 startTime,    LockupLinear.UnlockAmounts calldata unlockAmounts,    uint128 withdrawnAmount)    external    view    returns (uint128);
```
calculateStreamedAmountLPG
​
Calculates the streamed amount of LPG streams.
The LPG streaming model uses all-or-nothing unlock based on price threshold:
f
(
x
)
=
{
deposited
if block timestamp
≥
end time or latest price
≥
target price
0
otherwise
f(x) = \begin{cases} \text{deposited} & \text{if block timestamp} \geq \text{end time or latest price} \geq \text{target price} \\ 0 & \text{otherwise} \end{cases}
f
(
x
)
=
{
deposited
0
​
if block timestamp
≥
end time or latest price
≥
target price
otherwise
​
Assumptions:
The stream is not canceled.
The oracle is assumed to be returning the correct price.
```
function calculateStreamedAmountLPG(    uint128 deposited,    uint40 endTime,    LockupPriceGated.UnlockParams memory unlockParams)    external    view    returns (uint128);
```
calculateStreamedAmountLT
​
Calculates the streamed amount of LT streams.
The LT streaming model uses the following distribution function:
f
(
x
)
=
Σ
(
e
t
a
)
f(x) = \Sigma(eta)
f
(
x
)
=
Σ
(
e
t
a
)
Where:
Σ
(
e
t
a
)
\Sigma(eta)
Σ
(
e
t
a
)
is the sum of all streamed tranches' amounts. Assumptions:
The sum of all tranche amounts does not overflow uint128, and equals the deposited amount.
The first tranche's timestamp is greater than the start time.
The last tranche's timestamp equals the end time.
The tranche timestamps are arranged in ascending order.
```
function calculateStreamedAmountLT(    uint128 depositedAmount,    uint40 endTime,    uint40 startTime,    LockupTranched.Tranche[] calldata tranches)    external    view    returns (uint128);
```
Functions
calculateStreamedAmountLD
calculateStreamedAmountLL
calculateStreamedAmountLPG
calculateStreamedAmountLT