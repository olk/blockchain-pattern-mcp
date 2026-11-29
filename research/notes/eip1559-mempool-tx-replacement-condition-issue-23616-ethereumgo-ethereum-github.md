---
title: 'EIP1559 mempool TX replacement condition  · Issue #23616 · ethereum/go-ethereum
  · GitHub'
id: eip1559-mempool-tx-replacement-condition-issue-23616-ethereumgo-ethereum-github
tags:
- tx-replacement
created: '2026-10-24T11:34:17.722719Z'
source: https://github.com/ethereum/go-ethereum/issues/23616
source_domain: github.com
fetched_at: '2026-10-24T11:34:17.721318Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

EIP1559 mempool TX replacement condition  · Issue #23616 · ethereum/go-ethereum · GitHub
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
EIP1559 mempool TX replacement condition
#23616
New issue
Copy link
New issue
Copy link
Closed
Closed
EIP1559 mempool TX replacement condition
#23616
Copy link
Labels
type:docs
Description
pdyraga
opened
on Sep 21, 2021
Issue body actions
While working on adjusting the code increasing the gas price for transactions after EIP 1559 changes, we noticed that the transaction pool rejects to replace transactions if both
`opts.GasTipCap`
and
`opts.GasFeeCap`
are not higher than the previous values or if at least one of them is not higher than the previous value by at least 10%.
Let's say that my original transaction had
`opts.GasTipCap = 10`
,
`head.BaseFee`
was
`20`
so according to
this
formula
`opts.GasFeeCap = 2 * 20 + 10 = 50`
. Let's say no miner picked the transaction because other transactions had higher
`opts.GasTipCap`
, thus
`opts.GasFeeCap`
as well.
After a few hours, I decide to increase the tip for miners and I see that
`head.BaseFee`
dropped to
`5`
but all other transactions in the pool have a pretty large
`opts.GasTipCap`
what makes my transaction still waiting. I decide to increase
`opts.GasTipCap`
to
`30`
and recalculate
`opts.GasFeeCap = 2 * 5 + 30 = 45`
.
Now, we have a situation when miners can earn more for processing my transaction than before (10 vs 30) but the mempool rejects the replacement.
Isn't it a bug in the mempool implementation? We found
this
comment in the original PR but there is no reasoning described why the current replacement condition is the best choice.
Reactions are currently unavailable
Activity
pdyraga
added
type:docs
on Sep 21, 2021
karalabe
commented
on
Sep 22, 2021
karalabe
on Sep 22, 2021
Member
More actions
Transactions require a total ordering. I.e. there must be some sorting which can unambiguously compare two transactions. This is needed to avoid SPAM attacks on the pool where some transactions push out one set, then another transaction pushes out the original pushers. That would allow an amplification attack where transactions are constantly being pushed out, rotating in a loop.
Requiring both tip and fee to be bumped by 10% is one such way that's easy to reason about. In general, the current pool construction tries to enforce that "promised" fees are never allowed to go down. That means each replacement tx (which ripples through the network) is more and more costly to the sender, so it's not worth it to keep pushing txs in.
👍
React with 👍
2
Reacted by
Łukasz Zimnoch and Şafak Ulusoy
MariusVanDerWijden
commented
on
Nov 3, 2021
MariusVanDerWijden
on Nov 3, 2021
Member
More actions
fixed the comment here:
#23825
👍
React with 👍
1
Reacted by
Piotr Dyraga
MariusVanDerWijden
closed this
as
completed
on Nov 3, 2021
Sign up for free
to join this conversation on GitHub.
Already have an account?
Sign in to comment
Metadata
Metadata
Assignees
No one assigned
Labels
type:docs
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