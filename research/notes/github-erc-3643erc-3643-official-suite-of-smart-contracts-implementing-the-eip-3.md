---
title: 'GitHub - ERC-3643/ERC-3643: Official suite of smart contracts implementing
  the EIP 3643. · GitHub'
id: github-erc-3643erc-3643-official-suite-of-smart-contracts-implementing-the-eip-3
tags:
- erc3643
created: '2026-10-24T10:03:05.034679Z'
source: https://github.com/ERC-3643/ERC-3643
source_domain: github.com
fetched_at: '2026-10-24T10:03:05.033232Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - ERC-3643/ERC-3643: Official suite of smart contracts implementing the EIP 3643. · GitHub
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
319 Commits
319 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.github/
workflows
.github/
workflows
.husky
.husky
contracts
contracts
docs
docs
scripts
scripts
test
test
.eslintrc.json
.eslintrc.json
.gitattributes
.gitattributes
.gitignore
.gitignore
.prettierrc.json
.prettierrc.json
.solcover.js
.solcover.js
.solhint.json
.solhint.json
.solhintignore
.solhintignore
CHANGELOG.md
CHANGELOG.md
CONTRIBUTING.md
CONTRIBUTING.md
LICENSE.md
LICENSE.md
README.md
README.md
commitlint.config.js
commitlint.config.js
hardhat.config.ts
hardhat.config.ts
index.d.ts
index.d.ts
index.js
index.js
package-lock.json
package-lock.json
package.json
package.json
tsconfig.json
tsconfig.json
View all files
Repository files navigation
T-REX : Token for Regulated EXchanges
Overview
The T-REX (Token for Regulated EXchanges) protocol is a comprehensive suite of Solidity smart contracts,
implementing the
ERC-3643 standard
and designed to enable the issuance, management, and transfer of security
tokens in
compliance with regulations. It ensures secure and compliant transactions for all parties involved in the token exchange.
Key Components
The T-REX protocol consists of several key components:
ONCHAINID
: A smart contract deployed by a user to interact with the security token or any other application
where an on-chain identity may be relevant. It stores keys and claims related to a specific identity.
Trusted Issuers Registry
: This contract houses the addresses of all trusted claim issuers associated with a specific token.
Claim Topics Registry
: This contract maintains a list of all trusted claim topics related to the security token.
Identity Registry
: This contract holds the identity contract addresses of all eligible users authorized to hold the token. It is responsible for claim verification.
Compliance Smart Contract
: This contract independently operates to check whether a transfer is in compliance with the established rules for the token.
Security Token Contract
: This contract interacts with the Identity Registry to check the eligibility status of investors, enabling token holding and transactions.
Getting Started
Clone the repository:
`git clone https://github.com/ERC-3643/ERC-3643.git`
Install dependencies:
`npm ci`
Compile the contracts:
`hardhat compile`
Run tests:
`hardhat test`
Documentation
For a detailed understanding of the T-REX protocol, please refer to the
whitepaper
.
All functions of T-REX smart contracts are described in the
T-REX documentation
Contributing
We welcome contributions from the community. Please refer to the
CONTRIBUTING
guide for more details.
License
This project is licensed under the
GNU General Public License v3.0
.
About
Official suite of smart contracts implementing the EIP 3643.
www.erc3643.org/
Resources
Readme
License
Contributing
Contributing
Activity
Custom properties
Stars
166
stars
Watchers
9
watching
Forks
107
forks
Report repository
Releases
Packages
Contributors
Languages
You can’t perform that action at this time.