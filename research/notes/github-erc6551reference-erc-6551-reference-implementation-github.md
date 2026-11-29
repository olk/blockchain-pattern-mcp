---
title: 'GitHub - erc6551/reference: ERC-6551 reference implementation · GitHub'
id: github-erc6551reference-erc-6551-reference-implementation-github
tags:
- erc6551
created: '2026-10-24T10:07:11.048240Z'
updated: '2026-10-24T10:08:08.643474Z'
source: https://github.com/erc6551/reference
source_domain: github.com
fetched_at: '2026-10-24T10:07:11.047252Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'erc6551/reference repo: canonical registry 0x000000006551c19487814612e58FE06813775758,
  v0.3.1 recommended, under active development until finalization'
---

GitHub - erc6551/reference: ERC-6551 reference implementation · GitHub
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
main
Branches
Tags
Go to file
Code
Open more actions menu
Latest commit
History
88 Commits
88 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.github/
workflows
.github/
workflows
audits
audits
lib
lib
script
script
src
src
test
test
.gas-snapshot
.gas-snapshot
.gitignore
.gitignore
.gitmodules
.gitmodules
.solhint.json
.solhint.json
CHANGELOG.md
CHANGELOG.md
README.md
README.md
foundry.toml
foundry.toml
package.json
package.json
pnpm-lock.yaml
pnpm-lock.yaml
remappings.txt
remappings.txt
yarn.lock
yarn.lock
View all files
Repository files navigation
ERC-6551 Reference Implementation
This repository contains the reference implementation of
ERC-6551
.
This project is under active development and may undergo changes until ERC-6551 is finalized.
The current ERC6551Registry address is
`0x000000006551c19487814612e58FE06813775758`
.
For the most recently deployed version of these contracts, see the
v0.3.1
release. We recommend this version for any production usage.
Using as a Dependency
Foundry
If you want to use
`erc6551/reference`
as a dependency in another project, you can add it using
`forge install`
:
```
forge install erc6551=erc6551/reference
```
This will add
`erc6551/reference`
as a git submodule in your project. For more information on managing dependencies, refer to the
Foundry dependencies guide
.
Hardhat
```
npm install erc6551 @openzeppelin/contracts
```
and use, for example, as
```
import "erc6551/interfaces/IERC6551Account.sol";
```
Development Setup
You will need to have Foundry installed on your system. Please refer to the
Foundry installation guide
for detailed instructions.
To use this repository, first clone it:
```
git clone https://github.com/erc6551/reference.git
cd contracts
```
Then, install the dependencies:
```
forge install
```
Running Tests
To run the tests, use the
`forge test`
command:
```
forge test
```
For more information on writing and running tests, refer to the
Foundry testing guide
.
History
Version 0.3.x introduces breaking changes in IERC6551Registry.
More details about the history in the
CHANGELOG
.
About
ERC-6551 reference implementation
Resources
Readme
Activity
Custom properties
Stars
181
stars
Watchers
11
watching
Forks
62
forks
Report repository
Releases
Packages
Used by
Contributors
Languages
You can’t perform that action at this time.