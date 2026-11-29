---
title: '-32000, future transaction tries to replace pending · Issue #26890 · ethereum/go-ethereum
  · GitHub'
id: 32000-future-transaction-tries-to-replace-pending-issue-26890-ethereumgo-ethereu
tags:
- tx-replacement
created: '2026-10-24T11:34:12.214829Z'
source: https://github.com/ethereum/go-ethereum/issues/26890
source_domain: github.com
fetched_at: '2026-10-24T11:34:12.213279Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

-32000, future transaction tries to replace pending · Issue #26890 · ethereum/go-ethereum · GitHub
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
-32000, future transaction tries to replace pending
#26890
New issue
Copy link
New issue
Copy link
Closed
#26930
Closed
-32000, future transaction tries to replace pending
#26890
#26930
Copy link
Labels
type:bug
Description
xihucuyu888
opened
on Mar 15, 2023
Issue body actions
node error: {-32000, future transaction tries to replace pending}
I send 2 txs with nonce 0 and 1 to the geth simultaneously and the node return this error, why?
Reactions are currently unavailable
Activity
xihucuyu888
added
type:docs
on Mar 15, 2023
starwill
commented
on
Mar 15, 2023
starwill
on Mar 15, 2023
More actions
I have the same error，when send transaction with nonce- n success，send nonce- n+1 will return this error after geth client upgrade
xihucuyu888
commented
on
Mar 15, 2023
xihucuyu888
on Mar 15, 2023
Author
More actions
This issue is not always reproducible, it occurs intermittently.
rjl493456442
added
status:triage
on Mar 16, 2023
MariusVanDerWijden
commented
on
Mar 16, 2023
MariusVanDerWijden
on Mar 16, 2023
Member
More actions
This is the new rule added in 1.11.4, A future transaction can not be added to the tx pool if it would replace pending transactions. This is a safety mechanism. Is this happening with transactions that you send via
`eth_sendRawTransaction`
?
MariusVanDerWijden
commented
on
Mar 16, 2023
MariusVanDerWijden
on Mar 16, 2023
Member
More actions
Okay I looked through the code, seems we check this for local transactions as well. I think we can skip this check for local transactions
karalabe
commented
on
Mar 16, 2023
karalabe
on Mar 16, 2023
Member
More actions
There is a slight race if you submit multiple transactions currently. Transaction N enters the pool but will be marked as executable a bit later (hundreds of millisecs I think), in which time N+1 might be rejected. The quick and dirty solution currently it to wait a bit before subsequent nonce submissions. We'll make the above mentioned protection a bit smarter not to have this bug in the next release.
👍
React with 👍
5
Reacted by
SWOON MEDIA, Tomokazu Kozuma, Junsung Choi, Oleh Aldekein and Yush G
karalabe
added
type:bug
and
removed
type:docs
status:triage
on Mar 16, 2023
holiman
closed this
as
completed
in
#26930
on Mar 20, 2023
swoonai
commented
on
Mar 24, 2023
swoonai
on Mar 24, 2023
More actions
This is happening widespread.
MariusVanDerWijden
commented
on
Mar 29, 2023
MariusVanDerWijden
on Mar 29, 2023
Member
More actions
@swoonai
Please update to the newest release v.1.11.5
zk-Lumi
commented
on
Jun 20, 2024
zk-Lumi
on Jun 20, 2024
Last edited by
zk-Lumi
More actions
For what it's worth +1 for Matter Labs team, still an issue
👍
React with 👍
2
Reacted by
webhype and Archethect
miohtama
commented
on
Jul 24, 2024
miohtama
on Jul 24, 2024
Last edited by
miohtama
More actions
Today, I have observed this issue as well, the root cause may or may not be the same
It happens with SaaS RPC providers like Alchemy
Guess: It happens because a series of
`eth_sendRawTransaction`
calls are (incorrectly) routed to multiple RPC backends
These RPC backends are not correctly sync in each other, and some of the backends are missing the prior broadcast
One solution: Switch to more hiqh quality RPC service provider
Archethect
commented
on
Jul 25, 2024
Archethect
on Jul 25, 2024
More actions
For what it's worth +1 for Matter Labs team, still an issue
Experiencing it as well using ZK Stack!
pheix
commented
on
Jul 29, 2024
pheix
on Jul 29, 2024
More actions
Got this error using Alchemy
nmalzieu
commented
on
Jan 15, 2025
nmalzieu
on Jan 15, 2025
More actions
Got this error using
`eth_sendRawTransaction`
on the base sequencer, sending many tx (with increasing nonce) in a row!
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