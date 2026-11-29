---
title: Introduction to Theta Vaults | Ribbon Finance
id: introduction-to-theta-vaults-ribbon-finance
tags:
- options-vault
created: '2026-10-24T10:51:39.996671Z'
source: https://docs.ribbon.finance/theta-vault/theta-vault
source_domain: docs.ribbon.finance
fetched_at: '2026-10-24T10:51:39.995674Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Introduction to Theta Vaults | Ribbon Finance
For the complete documentation index, see
llms.txt
. This page is also available as
Markdown
.
What are Theta Vaults?
Theta Vaults run an automated European options selling strategy, which earns yield on a weekly basis through writing out of the money options and collecting the premiums. We use the Vault terminology because it stems from the idea of depositing your assets into a vault and earning a yield on them.
Users can simply deposit and the vaults will automatically start running a specific option strategy. This alleviates a majority of the gas problems by socializing the gas costs across all the vault depositors: instead of doing 3–4 transactions per week per user, the vault will do 3–4 transactions per week for thousands of users at once. This makes the user experience of using these Theta Vaults extremely straightforward and relatively cheap.
Theta Vaults also allow you to choose when to participate or not to participate in the weekly strategy through a
pause and resume
function, so that you do not limit your usage options in relation to your market expectations.
There are two vault types currently active:
Covered call selling
: each week the vault issues
OTM (out of the money)
call options on all deposits.
Put selling
: each week the vault issues OTM put options on all deposits.
Previous
Security
Next
Strike Selection and Expiry
Last updated
4 years ago
Was this helpful?
Was this helpful?