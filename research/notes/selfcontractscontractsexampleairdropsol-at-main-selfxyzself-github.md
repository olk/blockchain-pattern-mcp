---
title: self/contracts/contracts/example/Airdrop.sol at main · selfxyz/self · GitHub
id: selfcontractscontractsexampleairdropsol-at-main-selfxyzself-github
tags:
- merkle
created: '2026-10-24T10:36:44.751904Z'
source: https://github.com/selfxyz/self/blob/main/contracts/contracts/example/Airdrop.sol
source_domain: github.com
fetched_at: '2026-10-24T10:36:44.750414Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

self/contracts/contracts/example/Airdrop.sol at main · selfxyz/self · GitHub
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
Airdrop.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
307 lines (251 loc) · 11.2 KB
main
/
Airdrop.sol
Copy path
Top
File metadata and controls
Code
Blame
307 lines (251 loc) · 11.2 KB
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
// SPDX-License-Identifier: MIT
pragma solidity
0.8.28
;
import
{
IERC20
, SafeERC20}
from
"
@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol
"
;
import
{MerkleProof}
from
"
@openzeppelin/contracts/utils/cryptography/MerkleProof.sol
"
;
import
{Ownable}
from
"
@openzeppelin/contracts/access/Ownable.sol
"
;
import
{ISelfVerificationRoot}
from
"
../interfaces/ISelfVerificationRoot.sol
"
;
import
{CircuitAttributeHandlerV2}
from
"
../libraries/CircuitAttributeHandlerV2.sol
"
;
import
{SelfVerificationRoot}
from
"
../abstract/SelfVerificationRoot.sol
"
;
/**
* @title Airdrop V2 (Experimental)
* @notice This contract manages an airdrop campaign by verifying user registrations with zero‐knowledge proofs
*         supporting both E-Passport and EU ID Card attestations, and distributing ERC20 tokens.
*         It is provided for testing and demonstration purposes only.
*         **WARNING:** This contract has not been audited and is NOT intended for production use.
* @dev Inherits from SelfVerificationRoot V2 for registration logic and Ownable for administrative control.
*/
contract
Airdrop
is
SelfVerificationRoot
,
Ownable
{
using
SafeERC20
for
IERC20
;
// ====================================================
// Storage Variables
// ====================================================
/// @notice ERC20 token to be airdropped.
IERC20
public
immutable
token;
/// @notice Merkle root used to validate airdrop claims.
bytes32
public
merkleRoot;
/// @notice Tracks addresses that have claimed tokens.
mapping
(
address
=>
bool
)
public
claimed;
/// @notice Indicates whether the registration phase is active.
bool
public
isRegistrationOpen;
/// @notice Indicates whether the claim phase is active.
bool
public
isClaimOpen;
/// @notice Maps nullifiers to user identifiers for registration tracking
mapping
(
uint256
nullifier
=
>
uint256
userIdentifier
)
internal
_nullifierToUserIdentifier;
/// @notice Maps user identifiers to registration status
mapping
(
uint256
userIdentifier
=
>
bool
registered
)
internal
_registeredUserIdentifiers;
/// @notice Verification config ID for identity verification
bytes32
public
verificationConfigId;
// ====================================================
// Errors
// ====================================================
/// @notice Reverts when an invalid Merkle proof is provided.
error
InvalidProof
();
/// @notice Reverts when a user attempts to claim tokens more than once.
error
AlreadyClaimed
();
/// @notice Reverts when an unregistered address attempts to claim tokens.
error
NotRegistered
(
address
nonRegisteredAddress
);
/// @notice Reverts when registration is attempted while the registration phase is closed.
error
RegistrationNotOpen
();
/// @notice Reverts when a claim attempt is made while registration is still open.
error
RegistrationNotClosed
();
/// @notice Reverts when a claim is attempted while claiming is not enabled.
error
ClaimNotOpen
();
/// @notice Reverts when an invalid user identifier is provided.
error
InvalidUserIdentifier
();
/// @notice Reverts when a user identifier has already been registered
error
UserIdentifierAlreadyRegistered
();
/// @notice Reverts when a nullifier has already been registered
error
RegisteredNullifier
();
// ====================================================
// Events
// ====================================================
/// @notice Emitted when a user successfully claims tokens.
/// @param index The index of the claim in the Merkle tree.
/// @param account The address that claimed tokens.
/// @param amount The amount of tokens claimed.
event
Claimed
(
uint256
index
,
address
account
,
uint256
amount
);
/// @notice Emitted when the registration phase is opened.
event
RegistrationOpen
();
/// @notice Emitted when the registration phase is closed.
event
RegistrationClose
();
/// @notice Emitted when the claim phase is opened.
event
ClaimOpen
();
/// @notice Emitted when the claim phase is closed.
event
ClaimClose
();
/// @notice Emitted when a user identifier is registered.
event
UserIdentifierRegistered
(
uint256
indexed
registeredUserIdentifier
,
uint256
indexed
nullifier
);
/// @notice Emitted when the Merkle root is updated.
event
MerkleRootUpdated
(
bytes32
newMerkleRoot
);
// ====================================================
// Constructor
// ====================================================
/**
* @notice Constructor for the experimental Airdrop V2 contract.
* @dev Initializes the airdrop parameters, zero-knowledge verification configuration,
*      and sets the ERC20 token to be distributed. Supports both E-Passport and EUID attestations.
* @param identityVerificationHubAddress The address of the Identity Verification Hub V2.
* @param scopeSeed The scope seed string to be hashed with contract address.
* @param tokenAddress The address of the ERC20 token for airdrop.
*/
constructor
(
address
identityVerificationHubAddress
,
string
memory
scopeSeed
,
address
tokenAddress
)
SelfVerificationRoot
(identityVerificationHubAddress, scopeSeed)
Ownable
(
_msgSender
()) {
token
=
IERC20
(tokenAddress);
}
// ====================================================
// External/Public Functions
// ====================================================
/**
* @notice Sets the Merkle root for claim validation.
* @dev Only callable by the contract owner.
* @param newMerkleRoot The new Merkle root.
*/
function
setMerkleRoot
(
bytes32
newMerkleRoot
)
external
onlyOwner {
merkleRoot
=
newMerkleRoot;
emit
MerkleRootUpdated
(newMerkleRoot);
}
/**
* @notice Opens the registration phase for users.
* @dev Only callable by the contract owner.
*/
function
openRegistration
()
external
onlyOwner {
isRegistrationOpen
=
true
;
emit
RegistrationOpen
();
}
/**
* @notice Closes the registration phase.
* @dev Only callable by the contract owner.
*/
function
closeRegistration
()
external
onlyOwner {
isRegistrationOpen
=
false
;
emit
RegistrationClose
();
}
/**
* @notice Opens the claim phase, allowing registered users to claim tokens.
* @dev Only callable by the contract owner.
*/
function
openClaim
()
external
onlyOwner {
isClaimOpen
=
true
;
emit
ClaimOpen
();
}
/**
* @notice Closes the claim phase.
* @dev Only callable by the contract owner.
*/
function
closeClaim
()
external
onlyOwner {
isClaimOpen
=
false
;
emit
ClaimClose
();
}
/**
* @notice Retrieves the expected proof scope.
* @return The scope value used for registration verification.
*/
function
getScope
()
external
view
returns
(
uint256
) {
return
_scope;
}
/**
* @notice Sets the verification config ID
* @dev Only callable by the contract owner
* @param configId The verification config ID to set
*/
function
setConfigId
(
bytes32
configId
)
external
onlyOwner {
verificationConfigId
=
configId;
}
/**
* @notice Generates a configId for the user
* @dev Override of the SelfVerificationRoot virtual function
* @param destinationChainId The destination chain ID
* @param userIdentifier The user identifier
* @param userDefinedData The user defined data
* @return The stored verification config ID
*/
function
getConfigId
(
bytes32
destinationChainId
,
bytes32
userIdentifier
,
bytes
memory
userDefinedData
)
public
view
override
returns
(
bytes32
) {
return
verificationConfigId;
}
/**
* @notice Checks if a given address is registered.
* @param registeredAddress The address to check.
* @return True if the address is registered, false otherwise.
*/
function
isRegistered
(
address
registeredAddress
)
external
view
returns
(
bool
) {
return
_registeredUserIdentifiers[
uint256
(
uint160
(registeredAddress))];
}
/**
* @notice Allows a registered user to claim their tokens.
* @dev Reverts if registration is still open, if claiming is disabled, if already claimed,
*      or if the sender is not registered. Also validates the claim using a Merkle proof.
* @param index The index of the claim in the Merkle tree.
* @param amount The amount of tokens to be claimed.
* @param merkleProof The Merkle proof verifying the claim.
*/
function
claim
(
uint256
index
,
uint256
amount
,
bytes32
[]
memory
merkleProof
)
external
{
if
(isRegistrationOpen) {
revert
RegistrationNotClosed
();
}
if
(
!
isClaimOpen) {
revert
ClaimNotOpen
();
}
if
(claimed[
msg
.
sender
]) {
revert
AlreadyClaimed
();
}
if
(
!
_registeredUserIdentifiers[
uint256
(
uint160
(
msg
.
sender
))]) {
revert
NotRegistered
(
msg
.
sender
);
}
// Verify the Merkle proof.
bytes32
node
=
keccak256
(
abi.encodePacked
(index,
msg
.
sender
, amount));
if
(
!
MerkleProof.
verify
(merkleProof, merkleRoot, node))
revert
InvalidProof
();
// Mark as claimed and transfer tokens.
_setClaimed
();
token.
safeTransfer
(
msg
.
sender
, amount);
emit
Claimed
(index,
msg
.
sender
, amount);
}
// ====================================================
// Override Functions from SelfVerificationRoot
// ====================================================
/**
* @notice Hook called after successful verification - handles user registration
* @dev Validates registration conditions and registers the user for both E-Passport and EUID attestations
* @param output The verification output containing user data
*/
function
customVerificationHook
(
ISelfVerificationRoot.GenericDiscloseOutputV2
memory
output
,
bytes
memory
/* userData */
)
internal
override
{
// Check if registration is open
if
(
!
isRegistrationOpen) {
revert
RegistrationNotOpen
();
}
// Check if nullifier has already been registered
if
(_nullifierToUserIdentifier[output.nullifier]
!=
0
) {
revert
RegisteredNullifier
();
}
// Check if user identifier is valid
if
(output.userIdentifier
==
0
) {
revert
InvalidUserIdentifier
();
}
// Check if user identifier has already been registered
if
(_registeredUserIdentifiers[output.userIdentifier]) {
revert
UserIdentifierAlreadyRegistered
();
}
_nullifierToUserIdentifier[output.nullifier]
=
output.userIdentifier;
_registeredUserIdentifiers[output.userIdentifier]
=
true
;
// Emit registration event
emit
UserIdentifierRegistered
(output.userIdentifier, output.nullifier);
}
// ====================================================
// Internal Functions
// ====================================================
/**
* @notice Internal function to mark the caller as having claimed their tokens.
* @dev Updates the claimed mapping.
*/
function
_setClaimed
()
internal
{
claimed[
msg
.
sender
]
=
true
;
}
}
You can’t perform that action at this time.