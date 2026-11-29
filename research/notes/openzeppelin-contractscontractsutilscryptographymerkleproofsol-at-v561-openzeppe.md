---
title: openzeppelin-contracts/contracts/utils/cryptography/MerkleProof.sol at v5.6.1
  · OpenZeppelin/openzeppelin-contracts · GitHub
id: openzeppelin-contractscontractsutilscryptographymerkleproofsol-at-v561-openzeppe
tags:
- merkle
created: '2026-10-24T10:36:06.202767Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/v5.6.1/contracts/utils/cryptography/MerkleProof.sol
source_domain: github.com
fetched_at: '2026-10-24T10:36:06.201264Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/utils/cryptography/MerkleProof.sol at v5.6.1 · OpenZeppelin/openzeppelin-contracts · GitHub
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
v5.6.1
/
MerkleProof.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
510 lines (483 loc) · 24 KB
v5.6.1
/
MerkleProof.sol
Copy path
Top
File metadata and controls
Code
Blame
510 lines (483 loc) · 24 KB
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
471
472
473
474
475
476
477
478
479
480
481
482
483
484
485
486
487
488
489
490
491
492
493
494
495
496
497
498
499
500
501
502
503
504
505
506
507
508
509
510
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.6.0) (utils/cryptography/MerkleProof.sol)
// This file was procedurally generated from scripts/generate/templates/MerkleProof.js.
pragma solidity
^
0.8.20
;
import
{Hashes}
from
"
./Hashes.sol
"
;
/**
* @dev These functions deal with verification of Merkle Tree proofs.
*
* The tree and the proofs can be generated using our
* https://github.com/OpenZeppelin/merkle-tree[JavaScript library].
* You will find a quickstart guide in the readme.
*
* WARNING: You should avoid using leaf values that are 64 bytes long prior to
* hashing, or use a hash function other than keccak256 for hashing leaves.
* This is because the concatenation of a sorted pair of internal nodes in
* the Merkle tree could be reinterpreted as a leaf value.
* OpenZeppelin's JavaScript library generates Merkle trees that are safe
* against this attack out of the box.
*
* IMPORTANT: Consider memory side-effects when using custom hashing functions
* that access memory in an unsafe way.
*
* NOTE: This library supports proof verification for merkle trees built using
* custom _commutative_ hashing functions (i.e. `H(a, b) == H(b, a)`). Proving
* leaf inclusion in trees built using non-commutative hashing functions requires
* additional logic that is not supported by this library.
*/
library
MerkleProof
{
/**
* @dev The multiproof provided is not valid.
*/
error
MerkleProofInvalidMultiproof
();
/**
* @dev Returns true if a `leaf` can be proved to be a part of a Merkle tree
* defined by `root`. For this, a `proof` must be provided, containing
* sibling hashes on the branch from the leaf to the root of the tree. Each
* pair of leaves and each pair of pre-images are assumed to be sorted.
*
* This version handles proofs in memory with the default hashing function.
*/
function
verify
(
bytes32
[]
memory
proof
,
bytes32
root
,
bytes32
leaf
)
internal
pure
returns
(
bool
) {
return
processProof
(proof, leaf)
==
root;
}
/**
* @dev Returns the rebuilt hash obtained by traversing a Merkle tree up
* from `leaf` using `proof`. A `proof` is valid if and only if the rebuilt
* hash matches the root of the tree. When processing the proof, the pairs
* of leaves & pre-images are assumed to be sorted.
*
* This version handles proofs in memory with the default hashing function.
*/
function
processProof
(
bytes32
[]
memory
proof
,
bytes32
leaf
)
internal
pure
returns
(
bytes32
) {
bytes32
computedHash
=
leaf;
for
(
uint256
i
=
0
; i
<
proof.
length
; i
++
) {
computedHash
=
Hashes.
commutativeKeccak256
(computedHash, proof[i]);
}
return
computedHash;
}
/**
* @dev Returns true if a `leaf` can be proved to be a part of a Merkle tree
* defined by `root`. For this, a `proof` must be provided, containing
* sibling hashes on the branch from the leaf to the root of the tree. Each
* pair of leaves and each pair of pre-images are assumed to be sorted.
*
* This version handles proofs in memory with a custom hashing function.
*/
function
verify
(
bytes32
[]
memory
proof
,
bytes32
root
,
bytes32
leaf
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bool
) {
return
processProof
(proof, leaf, hasher)
==
root;
}
/**
* @dev Returns the rebuilt hash obtained by traversing a Merkle tree up
* from `leaf` using `proof`. A `proof` is valid if and only if the rebuilt
* hash matches the root of the tree. When processing the proof, the pairs
* of leaves & pre-images are assumed to be sorted.
*
* This version handles proofs in memory with a custom hashing function.
*/
function
processProof
(
bytes32
[]
memory
proof
,
bytes32
leaf
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bytes32
) {
bytes32
computedHash
=
leaf;
for
(
uint256
i
=
0
; i
<
proof.
length
; i
++
) {
computedHash
=
hasher
(computedHash, proof[i]);
}
return
computedHash;
}
/**
* @dev Returns true if a `leaf` can be proved to be a part of a Merkle tree
* defined by `root`. For this, a `proof` must be provided, containing
* sibling hashes on the branch from the leaf to the root of the tree. Each
* pair of leaves and each pair of pre-images are assumed to be sorted.
*
* This version handles proofs in calldata with the default hashing function.
*/
function
verifyCalldata
(
bytes32
[]
calldata
proof
,
bytes32
root
,
bytes32
leaf
)
internal
pure
returns
(
bool
) {
return
processProofCalldata
(proof, leaf)
==
root;
}
/**
* @dev Returns the rebuilt hash obtained by traversing a Merkle tree up
* from `leaf` using `proof`. A `proof` is valid if and only if the rebuilt
* hash matches the root of the tree. When processing the proof, the pairs
* of leaves & pre-images are assumed to be sorted.
*
* This version handles proofs in calldata with the default hashing function.
*/
function
processProofCalldata
(
bytes32
[]
calldata
proof
,
bytes32
leaf
)
internal
pure
returns
(
bytes32
) {
bytes32
computedHash
=
leaf;
for
(
uint256
i
=
0
; i
<
proof.
length
; i
++
) {
computedHash
=
Hashes.
commutativeKeccak256
(computedHash, proof[i]);
}
return
computedHash;
}
/**
* @dev Returns true if a `leaf` can be proved to be a part of a Merkle tree
* defined by `root`. For this, a `proof` must be provided, containing
* sibling hashes on the branch from the leaf to the root of the tree. Each
* pair of leaves and each pair of pre-images are assumed to be sorted.
*
* This version handles proofs in calldata with a custom hashing function.
*/
function
verifyCalldata
(
bytes32
[]
calldata
proof
,
bytes32
root
,
bytes32
leaf
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bool
) {
return
processProofCalldata
(proof, leaf, hasher)
==
root;
}
/**
* @dev Returns the rebuilt hash obtained by traversing a Merkle tree up
* from `leaf` using `proof`. A `proof` is valid if and only if the rebuilt
* hash matches the root of the tree. When processing the proof, the pairs
* of leaves & pre-images are assumed to be sorted.
*
* This version handles proofs in calldata with a custom hashing function.
*/
function
processProofCalldata
(
bytes32
[]
calldata
proof
,
bytes32
leaf
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bytes32
) {
bytes32
computedHash
=
leaf;
for
(
uint256
i
=
0
; i
<
proof.
length
; i
++
) {
computedHash
=
hasher
(computedHash, proof[i]);
}
return
computedHash;
}
/**
* @dev Returns true if the `leaves` can be simultaneously proven to be a part of a Merkle tree defined by
* `root`, according to `proof` and `proofFlags` as described in {processMultiProof}.
*
* This version handles multiproofs in memory with the default hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. See {processMultiProof} for details.
*
* NOTE: Consider the case where `root == proof[0] && leaves.length == 0` as it will return `true`.
* The `leaves` must be validated independently. See {processMultiProof}.
*/
function
multiProofVerify
(
bytes32
[]
memory
proof
,
bool
[]
memory
proofFlags
,
bytes32
root
,
bytes32
[]
memory
leaves
)
internal
pure
returns
(
bool
) {
return
processMultiProof
(proof, proofFlags, leaves)
==
root;
}
/**
* @dev Returns the root of a tree reconstructed from `leaves` and sibling nodes in `proof`. The reconstruction
* proceeds by incrementally reconstructing all inner nodes by combining a leaf/inner node with either another
* leaf/inner node or a proof sibling node, depending on whether each `proofFlags` item is true or false
* respectively.
*
* This version handles multiproofs in memory with the default hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. To use multiproofs, it is sufficient to ensure that: 1) the tree
* is complete (but not necessarily perfect), 2) the leaves to be proven are in the opposite order they are in the
* tree (i.e., as seen from right to left starting at the deepest layer and continuing at the next layer).
*
* NOTE: The _empty set_ (i.e. the case where `proof.length == 1 && leaves.length == 0`) is considered a no-op,
* and therefore a valid multiproof (i.e. it returns `proof[0]`). Consider disallowing this case if you're not
* validating the leaves elsewhere.
*/
function
processMultiProof
(
bytes32
[]
memory
proof
,
bool
[]
memory
proofFlags
,
bytes32
[]
memory
leaves
)
internal
pure
returns
(
bytes32
merkleRoot
) {
// This function rebuilds the root hash by traversing the tree up from the leaves. The root is rebuilt by
// consuming and producing values on a queue. The queue starts with the `leaves` array, then goes onto the
// `hashes` array. At the end of the process, the last hash in the `hashes` array should contain the root of
// the Merkle tree.
uint256
leavesLen
=
leaves.
length
;
uint256
proofFlagsLen
=
proofFlags.
length
;
// Check proof validity.
if
(leavesLen
+
proof.
length
!=
proofFlagsLen
+
1
) {
revert
MerkleProofInvalidMultiproof
();
}
if
(proofFlagsLen
>
0
) {
// The xxxPos values are "pointers" to the next value to consume in each array. All accesses are done using
// `xxx[xxxPos++]`, which return the current value and increment the pointer, thus mimicking a queue's "pop".
bytes32
[]
memory
hashes
=
new
bytes32
[](proofFlagsLen);
uint256
leafPos
=
0
;
uint256
hashPos
=
0
;
uint256
proofPos
=
0
;
// At each step, we compute the next hash using two values:
// - a value from the "main queue". If not all leaves have been consumed, we get the next leaf, otherwise we
//   get the next hash.
// - depending on the flag, either another value from the "main queue" (merging branches) or an element from the
//   `proof` array.
for
(
uint256
i
=
0
; i
<
proofFlagsLen; i
++
) {
bytes32
a
=
leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
];
bytes32
b
=
proofFlags[i]
?
(leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
])
:
proof[proofPos
++
];
hashes[i]
=
Hashes.
commutativeKeccak256
(a, b);
}
if
(proofPos
!=
proof.
length
) {
revert
MerkleProofInvalidMultiproof
();
}
unchecked
{
return
hashes[proofFlagsLen
-
1
];
}
}
else
if
(leavesLen
>
0
) {
return
leaves[
0
];
}
else
{
return
proof[
0
];
}
}
/**
* @dev Returns true if the `leaves` can be simultaneously proven to be a part of a Merkle tree defined by
* `root`, according to `proof` and `proofFlags` as described in {processMultiProof}.
*
* This version handles multiproofs in memory with a custom hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. See {processMultiProof} for details.
*
* NOTE: Consider the case where `root == proof[0] && leaves.length == 0` as it will return `true`.
* The `leaves` must be validated independently. See {processMultiProof}.
*/
function
multiProofVerify
(
bytes32
[]
memory
proof
,
bool
[]
memory
proofFlags
,
bytes32
root
,
bytes32
[]
memory
leaves
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bool
) {
return
processMultiProof
(proof, proofFlags, leaves, hasher)
==
root;
}
/**
* @dev Returns the root of a tree reconstructed from `leaves` and sibling nodes in `proof`. The reconstruction
* proceeds by incrementally reconstructing all inner nodes by combining a leaf/inner node with either another
* leaf/inner node or a proof sibling node, depending on whether each `proofFlags` item is true or false
* respectively.
*
* This version handles multiproofs in memory with a custom hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. To use multiproofs, it is sufficient to ensure that: 1) the tree
* is complete (but not necessarily perfect), 2) the leaves to be proven are in the opposite order they are in the
* tree (i.e., as seen from right to left starting at the deepest layer and continuing at the next layer).
*
* NOTE: The _empty set_ (i.e. the case where `proof.length == 1 && leaves.length == 0`) is considered a no-op,
* and therefore a valid multiproof (i.e. it returns `proof[0]`). Consider disallowing this case if you're not
* validating the leaves elsewhere.
*/
function
processMultiProof
(
bytes32
[]
memory
proof
,
bool
[]
memory
proofFlags
,
bytes32
[]
memory
leaves
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bytes32
merkleRoot
) {
// This function rebuilds the root hash by traversing the tree up from the leaves. The root is rebuilt by
// consuming and producing values on a queue. The queue starts with the `leaves` array, then goes onto the
// `hashes` array. At the end of the process, the last hash in the `hashes` array should contain the root of
// the Merkle tree.
uint256
leavesLen
=
leaves.
length
;
uint256
proofFlagsLen
=
proofFlags.
length
;
// Check proof validity.
if
(leavesLen
+
proof.
length
!=
proofFlagsLen
+
1
) {
revert
MerkleProofInvalidMultiproof
();
}
if
(proofFlagsLen
>
0
) {
// The xxxPos values are "pointers" to the next value to consume in each array. All accesses are done using
// `xxx[xxxPos++]`, which return the current value and increment the pointer, thus mimicking a queue's "pop".
bytes32
[]
memory
hashes
=
new
bytes32
[](proofFlagsLen);
uint256
leafPos
=
0
;
uint256
hashPos
=
0
;
uint256
proofPos
=
0
;
// At each step, we compute the next hash using two values:
// - a value from the "main queue". If not all leaves have been consumed, we get the next leaf, otherwise we
//   get the next hash.
// - depending on the flag, either another value from the "main queue" (merging branches) or an element from the
//   `proof` array.
for
(
uint256
i
=
0
; i
<
proofFlagsLen; i
++
) {
bytes32
a
=
leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
];
bytes32
b
=
proofFlags[i]
?
(leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
])
:
proof[proofPos
++
];
hashes[i]
=
hasher
(a, b);
}
if
(proofPos
!=
proof.
length
) {
revert
MerkleProofInvalidMultiproof
();
}
unchecked
{
return
hashes[proofFlagsLen
-
1
];
}
}
else
if
(leavesLen
>
0
) {
return
leaves[
0
];
}
else
{
return
proof[
0
];
}
}
/**
* @dev Returns true if the `leaves` can be simultaneously proven to be a part of a Merkle tree defined by
* `root`, according to `proof` and `proofFlags` as described in {processMultiProof}.
*
* This version handles multiproofs in calldata with the default hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. See {processMultiProof} for details.
*
* NOTE: Consider the case where `root == proof[0] && leaves.length == 0` as it will return `true`.
* The `leaves` must be validated independently. See {processMultiProofCalldata}.
*/
function
multiProofVerifyCalldata
(
bytes32
[]
calldata
proof
,
bool
[]
calldata
proofFlags
,
bytes32
root
,
bytes32
[]
memory
leaves
)
internal
pure
returns
(
bool
) {
return
processMultiProofCalldata
(proof, proofFlags, leaves)
==
root;
}
/**
* @dev Returns the root of a tree reconstructed from `leaves` and sibling nodes in `proof`. The reconstruction
* proceeds by incrementally reconstructing all inner nodes by combining a leaf/inner node with either another
* leaf/inner node or a proof sibling node, depending on whether each `proofFlags` item is true or false
* respectively.
*
* This version handles multiproofs in calldata with the default hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. To use multiproofs, it is sufficient to ensure that: 1) the tree
* is complete (but not necessarily perfect), 2) the leaves to be proven are in the opposite order they are in the
* tree (i.e., as seen from right to left starting at the deepest layer and continuing at the next layer).
*
* NOTE: The _empty set_ (i.e. the case where `proof.length == 1 && leaves.length == 0`) is considered a no-op,
* and therefore a valid multiproof (i.e. it returns `proof[0]`). Consider disallowing this case if you're not
* validating the leaves elsewhere.
*/
function
processMultiProofCalldata
(
bytes32
[]
calldata
proof
,
bool
[]
calldata
proofFlags
,
bytes32
[]
memory
leaves
)
internal
pure
returns
(
bytes32
merkleRoot
) {
// This function rebuilds the root hash by traversing the tree up from the leaves. The root is rebuilt by
// consuming and producing values on a queue. The queue starts with the `leaves` array, then goes onto the
// `hashes` array. At the end of the process, the last hash in the `hashes` array should contain the root of
// the Merkle tree.
uint256
leavesLen
=
leaves.
length
;
uint256
proofFlagsLen
=
proofFlags.
length
;
// Check proof validity.
if
(leavesLen
+
proof.
length
!=
proofFlagsLen
+
1
) {
revert
MerkleProofInvalidMultiproof
();
}
if
(proofFlagsLen
>
0
) {
// The xxxPos values are "pointers" to the next value to consume in each array. All accesses are done using
// `xxx[xxxPos++]`, which return the current value and increment the pointer, thus mimicking a queue's "pop".
bytes32
[]
memory
hashes
=
new
bytes32
[](proofFlagsLen);
uint256
leafPos
=
0
;
uint256
hashPos
=
0
;
uint256
proofPos
=
0
;
// At each step, we compute the next hash using two values:
// - a value from the "main queue". If not all leaves have been consumed, we get the next leaf, otherwise we
//   get the next hash.
// - depending on the flag, either another value from the "main queue" (merging branches) or an element from the
//   `proof` array.
for
(
uint256
i
=
0
; i
<
proofFlagsLen; i
++
) {
bytes32
a
=
leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
];
bytes32
b
=
proofFlags[i]
?
(leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
])
:
proof[proofPos
++
];
hashes[i]
=
Hashes.
commutativeKeccak256
(a, b);
}
if
(proofPos
!=
proof.
length
) {
revert
MerkleProofInvalidMultiproof
();
}
unchecked
{
return
hashes[proofFlagsLen
-
1
];
}
}
else
if
(leavesLen
>
0
) {
return
leaves[
0
];
}
else
{
return
proof[
0
];
}
}
/**
* @dev Returns true if the `leaves` can be simultaneously proven to be a part of a Merkle tree defined by
* `root`, according to `proof` and `proofFlags` as described in {processMultiProof}.
*
* This version handles multiproofs in calldata with a custom hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. See {processMultiProof} for details.
*
* NOTE: Consider the case where `root == proof[0] && leaves.length == 0` as it will return `true`.
* The `leaves` must be validated independently. See {processMultiProofCalldata}.
*/
function
multiProofVerifyCalldata
(
bytes32
[]
calldata
proof
,
bool
[]
calldata
proofFlags
,
bytes32
root
,
bytes32
[]
memory
leaves
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bool
) {
return
processMultiProofCalldata
(proof, proofFlags, leaves, hasher)
==
root;
}
/**
* @dev Returns the root of a tree reconstructed from `leaves` and sibling nodes in `proof`. The reconstruction
* proceeds by incrementally reconstructing all inner nodes by combining a leaf/inner node with either another
* leaf/inner node or a proof sibling node, depending on whether each `proofFlags` item is true or false
* respectively.
*
* This version handles multiproofs in calldata with a custom hashing function.
*
* CAUTION: Not all Merkle trees admit multiproofs. To use multiproofs, it is sufficient to ensure that: 1) the tree
* is complete (but not necessarily perfect), 2) the leaves to be proven are in the opposite order they are in the
* tree (i.e., as seen from right to left starting at the deepest layer and continuing at the next layer).
*
* NOTE: The _empty set_ (i.e. the case where `proof.length == 1 && leaves.length == 0`) is considered a no-op,
* and therefore a valid multiproof (i.e. it returns `proof[0]`). Consider disallowing this case if you're not
* validating the leaves elsewhere.
*/
function
processMultiProofCalldata
(
bytes32
[]
calldata
proof
,
bool
[]
calldata
proofFlags
,
bytes32
[]
memory
leaves
,
function
(
bytes32
,
bytes32
)
view
returns
(
bytes32
) hasher
)
internal
view
returns
(
bytes32
merkleRoot
) {
// This function rebuilds the root hash by traversing the tree up from the leaves. The root is rebuilt by
// consuming and producing values on a queue. The queue starts with the `leaves` array, then goes onto the
// `hashes` array. At the end of the process, the last hash in the `hashes` array should contain the root of
// the Merkle tree.
uint256
leavesLen
=
leaves.
length
;
uint256
proofFlagsLen
=
proofFlags.
length
;
// Check proof validity.
if
(leavesLen
+
proof.
length
!=
proofFlagsLen
+
1
) {
revert
MerkleProofInvalidMultiproof
();
}
if
(proofFlagsLen
>
0
) {
// The xxxPos values are "pointers" to the next value to consume in each array. All accesses are done using
// `xxx[xxxPos++]`, which return the current value and increment the pointer, thus mimicking a queue's "pop".
bytes32
[]
memory
hashes
=
new
bytes32
[](proofFlagsLen);
uint256
leafPos
=
0
;
uint256
hashPos
=
0
;
uint256
proofPos
=
0
;
// At each step, we compute the next hash using two values:
// - a value from the "main queue". If not all leaves have been consumed, we get the next leaf, otherwise we
//   get the next hash.
// - depending on the flag, either another value from the "main queue" (merging branches) or an element from the
//   `proof` array.
for
(
uint256
i
=
0
; i
<
proofFlagsLen; i
++
) {
bytes32
a
=
leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
];
bytes32
b
=
proofFlags[i]
?
(leafPos
<
leavesLen
?
leaves[leafPos
++
]
:
hashes[hashPos
++
])
:
proof[proofPos
++
];
hashes[i]
=
hasher
(a, b);
}
if
(proofPos
!=
proof.
length
) {
revert
MerkleProofInvalidMultiproof
();
}
unchecked
{
return
hashes[proofFlagsLen
-
1
];
}
}
else
if
(leavesLen
>
0
) {
return
leaves[
0
];
}
else
{
return
proof[
0
];
}
}
}
You can’t perform that action at this time.