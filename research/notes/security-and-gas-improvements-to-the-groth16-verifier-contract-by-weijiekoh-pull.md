---
title: 'Security and gas improvements to the Groth16 verifier contract by weijiekoh
  · Pull Request #36 · iden3/snarkjs · GitHub'
id: security-and-gas-improvements-to-the-groth16-verifier-contract-by-weijiekoh-pull
tags:
- groth16
created: '2026-10-24T11:48:32.735140Z'
source: https://github.com/iden3/snarkjs/pull/36
source_domain: github.com
fetched_at: '2026-10-24T11:48:32.733345Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

Security and gas improvements to the Groth16 verifier contract by weijiekoh · Pull Request #36 · iden3/snarkjs · GitHub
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
weijiekoh
commented
Dec 11, 2019
Copy link
Copy Markdown
Contributor
Semaphore recently commissioned a security audit which included the Groth16
`verifier.sol`
. This PR implements the suggested fixes.
Prevent proof malleability by ensuring that all values in proof.A, proof.B, and proof.C are smaller than prime q.
Changed all uint to uint256 for clarity.
Standardised code comment styles
Made the snark scalar field and prime q constant variables.
Removed unused pairingProd2 and pairingProd3 functions.
Merged verify() and verifyProof() for clarity and lower gas use.
Renamed addition() to plus() which is a verb
A small optimisation in pairing() to calculate i * 6 only once
Made VerifyingKey.IC a fixed-size array (since its size is hardcoded anyway)
Renamed verifier-bad-input to verifier-invalid-input-length
Removed Pairing.P1() and Pairing.P2() as they are not used.
Clarified if/else statement in negate()
Fixed suboptimal array allocation in pairingProd4(), and also merged it with pairing().
Hardcoded the value to check vk.IC.length against in verifyProof().
There is also an issue I discovered independently:
In some cases, a value in the verification key could be lower than 248 bits, which will cause the Solidity compiler to emit an error (Invalid type for argument in function call. Invalid implicit conversion from uint248[2] memory to uint256[2] memory requested.)
The fix (to explicitly cast the values to uint256) is included in the patch.
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
All reactions
weijiekoh
added
5
commits
November 10, 2019 10:00
`
minor optimisations and improvements to the groth verifier contract
`
`
ad5a1b8
`
`
fixed proof mallability fix - now checks if the values are less than …
`
…
`
899338f
`
```
…prime q; hardcoded vk_ic_length check
```
`
fixed comment about the prime q check in the groth verifier
`
`
5c338ca
`
`
hardcoded inputSize and input array size in Pairing
`
`
5040405
`
`
reverted change to the input array in Pairing
`
`
bc34ae3
`
weijiekoh
mentioned this pull request
Feb 6, 2020
Audited verifier_groth.sol
tornadocash/phase2-bn254#2
Merged
weijiekoh
added
3
commits
February 7, 2020 15:41
`
removed unnecessary vk.IC length check; fixed revert reason names for…
`
…
`
ef8bbbb
`
```
… proof.B
```
`
fixed small syntax issue in the verifyProof returns (bool) not (bool r)
`
`
52e0ceb
`
`
changed alfa to alpha, merged conflicts
`
`
f539236
`
weijiekoh
commented
Sep 1, 2020
Copy link
Copy Markdown
Contributor
Author
Hi,
I've updated this PR to work with the latest version of
`snarkjs`
.
The
`snarkjs zkey export solidityverifier`
command will now export a Solidity verifier which we've updated to be more gas-efficient and secure.
Thank you!
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
weijiekoh
force-pushed
the
master
branch
    from
`97ba10f`
to
`f539236`
Compare
September 20, 2020 03:54
CLAassistant
commented
Oct 15, 2020
•
edited
Loading
Uh oh!
There was an error while loading.
Please reload this page
.
Copy link
Copy Markdown
All committers have signed the CLA.
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
jbaylina
commented
Dec 1, 2020
Copy link
Copy Markdown
Member
I see that solidity is downgraded to 5.
Is this PR still aplicable?
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
`
updated verifier template to solidity 0.6
`
`
812b6a3
`
weijiekoh
force-pushed
the
master
branch
    from
`0b6d379`
to
`812b6a3`
Compare
December 1, 2020 17:16
weijiekoh
commented
Dec 1, 2020
Copy link
Copy Markdown
Contributor
Author
Just updated the PR to make the contract compatible with Solidity 0.6.
I used
`pragma solidity ^0.6.12;`
as that's the latest 0.6 version, though the previous template used
`^0.6.11`
. I hope that's ok.
Thank you!
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
jacobrosenthal
mentioned this pull request
Apr 27, 2021
Current shipped template is solidity v6, unaudited, old
projectsophon/hardhat-circom#24
Closed
phated
commented
Jun 9, 2022
Copy link
Copy Markdown
Contributor
@weijiekoh
would you want to update this based on the new templates? I'm trying to get PRs upstreamed
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
weijiekoh
commented
Jun 14, 2022
Copy link
Copy Markdown
Contributor
Author
Hi Blaine! I am rather low on bandwidth these few days - do you know anyone else who has time to take this on?
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
phated
commented
Jun 14, 2022
Copy link
Copy Markdown
Contributor
Understandable! I tried doing the updates but ran into troubles due to the new changes, so I'm not sure if anyone else is available to help (and understands both).
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
ytrezq
commented
Dec 12, 2022
Copy link
Copy Markdown
@weijiekoh
what s the problem of proof maleability?
All reactions
Sorry, something went wrong.
Uh oh!
There was an error while loading.
Please reload this page
.
Sign up for free
to join this conversation on GitHub
.
    Already have an account?
Sign in to comment
Reviewers
No reviews
Uh oh!
There was an error while loading.
Please reload this page
.
Assignees
No one assigned
Labels
None yet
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
5 participants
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