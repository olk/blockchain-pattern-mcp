---
title: 'Mempool requires dynamic fee txs to increase both tip and fee cap by price
  bump threshold · Issue #23311 · ethereum/go-ethereum · GitHub'
id: mempool-requires-dynamic-fee-txs-to-increase-both-tip-and-fee-cap-by-price-bump
tags:
- tx-replacement
created: '2026-10-24T11:34:15.920150Z'
source: https://github.com/ethereum/go-ethereum/issues/23311
source_domain: github.com
fetched_at: '2026-10-24T11:34:15.918643Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

Mempool requires dynamic fee txs to increase both tip and fee cap by price bump threshold · Issue #23311 · ethereum/go-ethereum · GitHub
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
Mempool requires dynamic fee txs to increase both tip and fee cap by price bump threshold
#23311
New issue
Copy link
New issue
Copy link
Closed
#23825
Closed
Mempool requires dynamic fee txs to increase both tip and fee cap by price bump threshold
#23311
#23825
Copy link
Assignees
Description
PlasmaPower
opened
on Aug 1, 2021
Issue body actions
The comment here
go-ethereum/core/tx_list.go
Line 296
      in
3526f69
// Have to ensure that either the new fee cap or tip is higher than the
says that increasing either the fee cap or the tip cap by the threshold is enough to accept the replacement. However, the code actually requires both be increased by the threshold, as either half of the if statement passing will lead to the return false, and the transaction being rejected for being an underpriced replacement.
I'm not sure if the comment or code is correct here, but one should definitely be updated so they're in sync. It seems to me like accepting a replacement tx which increases the tip by 15% but doesn't change the fee cap much (as the base fee is the largest part of the fee cap) makes sense, and the current code wouldn't accept many replacement transactions.
Reactions are currently unavailable
Activity
PlasmaPower
commented
on
Aug 1, 2021
PlasmaPower
on Aug 1, 2021
Contributor
Author
More actions
I just saw some discussion on this in the PR that introduced this code,
https://github.com/ethereum/go-ethereum/pull/22898/files#r636583352
. It seems like the current behavior is the desired behavior, so the comment should be updated.
rjl493456442
commented
on
Aug 2, 2021
rjl493456442
on Aug 2, 2021
Last edited by
rjl493456442
Member
More actions
Yes, it's the expected behavior, otherwise attackers can always reassign a higher feecap to DDOS.
Do you want to open a PR to fix the comment?
EdNoepel
commented
on
Aug 14, 2021
EdNoepel
on Aug 14, 2021
Last edited by
EdNoepel
More actions
If the user supplied both
`maxFeePerGas`
and
`maxPriorityFeePerGas`
, replacements should be allowed when only
`maxPriorityFeePerGas`
is bumped (assuming effective gas has increased as appropriate).  Requiring both to be bumped prevents use of the feecap as an arbitrarily high set-and-forget hard limit, harming the user experience.  I see how the bumping feecap could allow a spam attack, but not the tip.
👍
React with 👍
2
Reacted by
Mining Visualizer and Happydazetradingcardz
mining-visualizer
commented
on
Aug 14, 2021
mining-visualizer
on Aug 14, 2021
More actions
100% agree with your comments
@EdNoepel
.  I think the current implementation is not well thought out.  It should be possible to increase the
`maxPriorityFeePerGas`
only.  Since doing so will directly cost the user more, spam attacks are not an issue.
👍
React with 👍
1
Reacted by
Happydazetradingcardz
Sunset17
commented
on
Aug 14, 2021
Sunset17
on Aug 14, 2021
via email
·
Hidden as
off-topic
show comment
More actions
ethereum
temporarily  blocked
Sunset17
on Aug 17, 2021
MariusVanDerWijden
added
status:triage
on Oct 21, 2021
MariusVanDerWijden
self-assigned this
on Oct 28, 2021
ligi
removed
status:triage
on Oct 28, 2021
holiman
closed this
as
completed
in
#23825
on Oct 28, 2021
Sign up for free
to join this conversation on GitHub.
Already have an account?
Sign in to comment
Metadata
Metadata
Assignees
MariusVanDerWijden
Labels
No labels
No labels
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