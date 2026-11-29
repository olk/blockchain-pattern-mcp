---
title: StarkEx Validium ransom attack - HackMD
id: starkex-validium-ransom-attack-hackmd
tags:
- validium
created: '2026-10-24T11:40:57.103189Z'
source: https://notes.ethereum.org/DD7GyItYQ02d0ax_X-UbWg
source_domain: notes.ethereum.org
fetched_at: '2026-10-24T11:40:57.101870Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

StarkEx Validium ransom attack - HackMD
Import from
Dropbox
Google Drive
Gist
Clipboard
owned this note
owned this note
Published
Linked with GitHub
Subscribed
Any changes
Be notified of any changes
Mention me
Be notified of mention me
Unsubscribe
Subscribe
StarkEx Validium ransom attack
===

**TLDR**—We highlight a known ransom attack whereby an attacker that compromises sufficiently many signing keys of a StarkEx Validium data availability committee can cryptoeconomically steal user funds. We illustrate the attack with the [first StarkEx Validium mainnet release for DeversiFi](https://medium.com/starkware/starks-over-mainnet-b83e63db04c0).

**Attack description**

The attack proceeds in three steps:

1) **committee compromise**—The attacker compromises enough committee member private signing keys to pass the [committee signature verifier](https://starkware.co/starkex/docs/committee.sol.html). The attacker also acquires the StarkEx Validium state from one of the compromised committee members.
2) **state unavailability**—The attacker advances the StarkEx Validium state so that it is unavailable to everyone else. At this point the attacker has monopoly power to progress the state.
3) **ransom attack**—The attacker only processes user withdrawals that pay a 50% bribe.

**Attack feasibility**

We discuss feasibility of each of the above steps:

1) **committee compromise**—In the DeversiFi mainnet release an attacker must compromise three signing keys: the StarWare key, the DeversiFi key, and 1 of 5 keys from the other committee members (ConsenSys, Infura, Nethermind, Iqlusion, Cephalopod). Notice that the signing keys are hot keys which are notoriously hard to secure.
3) **state unavailability**—This step is easy. The attacker progresses the state with secret transactions (e.g. transactions from himself to himself), generates a corresponding state transition STARK (e.g. by renting out prover hardware on AWS), and signs the state transition with the compromised committee signing keys.
4) **ransom attack**—This step is also easy. The attacker advertises that he will process signed user withdrawals only if such withdrawals assign 50% of the funds to the attacker. Withdrawals can be made to a smart contract which trustlessly splits funds 50/50 between the user and attacker. A rational user will prefer to pay the bribe rather than have all its funds unrecoverable.

**Conclusion**

Data availability in the initial StarkEx Validium design is handled offchain by a federation of members that use hot signing keys to sign off on every state transition. If sufficiently many of the hot signing keys are compromised an attacker can mount a ransom attack to cryptoeconomically steal funds from rational users.
×
Import from clipboard
Cancel
Clear
Import
×
Advanced permission required
Your current role can only read. Ask the system administrator to acquire write and comment permission.
Request permission
Cancel
×
This team is disabled
Sorry, this team is disabled. You can't edit this note.
OK
×
This note is locked
Sorry, only owner can edit this note.
OK
×
Reach the limit
Sorry, you've reached the max length this note can be.
Please reduce the content or divide it to more notes, thank you!
OK
×
Import from Gist
Cancel
Clear
Import
×
Import from Snippet
Project:
Select From Available Projects
Snippet:
Select From Available Snippets
or
Cancel
Clear
Import
×
Export to Snippet
Title:
File Name:
Project:
Select From Available Projects
Visibility:
Select Visibility Level
Private
Internal
Cancel
Export
×
Are you sure?
Do you really want to delete this note?
All users will lose their connection.
Cancel
Yes, do it!
Create a note from template
Create a note from template
Oops...
This template has been removed or transferred.
Use this template
Sign in
Upgrade
All
All
Team
No template.
Use this template
Create a template
Upgrade
Template name
Save as option
Save this note as a template
Save to another note as a template
Cancel
Save
Delete template
Do you really want to delete this template?
Keep the content
Turn this template into a regular note and keep its content, versions, and comments.
Cancel
Delete
×
This page need refresh
You have an incompatible client version.
Refresh to update.
New version available!
See releases notes here
Refresh to enjoy new features.
Your user state has changed.
Refresh to load new user state.
Refresh
×
Sign in
Sign in via SAML
or
Sign in via GitHub
×
Help
Switch language
English
中文
Français
Deutsch
日本語
Español
Català
Ελληνικά
Português
italiano
Türkçe
Русский
Nederlands
hrvatski jezik
język polski
Українська
हिन्दी
svenska
Esperanto
dansk
Documents
Tutorials
Book Mode Tutorial
Slide Example
Resources
Releases
Blog
Policy
Terms
Privacy
Cheatsheet
Syntax
Example
Reference
# Header
Header
基本排版
- Unordered List
Unordered List
1. Ordered List
Ordered List
- [ ] Todo List
Todo List
> Blockquote
Blockquote
**Bold font**
Bold font
*Italics font*
Italics font
~~Strikethrough~~
Strikethrough
19^th^
19
th
H~2~O
H
2
O
++Inserted text++
Inserted text
==Marked text==
Marked text
[link text](https:// "title")
Link
![image alt](https:// "title")
Image
`Code`
`Code`
在筆記中貼入程式碼
```javascript
var i = 0;
```
```
var i = 0;
```
:smile:
Emoji list
{%youtube youtube_id %}
Externals
$L^aT_eX$
L
a
T
e
X
:::info
This is a alert area.
:::
This is a alert area.
Versions and GitHub Sync
Upgrade to Prime
Upgrade now
Edit verison name
Delete
named on
More
Less
Name
Description
Note content is identical to the latest version.
Cancel
Save
Compare with
Previous version
Choose a version
Only named versions
Version not found
Revert
Download
Sign in to link this note to GitHub
Sign in to HackMD
Learn more
This note is not linked with GitHub
Pull from GitHub
Push to GitHub
Learn more
Add badge
Pull
Push
GitHub Link Settings
×
OK
×
Cancel
OK
Remove version name
Do you want to remove this version name and description?
Cancel
OK
×
Transfer ownership
Transfer to
Transfer to team you've joined
No teams available
Warning:
is a
public team
. If you transfer note to this team,
everyone on the web can find and read this note.
Transfer to current team member
No team members available
Cancel
Transfer
Link with GitHub
Please authorize HackMD on GitHub
Please sign in to GitHub and install the HackMD app on your GitHub repo.
HackMD links with GitHub through a GitHub App. You can choose which repo to install our App.
Learn more
Cancel
Sign in to GitHub
Push the note to GitHub
Push to GitHub
Pull a file from GitHub
Authorize again
Choose which file to push to
Select repo
Refresh
Authorize more repos
Select branch
Select file
Select branch
Choose version(s) to push
Save a new version and push
Choose from existing versions
Name
Description
Cancel
Push
Cancel
Push
Include title and tags
Available push count
Upgrade
Cancel
Pull
Pull from GitHub
Pull from branch
Cancel
Apply all changes
File from GitHub
File from HackMD
GitHub Link Settings
File linked
Linked by
File path
Last synced branch
Available push count
Upgrade
Danger Zone
Unlink
Unlink
You will no longer receive notification when GitHub file changes after unlink.
Syncing
×
Push failed
Cancel
Try again
Push successfully