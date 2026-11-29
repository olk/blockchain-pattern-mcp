---
title: ibc-go/testing/values.go at main · cosmos/ibc-go · GitHub
id: ibc-gotestingvaluesgo-at-main-cosmosibc-go-github
tags:
- light-client
created: '2026-10-24T10:31:17.639512Z'
source: https://github.com/cosmos/ibc-go/blob/main/testing/values.go
source_domain: github.com
fetched_at: '2026-10-24T10:31:17.638500Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

ibc-go/testing/values.go at main · cosmos/ibc-go · GitHub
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
main
/
values.go
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
81 lines (61 loc) · 2.63 KB
main
/
values.go
Copy path
Top
File metadata and controls
Code
Blame
81 lines (61 loc) · 2.63 KB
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
// SPDX-License-Identifier: Apache-2.0
/*
This file contains the variables, constants, and default values
used in the testing package and commonly defined in tests.
*/
package
ibctesting
import
(
"time"
sdkmath
"cosmossdk.io/math"
sdk
"github.com/cosmos/cosmos-sdk/types"
"github.com/cometbft/cometbft/crypto/tmhash"
ibctransfertypes
"github.com/cosmos/ibc-go/v11/modules/apps/transfer/types"
connectiontypes
"github.com/cosmos/ibc-go/v11/modules/core/03-connection/types"
commitmenttypes
"github.com/cosmos/ibc-go/v11/modules/core/23-commitment/types"
ibctm
"github.com/cosmos/ibc-go/v11/modules/light-clients/07-tendermint"
"github.com/cosmos/ibc-go/v11/testing/mock"
)
const
(
FirstClientID
=
"07-tendermint-0"
SecondClientID
=
"07-tendermint-1"
FirstChannelID
=
"channel-0"
SecondChannelID
=
"channel-1"
FirstConnectionID
=
"connection-0"
SecondConnectionID
=
"connection-1"
// Default params constants used to create a TM client
TrustingPeriod
time.
Duration
=
time
.
Hour
*
24
*
7
*
2
UnbondingPeriod
time.
Duration
=
time
.
Hour
*
24
*
7
*
3
MaxClockDrift
time.
Duration
=
time
.
Second
*
10
DefaultDelayPeriod
uint64
=
0
DefaultChannelVersion
=
mock
.
Version
InvalidID
=
"IDisInvalid"
// Application Ports
TransferPort
=
ibctransfertypes
.
ModuleName
MockPort
=
mock
.
ModuleName
// used for testing proposals
Title
=
"title"
Description
=
"description"
// character set used for generating a random string in GenerateString
charset
=
"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
)
var
(
DefaultOpenInitVersion
*
connectiontypes.
Version
// DefaultTrustLevel sets params variables used to create a TM client
DefaultTrustLevel
=
ibctm
.
DefaultTrustLevel
DefaultTimeoutTimestampDelta
=
uint64
(
time
.
Hour
.
Nanoseconds
())
DefaultCoinAmount
=
sdkmath
.
NewInt
(
100
)
TestAccAddress
=
"cosmos17dtl0mjt3t77kpuhg2edqzjpszulwhgzuj9ljs"
TestCoin
=
sdk
.
NewCoin
(
sdk
.
DefaultBondDenom
,
DefaultCoinAmount
)
SecondaryDenom
=
"ufoo"
SecondaryTestCoin
=
sdk
.
NewCoin
(
SecondaryDenom
,
DefaultCoinAmount
)
TestCoins
=
sdk
.
NewCoins
(
TestCoin
,
SecondaryTestCoin
)
UpgradePath
=
[]
string
{
"upgrade"
,
"upgradedIBCState"
}
ConnectionVersion
=
connectiontypes
.
GetCompatibleVersions
()[
0
]
MockAcknowledgement
=
mock
.
MockAcknowledgement
.
Acknowledgement
()
MockPacketData
=
mock
.
MockPacketData
MockFailPacketData
=
mock
.
MockFailPacketData
prefix
=
commitmenttypes
.
NewMerklePrefix
([]
byte
(
"ibc"
))
// unusedHash is a placeholder hash used for testing.
unusedHash
=
tmhash
.
Sum
([]
byte
{
0x00
})
MerklePath
=
commitmenttypes
.
NewMerklePath
([]
byte
(
"ibc"
), []
byte
(
""
))
)
You can’t perform that action at this time.