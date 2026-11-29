---
title: 'Website: Simplify specification to ease wallet implementation by V00D00-child
  · Pull Request #1098 · ethereum/ERCs · GitHub'
id: website-simplify-specification-to-ease-wallet-implementation-by-v00d00-child-pul
tags:
- session-keys
created: '2026-10-24T11:17:23.811127Z'
source: https://github.com/ethereum/ERCs/pull/1098
source_domain: github.com
fetched_at: '2026-10-24T11:17:23.808527Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

Website: Simplify specification to ease wallet implementation by V00D00-child · Pull Request #1098 · ethereum/ERCs · GitHub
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
Conversation
V00D00-child
commented
Jun 17, 2025
•
edited
Loading
Uh oh!
There was an error while loading.
Please reload this page
.
Copy link
Copy Markdown
Contributor
This PR proposes simplifications to the ERC-7715 specification to support a more manageable implementation across wallets.
Removes requirements of
ERC-7679
Removes requirements of
ERC-5792
Removes
`signer types`
from the permission request scheme and replaced with a simple
`to`
property
Changes title to
Request Permissions from Wallets
Updated e2e flow sequence diagrams
Drop exhaustive list of common permission types and introduce a
`BasePermission`
and
`BaseRule`
type scheme
Additional ERC-XXXX(s) are used to add more permissions
Added a minimal reference implementation for ERC-7715
Introducing Rules on the permissions request
Define expiry as a rule
Add a new permissions discovery RPC method:
`wallet_getGrantedExecutionPermissions`
,
`wallet_getSupportedExecutionPermissions`
For additional context and rationale behind these changes, please refer to the supporting document:
Proposal to Simplify ERC-7715
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
github-actions
Bot
added
c-update
s-draft
t-erc
labels
Jun 17, 2025
eip-review-bot
commented
Jun 17, 2025
•
edited
Loading
Uh oh!
There was an error while loading.
Please reload this page
.
Copy link
Copy Markdown
Collaborator
✅ All reviewers have approved.
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
eip-review-bot
added
  the
a-review
label
Jun 17, 2025
V00D00-child
marked this pull request as ready for review
June 23, 2025 14:06
V00D00-child
requested a review
  from
eip-review-bot
as a
code owner
June 23, 2025 14:06
MoMannn
mentioned this pull request
Aug 5, 2025
Add permission types package
MetaMask/smart-accounts-kit#48
Merged
7 of 11 tasks
jeffsmale90
approved these changes
Aug 6, 2025
View reviewed changes
MoMannn
mentioned this pull request
Aug 7, 2025
Chore/integrate new permission types
MetaMask/snap-7715-permissions#134
Merged
4 of 6 tasks
jeffsmale90
mentioned this pull request
Aug 8, 2025
Update the 7715 experimental actions to new Erc7715 interface
MetaMask/smart-accounts-kit#54
Merged
This was referenced
Aug 18, 2025
feat: add RPC methods described in (revised) EIP-7715
MetaMask/eth-json-rpc-middleware#396
Merged
feat: add
`wallet_requestExecutionPermissions`
method
MetaMask/metamask-extension#35193
Merged
jeffsmale90
added a commit
        to MetaMask/eth-json-rpc-middleware
      that referenced
      this pull request
Sep 3, 2025
`
feat: add RPC methods described in (revised) EIP-7715 (#396)
`
…
`
a10c7fb
`
```
Adds methods `wallet_requestExecutionPermissions` and
`wallet_revokeExecutionPermission`, as defined in this revision of the
EIP-7715 specification ethereum/ERCs#1098.

This supports Readable Permissions project, and is related to the
following PRs:
- MetaMask/smart-accounts-kit#60
- MetaMask/metamask-extension#35193

Note: workflows are failing due to existing problems, fixed by
#397
```
V00D00-child
force-pushed
the
chore/simplify-7715
branch
    from
`a5249a0`
to
`696b404`
Compare
September 5, 2025 01:22
github-merge-queue
Bot
pushed a commit
        to MetaMask/metamask-extension
      that referenced
      this pull request
Sep 9, 2025
`
feat: add wallet_requestExecutionPermissions method (#35193)
`
…
`
7d955c2
`
```
Adds the method `wallet_requestExecutionPermissions` which is defined in
this proposed revision of the EIP-7715 specification
ethereum/ERCs#1098.

## **Description**

This method is proxied to `@metamask/permissions-kernel-snap`, which
implements the exact same method. This snap will be preinstalled in
Extension, before the feature is enabled for any users.

The feature is gated by
`process.env.EIP_7715_READABLE_PERMISSIONS_ENABLED` and requires
`process.env.PERMISSIONS_KERNEL_SNAP_ID` to be set. Presently
`EIP_7715_READABLE_PERMISSIONS_ENABLED` is set to false, and
`PERMISSIONS_KERNEL_SNAP_ID` is set to an empty string for all builds.

Requires MetaMask/eth-json-rpc-middleware#396
released in
https://github.com/MetaMask/eth-json-rpc-middleware/releases/tag/v17.1.0.
This change also adds support for `wallet_revokePermission`, which will
be implemented in a future PR, once the revocation UI is implemented.

[![Open in GitHub
Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/MetaMask/metamask-extension/pull/35193?quickstart=1)

## **Changelog**

CHANGELOG entry: As this is behind a local feature gate, there are no
public facing changes.

## **Manual testing steps**

Can be tested with
MetaMask/smart-accounts-kit#60 which adds
support to the delegation-toolkit's experimental api to call the wallet
method directly, rather than via `wallet_invokeSnap`.

## **Pre-merge author checklist**

- [x] I've followed [MetaMask Contributor
Docs](https://github.com/MetaMask/contributor-docs) and [MetaMask
Extension Coding
Standards](https://github.com/MetaMask/metamask-extension/blob/main/.github/guidelines/CODING_GUIDELINES.md).
- [x] I've completed the PR template to the best of my ability
- [x] I’ve included tests if applicable
- [x] I’ve documented my code using [JSDoc](https://jsdoc.app/) format
if applicable
- [x] I’ve applied the right labels on the PR (see [labeling
guidelines](https://github.com/MetaMask/metamask-extension/blob/main/.github/guidelines/LABELING_GUIDELINES.md)).
Not required for external contributors.

## **Pre-merge reviewer checklist**

- [ ] I've manually tested the PR (e.g. pull and build branch, run the
app, test code being changed).
- [ ] I confirm that this PR addresses all acceptance criteria described
in the ticket it closes and includes the necessary testing evidence such
as recordings and or screenshots.
```
Mrtenz
pushed a commit
        to MetaMask/core
      that referenced
      this pull request
Oct 16, 2025
`
feat: add RPC methods described in (revised) EIP-7715 (#396)
`
…
`
4e74bb9
`
```
Adds methods `wallet_requestExecutionPermissions` and
`wallet_revokeExecutionPermission`, as defined in this revision of the
EIP-7715 specification ethereum/ERCs#1098.

This supports Readable Permissions project, and is related to the
following PRs:
- MetaMask/smart-accounts-kit#60
- MetaMask/metamask-extension#35193

Note: workflows are failing due to existing problems, fixed by
MetaMask/eth-json-rpc-middleware#397
```
github-actions
Bot
added
w-ci
and removed
w-ci
labels
Dec 3, 2025
phantom-smith512wq
added a commit
        to phantom-smith512wq/eth-json-rpc-middleware
      that referenced
      this pull request
Dec 4, 2025
`
feat: add RPC methods described in (revised) EIP-7715 (#396)
`
…
`
31409ef
`
```
Adds methods `wallet_requestExecutionPermissions` and
`wallet_revokeExecutionPermission`, as defined in this revision of the
EIP-7715 specification ethereum/ERCs#1098.

This supports Readable Permissions project, and is related to the
following PRs:
- MetaMask/smart-accounts-kit#60
- MetaMask/metamask-extension#35193

Note: workflows are failing due to existing problems, fixed by
MetaMask/eth-json-rpc-middleware#397
```
eip-review-bot
changed the title
Update ERC-7715: Simplify specification to ease wallet implementation
Website: Simplify specification to ease wallet implementation
Dec 11, 2025
github-actions
Bot
added
w-ci
and removed
w-ci
labels
Dec 11, 2025
lukaisailovic
reviewed
Dec 15, 2025
View reviewed changes
Comment thread
ERCS/erc-7715.md
Outdated
Comment on lines
+99
to
+109
type NativeTokenStreamPermission = BasePermission & {
type: "native-token-stream";
isAdjustmentAllowed: boolean;
data: {
initialAmount?: string; // hex-encoded uint256; allowance available at startTime
maxAmount?: string; // hex-encoded uint256; maximum total accumulable allowance
timePeriod: number; // accrual period in seconds (e.g., 3600 for hourly)
startTime: number; // unix timestamp in seconds at which accrual begins
amountPerPeriod: string; // hex-encoded uint256; amount accrued every timePeriod seconds
};
};
lukaisailovic
Dec 15, 2025
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
This looks very similar to
`NativeTokenPeriodicPermission`
I would suggest picking one or the other for the ERC. On the first glance it seems like stream should be enough?
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
McOso
Dec 16, 2025
Copy link
Copy Markdown
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
Thanks for the feedback! While they may look similar at first glance, they serve distinct use cases. Periodic permissions are best suited for subscription-style payments (e.g., $30 every month), where value unlocks in discrete intervals. Streaming permissions, on the other hand, represent a continuous linear unlock over time, more appropriate for scenarios where funds vest or accrue per second. Because these patterns enable meaningfully different behaviors, we believe both are valuable to support in the ERC.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
lukaisailovic
Dec 22, 2025
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
Can't this be handled with a streaming permission?
`timePeriod = 30 days`
`amountPerPeriod = 30`
add new rule:
`capPerPeriod = true`
(allowance doesn't carry over to the next period)
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
danfinlay
Jan 16, 2026
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
I also think streams are basically superior to periodic permissions, but they are definitely distinct permissions. Periodic only increases the allowance at the specified interval, more like traditional subscription systems.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
lukaisailovic
reviewed
Dec 15, 2025
View reviewed changes
Comment thread
ERCS/erc-7715.md
### `wallet_requestExecutionPermissions`
#### Permission schema
We introduce a `wallet_requestExecutionPermissions` method for the DApp to request the Wallet to grant permissions.
lukaisailovic
Dec 15, 2025
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
Why change method name?
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
McOso
Dec 16, 2025
Copy link
Copy Markdown
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
We already have
`wallet_revokePermissions`
implemented in the wallet. So we decided to change the revoke endpoint to
`wallet_revokeExecutionPermission`
and to keep things consistent we changed
`wallet_grantPermissions`
to
`wallet_requestExecutionPermissions`
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
lukaisailovic
reviewed
Dec 15, 2025
View reviewed changes
Comment thread
ERCS/erc-7715.md
Outdated
}[];
};
};
The wallet SHOULD include `signerTypes` (`string[]`), `permissionTypes` (`string[]`) and `ruleTypes` (`string[]`) in the response, to specify the signer types and permission types it supports.
lukaisailovic
Dec 15, 2025
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
I would strongly suggesting dropping this and making whatever is in 7715 a MUST implementation for wallets. Otherwise there is too much optionality and a lot of requests where the user connects a wallet and dapp wants to request something while the wallet for example only supports streaming permission and nothing else
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
McOso
Dec 16, 2025
Copy link
Copy Markdown
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
We see optionality as an important feature rather than a drawback. Different wallets may prioritize different permission types depending on their product goals and user base, and we don’t want the ERC to require every wallet to implement all possible patterns from day one.
But I do think we need a discoverability mechanism that allows dapps to easily determine what a given wallet supports before making a request. In other words, discoverability mitigates the optionality problem while still allowing the ecosystem to innovate and adopt new permission types over time without forcing all wallets to upgrade simultaneously.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
lukaisailovic
Dec 22, 2025
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
Wouldn't it be easier and better to drop the optionality completely and use ERCs for that? Like in 7715, you have x permissions and if you support it you need to support all of them. And in ERC-XXXX you add one more permission and if some signals support for ERC-XXXX everyone knows exactly what that means.
Alternatively 7715 can be versioned and permission support can always be added as a must for different versions.
IF this is not done, then the wallet can support just one permission and the app can support just one permission and while they technically do support 7715, in most cases they will never be able to interact with one another
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
V00D00-child
Jan 6, 2026
Copy link
Copy Markdown
Contributor
Author
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
Wouldn't it be easier and better to drop the optionality completely and use ERCs for that?
@lukaisailovic
yes, it would drastically reduce the complexity of 7715 by
removing the list of default permission types
and
using additional ERC-XXXX(s) to add more permissions
.
Optionality would then live at the ERC level, not within the core spec. Wallet chooses which additional ERCs to support to expand the set of permission offerings for dApps, while staying compatible with 7715. This enables experimentation and ecosystem growth without bloating the base standard.
Under this model, 7715’s responsibility would be limited to:
Defining the interface for how a dApp can request/revoke a permission
Define the base scheme type for permissions and rules to avoid collisions in downstream ERCs
Defining the discovery interface that additional ERCs will extend to inform dApps of the new permission types
Alternatively 7715 can be versioned and permission support can always be added as a must for different versions.
Regarding versioning: I suggest avoiding it, as it can increase complexity and fragment compatibility where certain permissions exist only in specific versions. From a dApp developer perspective, handling multiple permissions and versions quickly leads to excessive conditional logic and poor DX.
A stable core + extensible ERCs is a cleaner and more future-proof approach.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
lukaisailovic
reviewed
Dec 15, 2025
View reviewed changes
Comment thread
ERCS/erc-7715.md
Outdated
#### Wallet-managed Sessions
If the signer is specified as `wallet`, then the wallet itself manages the session. If the wallet approves the request, it MUST accept [ERC-5792](./eip-5792.md)’s `wallet_sendCalls` with the `permissions` capability, which MAY include the session with a `permissionsContext`. For example:
lukaisailovic
Dec 15, 2025
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
I think wallet signer can be removed. This RPC focuses on Dapp to Wallet communication. If wallet wants, it can manage the permission itself without the RPC. Removing it means dropping the signer optionality completely as well.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
McOso
Dec 16, 2025
Copy link
Copy Markdown
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
The purpose of wallet signer is so the dapp doesnt have to have an account to give the permission to. Instead the wallet spins up a signer that the dapp can use to execute the permission from the user.
We aren't thinking of implementing this right away, so perhaps we do drop this from the ERC. It will simplify it and it means we can drop the 5792 requirement as well.
Just to make sure, can you clarify what RPC you are talking about here?
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
lukaisailovic
Dec 22, 2025
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
No RPC, I'm just saying that the dapp doesn't need to ask for permissions if they are managed by the wallet. Wallet can just spin up a signer "locally" (no communication required) and when it accepts normal RPCs like
`sendTransaction`
it can execute with signer instead of the main account.
If the dapp is managing the signer, it just uses the normal flow. Thats why I think this pattern is unnecessary.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
danfinlay
Jan 16, 2026
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
The dapp would still need to ask for permissions to be granted
to its signing key
.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
github-actions
Bot
commented
Dec 17, 2025
Copy link
Copy Markdown
The commit
805a839
(as a parent of
80a4a97
) contains errors.
Please inspect the
Run Summary
for details.
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
github-actions
Bot
added
  the
w-ci
label
Dec 17, 2025
`
Simplify 7715
`
`
4fbdc51
`
14 hidden items
Load more…
V00D00-child
added
9
commits
December 18, 2025 15:30
`
Add Jeff Smale as author
`
`
69b6927
`
`
Remove 7679, remove session key signers, and change title
`
`
eee5c0e
`
`
Fix some formatting issues
`
`
18f3607
`
`
Add list of permission types we expect to be commonly used
`
`
048b6c3
`
`
Add a minimal reference implementation for erc-7715
`
`
cb9222e
`
`
Remove direct reference of 7715 in Reference Implementation section
`
`
2319be6
`
`
Update reference implementation asset file name to resolve internal l…
`
…
`
583670d
`
```
…inking error
```
`
Drop signer optionally, remove 5792 requirement and add a new permiss…
`
…
`
0dd8eb3
`
```
…iosn discovery method
```
`
Update permissions model, rules, added supported/granted rpc methods …
`
…
`
063ddd3
`
```
…and drop noble from reference implementation
```
V00D00-child
force-pushed
the
chore/simplify-7715
branch
    from
`805a839`
to
`063ddd3`
Compare
December 18, 2025 20:30
github-actions
Bot
removed
  the
w-ci
label
Dec 18, 2025
`
Drop exhaustive list of permission types
`
`
61aca1d
`
V00D00-child
requested a review
  from
lukaisailovic
January 7, 2026 17:07
`
Add Execution naming to discovery methods
`
`
7f7b79a
`
MoMannn
reviewed
Jan 12, 2026
View reviewed changes
Comment thread
ERCS/erc-7715.md
Outdated
Show resolved
Hide resolved
Uh oh!
There was an error while loading.
Please reload this page
.
Comment thread
ERCS/erc-7715.md
Outdated
Show resolved
Hide resolved
Uh oh!
There was an error while loading.
Please reload this page
.
`
Add Execution naming to discovery methods response types
`
`
3dcd217
`
V00D00-child
requested a review
  from
MoMannn
January 12, 2026 16:33
This was referenced
Jan 12, 2026
chore: Implement erc-7715 type scheme revisions across packages
MetaMask/smart-accounts-kit#128
Merged
chore: Update packages to comply with 7715 spec revisions
MetaMask/snap-7715-permissions#252
Merged
chore: Update gator-permissions-controller package to comply with 7715 spec revisions
MetaMask/core#7613
Merged
github-merge-queue
Bot
pushed a commit
        to MetaMask/core
      that referenced
      this pull request
Jan 14, 2026
`
chore: Update gator-permissions-controller package to comply with 771…
`
…
`
a7fad31
`
```
…5 spec revisions (#7613)

## Explanation

This PR updates the `@metamask/gator-permissions-controller` package to
comply with 7715 spec revisions:
- Bumps `@metamask/7715-permission-types`: `0.4.0` -> `0.5.0`
- Updated core logic to resolve type compatibility issues

## References

* Requires MetaMask/smart-accounts-kit#128
* Related to ERC-7715: [Simplify specification to ease wallet
implementation](ethereum/ERCs#1098)

## Checklist

- [x] I've updated the test suite for new or updated code as appropriate
- [x] I've updated documentation (JSDoc, Markdown, etc.) for new or
updated code as appropriate
- [x] I've communicated my changes to consumers by [updating changelogs
for packages I've
changed](https://github.com/MetaMask/core/tree/main/docs/processes/updating-changelogs.md)
- [ ] I've introduced [breaking
changes](https://github.com/MetaMask/core/tree/main/docs/processes/breaking-changes.md)
in this PR and have prepared draft pull requests for clients and
consumer packages to resolve them

<!-- CURSOR_SUMMARY -->
---

> [!NOTE]
> - **Dependency bump:** `@metamask/7715-permission-types` to `^0.5.0`.
> - **BREAKING types:** Replace `address`/`signer` with `from`/`to`;
rename `dependencyInfo` → `dependencies`; surface `delegationManager`.
Update `PermissionRequest`, `PermissionResponse`,
`StoredGatorPermission`, and `*Sanitized` (`sanitize` now removes
`dependencies` and `to`).
> - **Decoding changes:** `DecodedPermission` now returns `from`/`to`;
`reconstructDecodedPermission` and controller
`decodePermissionFromPermissionContextForOrigin` updated accordingly.
> - **Controller updates:** Adjust sanitization/categorization to new
shapes; add explicit return types; no behavior change beyond new field
names.
> - **Tests/mocks:** Updated fixtures and assertions to new fields;
added expectations for sanitization. Changelog notes breaking change.
> 
> <sup>Written by [Cursor
Bugbot](https://cursor.com/dashboard?tab=bugbot) for commit
34a21f4. This will update automatically
on new commits. Configure
[here](https://cursor.com/dashboard?tab=bugbot).</sup>
<!-- /CURSOR_SUMMARY -->
```
danfinlay
approved these changes
Jan 16, 2026
View reviewed changes
danfinlay
left a comment
Copy link
Copy Markdown
Contributor
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
I think this is a tremendous improvement and simplification on the current spec, and all the feedback right now is about whether to declare some optional things mandatory, which I don't think is worth blocking over (since this ultimately only manifests in the interpretation of alternative implementors readings, and they're already going to decide how much of the specification to follow).
Curious: Does any organization have an implementation in progress besides MetaMask?
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
eip-review-bot
enabled auto-merge (squash)
January 16, 2026 18:48
eip-review-bot
approved these changes
Jan 16, 2026
View reviewed changes
eip-review-bot
left a comment
Copy link
Copy Markdown
Collaborator
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
All Reviewers Have Approved; Performing Automatic Merge...
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
Hide details
View details
eip-review-bot
merged commit
`2adc378`
into
ethereum
:
master
Jan 16, 2026
12 checks passed
Uh oh!
There was an error while loading.
Please reload this page
.
V00D00-child
deleted the
chore/simplify-7715
branch
January 16, 2026 19:04
danfinlay
commented
Jan 16, 2026
Copy link
Copy Markdown
Contributor
@gakonst
I was notified that Porto
has an implementation
, so I'm letting you know about the spec change. It's simplier, but has a new method name, so it should be pretty easy to match parity with.
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
jxom
commented
Jan 28, 2026
•
edited
Loading
Uh oh!
There was an error while loading.
Please reload this page
.
Copy link
Copy Markdown
Contributor
Interesting that this spec is tightly coupled to ERC-7710 now (Porto doesn't use ERC-7710), and now bound to a single permission (rather than multiple). Is that intended? For the former – generally think standards should not lean into implementation detail too much.
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
octavio12345300
reviewed
Mar 14, 2026
View reviewed changes
octavio12345300
left a comment
Copy link
Copy Markdown
There was a problem hiding this comment.
Choose a reason for hiding this comment
The reason will be displayed to describe this comment to others.
Learn more
.
Choose a reason
Spam
Abuse
Off Topic
Outdated
Duplicate
Resolved
Low Quality
Hide
comment
listo
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
Sign up for free
to join this conversation on GitHub
.
    Already have an account?
Sign in to comment
Reviewers
eip-review-bot
eip-review-bot approved these changes
lukaisailovic
Awaiting requested review from lukaisailovic
MoMannn
Awaiting requested review from MoMannn
+4 more reviewers
McOso
McOso left review comments
octavio12345300
octavio12345300 left review comments
danfinlay
danfinlay approved these changes
jeffsmale90
jeffsmale90 approved these changes
Reviewers whose approvals may not affect merge requirements
Uh oh!
There was an error while loading.
Please reload this page
.
Assignees
No one assigned
Labels
a-review
c-update
s-draft
t-erc
Projects
None yet
Milestone
No milestone
Development
Successfully merging this pull request may close these issues.
Uh oh!
There was an error while loading.
Please reload this page
.
9 participants
Add this suggestion to a batch that can be applied as a single commit.
This suggestion is invalid because no changes were made to the code.
Suggestions cannot be applied while the pull request is closed.
Suggestions cannot be applied while viewing a subset of changes.
Only one suggestion per line can be applied in a batch.
Add this suggestion to a batch that can be applied as a single commit.
Applying suggestions on deleted lines is not supported.
You must change the existing code in this line in order to create a valid suggestion.
Outdated suggestions cannot be applied.
This suggestion has been applied or marked resolved.
Suggestions cannot be applied from pending reviews.
Suggestions cannot be applied on multi-line comments.
Suggestions cannot be applied while the pull request is queued to merge.
Suggestion cannot be applied right now. Please check back later.
You can’t perform that action at this time.