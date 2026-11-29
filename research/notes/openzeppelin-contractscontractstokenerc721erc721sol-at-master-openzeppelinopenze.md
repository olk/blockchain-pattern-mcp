---
title: openzeppelin-contracts/contracts/token/ERC721/ERC721.sol at master · OpenZeppelin/openzeppelin-contracts
  · GitHub
id: openzeppelin-contractscontractstokenerc721erc721sol-at-master-openzeppelinopenze
tags:
- erc721burnable
created: '2026-10-24T10:08:47.801945Z'
source: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC721/ERC721.sol
source_domain: github.com
fetched_at: '2026-10-24T10:08:47.800495Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

openzeppelin-contracts/contracts/token/ERC721/ERC721.sol at master · OpenZeppelin/openzeppelin-contracts · GitHub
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
ERC721.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
411 lines (358 loc) · 15.5 KB
master
/
ERC721.sol
Copy path
Top
File metadata and controls
Code
Blame
411 lines (358 loc) · 15.5 KB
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
// SPDX-License-Identifier: MIT
// OpenZeppelin Contracts (last updated v5.6.0) (token/ERC721/ERC721.sol)
pragma solidity
^
0.8.31
;
import
{
IERC721Errors
}
from
"
../../interfaces/IERC6093.sol
"
;
import
{Context}
from
"
../../utils/Context.sol
"
;
import
{
IERC165
,
ERC165
}
from
"
../../utils/introspection/ERC165.sol
"
;
import
{Strings}
from
"
../../utils/Strings.sol
"
;
import
{
IERC721Metadata
}
from
"
./extensions/IERC721Metadata.sol
"
;
import
{
IERC721
}
from
"
./IERC721.sol
"
;
import
{
ERC721Utils
}
from
"
./utils/ERC721Utils.sol
"
;
/**
* @dev Implementation of https://eips.ethereum.org/EIPS/eip-721[ERC-721] Non-Fungible Token Standard, including
* the Metadata extension, but not including the Enumerable extension, which is available separately as
* {ERC721Enumerable}.
*/
abstract
contract
ERC721
is
Context
,
ERC165
,
IERC721
,
IERC721Metadata
,
IERC721Errors
{
using
Strings
for
uint256
;
// Token name
string
private
_name;
// Token symbol
string
private
_symbol;
mapping
(
uint256
tokenId
=
>
address
)
private
_owners;
mapping
(
address
owner
=
>
uint256
)
private
_balances;
mapping
(
uint256
tokenId
=
>
address
)
private
_tokenApprovals;
mapping
(
address
owner
=
>
mapping
(
address
operator
=
>
bool
))
private
_operatorApprovals;
/**
* @dev Initializes the contract by setting a `name` and a `symbol` to the token collection.
*/
constructor
(
string
memory
name_
,
string
memory
symbol_
) {
_name
=
name_;
_symbol
=
symbol_;
}
/// @inheritdoc IERC165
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
(
ERC165
,
IERC165
)
returns
(
bool
) {
return
interfaceId
==
type
(
IERC721
).interfaceId
||
interfaceId
==
type
(
IERC721Metadata
).interfaceId
||
super
.
supportsInterface
(interfaceId);
}
/// @inheritdoc IERC721
function
balanceOf
(
address
owner
)
public
view
virtual
returns
(
uint256
) {
require
(owner
!=
address
(
0
),
ERC721InvalidOwner
(
address
(
0
)));
return
_balances[owner];
}
/// @inheritdoc IERC721
function
ownerOf
(
uint256
tokenId
)
public
view
virtual
returns
(
address
) {
return
_requireOwned
(tokenId);
}
/// @inheritdoc IERC721Metadata
function
name
()
public
view
virtual
returns
(
string
memory
) {
return
_name;
}
/// @inheritdoc IERC721Metadata
function
symbol
()
public
view
virtual
returns
(
string
memory
) {
return
_symbol;
}
/// @inheritdoc IERC721Metadata
function
tokenURI
(
uint256
tokenId
)
public
view
virtual
returns
(
string
memory
) {
_requireOwned
(tokenId);
string
memory
baseURI
=
_baseURI
();
return
bytes
(baseURI).
length
>
0
?
string
.
concat
(baseURI, tokenId.
toString
())
:
""
;
}
/**
* @dev Base URI for computing {tokenURI}. If set, the resulting URI for each
* token will be the concatenation of the `baseURI` and the `tokenId`. Empty
* by default, can be overridden in child contracts.
*/
function
_baseURI
()
internal
view
virtual
returns
(
string
memory
) {
return
""
;
}
/// @inheritdoc IERC721
function
approve
(
address
to
,
uint256
tokenId
)
public
virtual
{
_approve
(to, tokenId,
_msgSender
());
}
/// @inheritdoc IERC721
function
getApproved
(
uint256
tokenId
)
public
view
virtual
returns
(
address
) {
_requireOwned
(tokenId);
return
_getApproved
(tokenId);
}
/// @inheritdoc IERC721
function
setApprovalForAll
(
address
operator
,
bool
approved
)
public
virtual
{
_setApprovalForAll
(
_msgSender
(), operator, approved);
}
/// @inheritdoc IERC721
function
isApprovedForAll
(
address
owner
,
address
operator
)
public
view
virtual
returns
(
bool
) {
return
_operatorApprovals[owner][operator];
}
/// @inheritdoc IERC721
function
transferFrom
(
address
from
,
address
to
,
uint256
tokenId
)
public
virtual
{
require
(to
!=
address
(
0
),
ERC721InvalidReceiver
(
address
(
0
)));
// Setting an "auth" arguments enables the `_isAuthorized` check which verifies that the token exists
// (from != 0). Therefore, it is not needed to verify that the return value is not 0 here.
address
previousOwner
=
_update
(to, tokenId,
_msgSender
());
require
(previousOwner
==
from,
ERC721IncorrectOwner
(from, tokenId, previousOwner));
}
/// @inheritdoc IERC721
function
safeTransferFrom
(
address
from
,
address
to
,
uint256
tokenId
)
public
{
safeTransferFrom
(from, to, tokenId,
""
);
}
/// @inheritdoc IERC721
function
safeTransferFrom
(
address
from
,
address
to
,
uint256
tokenId
,
bytes
memory
data
)
public
virtual
{
transferFrom
(from, to, tokenId);
ERC721Utils
.
checkOnERC721Received
(
_msgSender
(), from, to, tokenId, data);
}
/**
* @dev Returns the owner of the `tokenId`. Does NOT revert if token doesn't exist
*
* IMPORTANT: Any overrides to this function that add ownership of tokens not tracked by the
* core ERC-721 logic MUST be matched with the use of {_increaseBalance} to keep balances
* consistent with ownership. The invariant to preserve is that for any address `a` the value returned by
* `balanceOf(a)` must be equal to the number of tokens such that `_ownerOf(tokenId)` is `a`.
*/
function
_ownerOf
(
uint256
tokenId
)
internal
view
virtual
returns
(
address
) {
return
_owners[tokenId];
}
/**
* @dev Returns the approved address for `tokenId`. Returns 0 if `tokenId` is not minted.
*/
function
_getApproved
(
uint256
tokenId
)
internal
view
virtual
returns
(
address
) {
return
_tokenApprovals[tokenId];
}
/**
* @dev Returns whether `spender` is allowed to manage `owner`'s tokens, or `tokenId` in
* particular (ignoring whether it is owned by `owner`).
*
* WARNING: This function assumes that `owner` is the actual owner of `tokenId` and does not verify this
* assumption.
*/
function
_isAuthorized
(
address
owner
,
address
spender
,
uint256
tokenId
)
internal
view
virtual
returns
(
bool
) {
return
spender
!=
address
(
0
)
&&
(owner
==
spender
||
isApprovedForAll
(owner, spender)
||
_getApproved
(tokenId)
==
spender);
}
/**
* @dev Checks if `spender` can operate on `tokenId`, assuming the provided `owner` is the actual owner.
* Reverts if:
* - `spender` does not have approval from `owner` for `tokenId`.
* - `spender` does not have approval to manage all of `owner`'s assets.
*
* WARNING: This function assumes that `owner` is the actual owner of `tokenId` and does not verify this
* assumption.
*/
function
_checkAuthorized
(
address
owner
,
address
spender
,
uint256
tokenId
)
internal
view
virtual
{
if
(
!
_isAuthorized
(owner, spender, tokenId)) {
if
(owner
==
address
(
0
)) {
revert
ERC721NonexistentToken
(tokenId);
}
else
{
revert
ERC721InsufficientApproval
(spender, tokenId);
}
}
}
/**
* @dev Unsafe write access to the balances, used by extensions that "mint" tokens using an {ownerOf} override.
*
* NOTE: the value is limited to type(uint128).max. This protect against _balance overflow. It is unrealistic that
* a uint256 would ever overflow from increments when these increments are bounded to uint128 values.
*
* WARNING: Increasing an account's balance using this function tends to be paired with an override of the
* {_ownerOf} function to resolve the ownership of the corresponding tokens so that balances and ownership
* remain consistent with one another.
*/
function
_increaseBalance
(
address
account
,
uint128
value
)
internal
virtual
{
unchecked
{
_balances[account]
+=
value;
}
}
/**
* @dev Transfers `tokenId` from its current owner to `to`, or alternatively mints (or burns) if the current owner
* (or `to`) is the zero address. Returns the owner of the `tokenId` before the update.
*
* The `auth` argument is optional. If the value passed is non 0, then this function will check that
* `auth` is either the owner of the token, or approved to operate on the token (by the owner).
*
* Emits a {Transfer} event.
*
* NOTE: If overriding this function in a way that tracks balances, see also {_increaseBalance}.
*/
function
_update
(
address
to
,
uint256
tokenId
,
address
auth
)
internal
virtual
returns
(
address
) {
address
from
=
_ownerOf
(tokenId);
// Perform (optional) operator check
if
(auth
!=
address
(
0
)) {
_checkAuthorized
(from, auth, tokenId);
}
// Execute the update
if
(from
!=
address
(
0
)) {
// Clear approval. No need to re-authorize or emit the Approval event
_approve
(
address
(
0
), tokenId,
address
(
0
),
false
);
unchecked
{
_balances[from]
-=
1
;
}
}
if
(to
!=
address
(
0
)) {
unchecked
{
_balances[to]
+=
1
;
}
}
_owners[tokenId]
=
to;
emit
Transfer
(from, to, tokenId);
return
from;
}
/**
* @dev Mints `tokenId` and transfers it to `to`.
*
* WARNING: Usage of this method is discouraged, use {_safeMint} whenever possible
*
* Requirements:
*
* - `tokenId` must not exist.
* - `to` cannot be the zero address.
*
* Emits a {Transfer} event.
*/
function
_mint
(
address
to
,
uint256
tokenId
)
internal
{
require
(to
!=
address
(
0
),
ERC721InvalidReceiver
(
address
(
0
)));
address
previousOwner
=
_update
(to, tokenId,
address
(
0
));
require
(previousOwner
==
address
(
0
),
ERC721InvalidSender
(
address
(
0
)));
}
/**
* @dev Mints `tokenId`, transfers it to `to` and checks for `to` acceptance.
*
* Requirements:
*
* - `tokenId` must not exist.
* - If `to` refers to a smart contract, it must implement {IERC721Receiver-onERC721Received}, which is called upon a safe transfer.
*
* Emits a {Transfer} event.
*/
function
_safeMint
(
address
to
,
uint256
tokenId
)
internal
{
_safeMint
(to, tokenId,
""
);
}
/**
* @dev Same as {xref-ERC721-_safeMint-address-uint256-}[`_safeMint`], with an additional `data` parameter which is
* forwarded in {IERC721Receiver-onERC721Received} to contract recipients.
*/
function
_safeMint
(
address
to
,
uint256
tokenId
,
bytes
memory
data
)
internal
virtual
{
_mint
(to, tokenId);
ERC721Utils
.
checkOnERC721Received
(
_msgSender
(),
address
(
0
), to, tokenId, data);
}
/**
* @dev Destroys `tokenId`.
* The approval is cleared when the token is burned.
* This is an internal function that does not check if the sender is authorized to operate on the token.
*
* Requirements:
*
* - `tokenId` must exist.
*
* Emits a {Transfer} event.
*/
function
_burn
(
uint256
tokenId
)
internal
{
address
previousOwner
=
_update
(
address
(
0
), tokenId,
address
(
0
));
require
(previousOwner
!=
address
(
0
),
ERC721NonexistentToken
(tokenId));
}
/**
* @dev Transfers `tokenId` from `from` to `to`.
*  As opposed to {transferFrom}, this imposes no restrictions on msg.sender.
*
* Requirements:
*
* - `to` cannot be the zero address.
* - `tokenId` token must be owned by `from`.
*
* Emits a {Transfer} event.
*/
function
_transfer
(
address
from
,
address
to
,
uint256
tokenId
)
internal
{
require
(to
!=
address
(
0
),
ERC721InvalidReceiver
(
address
(
0
)));
address
previousOwner
=
_update
(to, tokenId,
address
(
0
));
if
(previousOwner
==
address
(
0
)) {
revert
ERC721NonexistentToken
(tokenId);
}
else
if
(previousOwner
!=
from) {
revert
ERC721IncorrectOwner
(from, tokenId, previousOwner);
}
}
/**
* @dev Safely transfers `tokenId` token from `from` to `to`, checking that contract recipients
* are aware of the ERC-721 standard to prevent tokens from being forever locked.
*
* `data` is additional data, it has no specified format and it is sent in call to `to`.
*
* This internal function is like {safeTransferFrom} in the sense that it invokes
* {IERC721Receiver-onERC721Received} on the receiver, and can be used to e.g.
* implement alternative mechanisms to perform token transfer, such as signature-based.
*
* Requirements:
*
* - `tokenId` token must exist and be owned by `from`.
* - `to` cannot be the zero address.
* - `from` cannot be the zero address.
* - If `to` refers to a smart contract, it must implement {IERC721Receiver-onERC721Received}, which is called upon a safe transfer.
*
* Emits a {Transfer} event.
*/
function
_safeTransfer
(
address
from
,
address
to
,
uint256
tokenId
)
internal
{
_safeTransfer
(from, to, tokenId,
""
);
}
/**
* @dev Same as {xref-ERC721-_safeTransfer-address-address-uint256-}[`_safeTransfer`], with an additional `data` parameter which is
* forwarded in {IERC721Receiver-onERC721Received} to contract recipients.
*/
function
_safeTransfer
(
address
from
,
address
to
,
uint256
tokenId
,
bytes
memory
data
)
internal
virtual
{
_transfer
(from, to, tokenId);
ERC721Utils
.
checkOnERC721Received
(
_msgSender
(), from, to, tokenId, data);
}
/**
* @dev Approve `to` to operate on `tokenId`
*
* The `auth` argument is optional. If the value passed is non 0, then this function will check that `auth` is
* either the owner of the token, or approved to operate on all tokens held by this owner.
*
* Emits an {Approval} event.
*
* Overrides to this logic should be done to the variant with an additional `bool emitEvent` argument.
*/
function
_approve
(
address
to
,
uint256
tokenId
,
address
auth
)
internal
{
_approve
(to, tokenId, auth,
true
);
}
/**
* @dev Variant of `_approve` with an optional flag to enable or disable the {Approval} event. The event is not
* emitted in the context of transfers.
*/
function
_approve
(
address
to
,
uint256
tokenId
,
address
auth
,
bool
emitEvent
)
internal
virtual
{
// Avoid reading the owner unless necessary
if
(emitEvent
||
auth
!=
address
(
0
)) {
address
owner
=
_requireOwned
(tokenId);
// We do not use _isAuthorized because single-token approvals should not be able to call approve
require
(auth
==
address
(
0
)
||
owner
==
auth
||
isApprovedForAll
(owner, auth),
ERC721InvalidApprover
(auth));
if
(emitEvent) {
emit
Approval
(owner, to, tokenId);
}
}
_tokenApprovals[tokenId]
=
to;
}
/**
* @dev Approve `operator` to operate on all of `owner` tokens
*
* Requirements:
* - operator can't be the address zero.
*
* Emits an {ApprovalForAll} event.
*/
function
_setApprovalForAll
(
address
owner
,
address
operator
,
bool
approved
)
internal
virtual
{
require
(owner
!=
address
(
0
),
ERC721InvalidApprover
(
address
(
0
)));
require
(operator
!=
address
(
0
),
ERC721InvalidOperator
(operator));
_operatorApprovals[owner][operator]
=
approved;
emit
ApprovalForAll
(owner, operator, approved);
}
/**
* @dev Reverts if the `tokenId` doesn't have a current owner (it hasn't been minted, or it has been burned).
* Returns the owner.
*
* Overrides to ownership logic should be done to {_ownerOf}.
*/
function
_requireOwned
(
uint256
tokenId
)
internal
view
returns
(
address
) {
address
owner
=
_ownerOf
(tokenId);
require
(owner
!=
address
(
0
),
ERC721NonexistentToken
(tokenId));
return
owner;
}
}
You can’t perform that action at this time.