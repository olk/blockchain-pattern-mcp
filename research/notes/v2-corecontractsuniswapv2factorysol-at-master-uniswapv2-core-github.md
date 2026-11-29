---
title: v2-core/contracts/UniswapV2Factory.sol at master · Uniswap/v2-core · GitHub
id: v2-corecontractsuniswapv2factorysol-at-master-uniswapv2-core-github
tags:
- smart-contract
created: '2026-10-24T11:19:17.411494Z'
source: https://github.com/Uniswap/v2-core/blob/master/contracts/UniswapV2Factory.sol
source_domain: github.com
fetched_at: '2026-10-24T11:19:17.410159Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

v2-core/contracts/UniswapV2Factory.sol at master · Uniswap/v2-core · GitHub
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
UniswapV2Factory.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
49 lines (40 loc) · 1.82 KB
master
/
UniswapV2Factory.sol
Copy path
Top
File metadata and controls
Code
Blame
49 lines (40 loc) · 1.82 KB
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
pragma solidity
=
0.5.16
;
import
'
./interfaces/IUniswapV2Factory.sol
'
;
import
'
./UniswapV2Pair.sol
'
;
contract
UniswapV2Factory
is
IUniswapV2Factory
{
address
public
feeTo;
address
public
feeToSetter;
mapping
(
address
=>
mapping
(
address
=>
address
))
public
getPair;
address
[]
public
allPairs;
event
PairCreated
(
address
indexed
token0
,
address
indexed
token1
,
address
pair
,
uint
);
constructor
(
address
_feeToSetter
)
public
{
feeToSetter
=
_feeToSetter;
}
function
allPairsLength
()
external
view
returns
(
uint
) {
return
allPairs.
length
;
}
function
createPair
(
address
tokenA
,
address
tokenB
)
external
returns
(
address
pair
) {
require
(tokenA
!=
tokenB,
'
UniswapV2: IDENTICAL_ADDRESSES
'
);
(
address
token0
,
address
token1
)
=
tokenA
<
tokenB
?
(tokenA, tokenB)
:
(tokenB, tokenA);
require
(token0
!=
address
(
0
),
'
UniswapV2: ZERO_ADDRESS
'
);
require
(getPair[token0][token1]
==
address
(
0
),
'
UniswapV2: PAIR_EXISTS
'
);
// single check is sufficient
bytes
memory
bytecode
=
type
(UniswapV2Pair).creationCode;
bytes32
salt
=
keccak256
(
abi.encodePacked
(token0, token1));
assembly
{
pair
:=
create2
(
0
,
add
(bytecode,
32
),
mload
(bytecode), salt)
}
IUniswapV2Pair
(pair).
initialize
(token0, token1);
getPair[token0][token1]
=
pair;
getPair[token1][token0]
=
pair;
// populate mapping in the reverse direction
allPairs.
push
(pair);
emit
PairCreated
(token0, token1, pair, allPairs.
length
);
}
function
setFeeTo
(
address
_feeTo
)
external
{
require
(
msg
.
sender
==
feeToSetter,
'
UniswapV2: FORBIDDEN
'
);
feeTo
=
_feeTo;
}
function
setFeeToSetter
(
address
_feeToSetter
)
external
{
require
(
msg
.
sender
==
feeToSetter,
'
UniswapV2: FORBIDDEN
'
);
feeToSetter
=
_feeToSetter;
}
}
You can’t perform that action at this time.