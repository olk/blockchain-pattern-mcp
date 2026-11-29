---
title: 'GitHub - loomnetwork/plasma-paper: Plasma Cash: Towards Improved Plasma Constructions.
  · GitHub'
id: github-loomnetworkplasma-paper-plasma-cash-towards-improved-plasma-constructions
tags:
- plasma
created: '2026-10-24T11:00:08.337183Z'
source: https://github.com/loomnetwork/plasma-paper
source_domain: github.com
fetched_at: '2026-10-24T11:00:08.335823Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - loomnetwork/plasma-paper: Plasma Cash: Towards Improved Plasma Constructions. · GitHub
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
master
Branches
Tags
Go to file
Code
Open more actions menu
Latest commit
History
7 Commits
7 Commits
Folders and files
Name
Name
Last commit message
Last commit date
figures
figures
images
images
protocols
protocols
sections
sections
.gitignore
.gitignore
LICENSE
LICENSE
Makefile
Makefile
README.md
README.md
macros.tex
macros.tex
plasma_cash.pdf
plasma_cash.pdf
plasma_cash.tex
plasma_cash.tex
references.bib
references.bib
View all files
Repository files navigation
Towards Improved Plasma Constructions
All in one explanatory paper on Plasma Cash, featuring reference implementation at
https://github.com/loomnetwork/plasma-cash
Protocols
Deposit coin (either through approve-transfer for erc20/erc721 or with erc721 receiver)
Send coin (offchain)
Verify coin received protocol
Exit
Challenge Types, exit period windows etc.
Withdrawal protocol
Functionalities
Proof of Inclusion / Exclusion (optimized with default bitfield for SMTS)
Signing a transaction
Cryptoeconomic bonds to ensure valid behavior
Attacks
Block Withholding
Griefing (constant factor? unlimited?)
Future work
Arbitrary denomination payments
Plasma Debit analysis
Plasma Defragmentation/Cashflow
Fast withdrawals
Proofs / formalization (maybe in this paper?)
Compiling/Editing
`make`
. Cleanup repo with
`make clean`
Generating figures
Requires dia
```
cd figures
python dia2pdf.py
```
Formatting
80 character width by default.
There are a couple places where reflowing will break (primarily in figures where it's sensitive to linebreaks).
About
Plasma Cash: Towards Improved Plasma Constructions.
Resources
Readme
Apache-2.0 license
Activity
Custom properties
Stars
49
stars
Watchers
7
watching
Forks
4
forks
Report repository
Releases
Packages
Contributors
Languages
You can’t perform that action at this time.