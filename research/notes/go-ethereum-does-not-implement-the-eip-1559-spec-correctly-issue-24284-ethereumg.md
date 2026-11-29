---
title: 'go-ethereum does not implement the EIP-1559 spec correctly · Issue #24284
  · ethereum/go-ethereum · GitHub'
id: go-ethereum-does-not-implement-the-eip-1559-spec-correctly-issue-24284-ethereumg
tags:
- tx-replacement
created: '2026-10-24T11:34:10.298212Z'
source: https://github.com/ethereum/go-ethereum/issues/24284
source_domain: github.com
fetched_at: '2026-10-24T11:34:10.296701Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

go-ethereum does not implement the EIP-1559 spec correctly · Issue #24284 · ethereum/go-ethereum · GitHub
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
go-ethereum does not implement the EIP-1559 spec correctly
#24284
New issue
Copy link
New issue
Copy link
Closed
Closed
go-ethereum does not implement the EIP-1559 spec correctly
#24284
Copy link
Labels
type:bug
Description
samsondav
opened
on Jan 24, 2022
Issue body actions
Reading the spec
here
, it is indicated that FeeCap can be kept constant as the most that a client is willing to pay, and TipCap be manipulated to ensure timely inclusion.
However in practice that doesn't work.
Looking at
the code
it appears that you
must
bump both TipCap
and
FeeCap together or the transaction will be rejected.
This seems like a mistake. From my understanding, FeeCap is "the maximum I would ever be willing to pay for this transaction".
Expected behaviour
It should be possible to increase the TipCap while keeping FeeCap the same. In short, the following series of transactions should be ok:
`FeeCap: 10GWei, TipCap: 1Gwei`
Wait some time, it didn't get included yet. We want to bump to get faster inclusion but still ensure the maximum we can possibly pay is 10GWei.
`FeeCap: 10GWei, TipCap: 2GWei`
It should be accepted into the mempool.
Actual behaviour
In practice the second transaction returns
`replacement transaction underpriced`
errors.
Reactions are currently unavailable
Activity
samsondav
added
type:bug
on Jan 24, 2022
samsondav
added a commit that references this issue
on Jan 24, 2022
Allow new transactions with identical FeeCap to old ones
...
163549e
karalabe
commented
on
Jan 24, 2022
karalabe
on Jan 24, 2022
Member
More actions
In your example, if the basefee is say 9gwei, then it doesn't matter if you bumped the tip from 1 to 2, it's gonna end up with 1 in the end either way. The goal of requiring a bump on both was to avoid these kind of scenarios where is "seems" that you bumped the price, but you didn't really. Those are very hard to reason about and we don't really see the value in taking that risk. A replacement transaction pre-1559 needed a 10% bump overall. Post 1559 requiring a bump on both the total and the tip cap ensures that we retain the original behavior of actually paying more for a replacement and avoiding spam.
karalabe
closed this
as
completed
on Jan 24, 2022
samsondav
commented
on
Jan 24, 2022
samsondav
on Jan 24, 2022
Last edited by
samsondav
Author
More actions
@karalabe
but that would be intentional? FeeCap is the total max you are willing to pay. I would expect it not to be mined at all if the base fee is 9GWei and the tip is 2GWei, it would get mined once base fee comes down
we don't really see the value in taking that risk
Well, there would be tremendous value in it for us.
The problem is that this artificial limitation has neutered our ability to use EIP-1559 in the way it was originally intended.
This artificial limitation to prevent people from using it "wrongly" in the case that they didn't understand what it does also prevents us from using it "correctly".
In our use case we want to set an absolute maximum we are willing to pay, and bump the priority fee until inclusion. If the base fee is 9GWei and bumping the priority fee would have no effect,
then that's fine
. We want the Fee Cap to be just that - a maximum cap on the total fee we would pay.
As a result of this limitation we have to change our software to be aware of up-to-date block fees and make dynamic adjustments to it (because we have to start from a FeeCap that is much lower than our actual real desired cap, just to give ourselves headroom to bump the priority fee) whereas if this limitation was not present, we could safely send transactions without any knowledge of the current state of the chain.
The upshot of this limitation is that it is now required to have knowledge of the current state of the chain to send a transaction, whereas if there was no 10% forced bump on FeeCap, it would be possible to send transactions and bump without any knowledge of the base fee at all
samsondav
added a commit that references this issue
on Feb 8, 2022
Modify EIP-1559 implementation to allow gas bumping
...
d177190
Sign up for free
to join this conversation on GitHub.
Already have an account?
Sign in to comment
Metadata
Metadata
Assignees
No one assigned
Labels
type:bug
Type
No type
Projects
No projects
Milestone
No milestone
Relationships
None yet
Development
No branches or pull requests
Issue actions
Open in GitHub Copilot app
You can’t perform that action at this time.