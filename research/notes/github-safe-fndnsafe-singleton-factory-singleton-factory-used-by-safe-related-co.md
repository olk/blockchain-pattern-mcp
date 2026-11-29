---
title: 'GitHub - safe-fndn/safe-singleton-factory: Singleton factory used by Safe
  related contracts · GitHub'
id: github-safe-fndnsafe-singleton-factory-singleton-factory-used-by-safe-related-co
tags:
- create2
created: '2026-10-24T09:55:32.974391Z'
source: https://github.com/safe-fndn/safe-singleton-factory
source_domain: github.com
fetched_at: '2026-10-24T09:55:32.973275Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - safe-fndn/safe-singleton-factory: Singleton factory used by Safe related contracts · GitHub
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
730 Commits
730 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.github
.github
artifacts
artifacts
bin
bin
contracts-zk
contracts-zk
deploy
deploy
scripts
scripts
source
source
src
src
.env.sample
.env.sample
.gitattributes
.gitattributes
.gitignore
.gitignore
.nvmrc
.nvmrc
.prettierignore
.prettierignore
LICENSE
LICENSE
README.md
README.md
hardhat.config.ts
hardhat.config.ts
package-lock.json
package-lock.json
package.json
package.json
tsconfig.dev.json
tsconfig.dev.json
tsconfig.json
tsconfig.json
View all files
Repository files navigation
Safe Singleton Factory
Singleton factory used by Safe-related contracts based on
https://github.com/Arachnid/deterministic-deployment-proxy
The original library used a pre-signed transaction without a chain ID to allow deployment on different chains. Some chains do not allow such transactions to be submitted (e.g. Celo and Avalanche); therefore, this repository will provide the same factory that can be deployed via a pre-signed transaction that includes the chain ID. The key that is used to sign is controlled by the Safe team.
User Documentation
Explanation (from Arachnid's repo)
This repository contains a simple contract that can deploy other contracts with a deterministic address on any chain using CREATE2. The CREATE2 call will deploy a contract (like CREATE opcode), but instead of the address being
`keccak256(rlp([deployer_address, nonce]))`
it instead uses the hash of the contract's bytecode and a salt. This means that a given deployer address will deploy the same code to the same address no matter when or where they issue the deployment. The deployer is deployed with a one-time-use account, so its address will always be the same no matter what chain the deployer is on. This means the only variables in determining your contract's address are its bytecode hash and the provided salt.
Between the use of CREATE2 opcode and the one-time-use account for the deployer, we can ensure that a given contract will exist at the exact same address on every chain, but without using the exact gas pricing or limits every time.
Encoding the Deployment Transaction
The data should be the 32 byte 'salt' followed by the init code.
How to Use For Your Projects
While the Safe singleton factory contract was deployed to help ensure that various Safe contracts have consistent addresses across many networks, it can be used in any project as an alternative to the
Arachnid
`CREATE2`
deployer contract
.
Usage with Foundry
`wilsoncusack/safe-singleton-deployer-sol`
is a library that facilitates the use of the Safe singleton factory contract for
Foundry
projects. See the project for more detailed documentation.
How to Get the Singleton Deployed to Your Network
As the singleton is deployed with an EIP155 transaction, we must sign the deployment transaction for your network. But some prerequisites must be met before that, and the most important one is having funds on the deployer so we can deploy the contract.
Make sure your network is on
https://chainlist.org/
. We will not accept networks not present there.
Create an issue following the request for a new network template.
Once the issue is created, the issue will be automatically validated, and a bot will post a comment with the address of the deployer and the amount of funds needed to deploy the contract.
After you have sent the funds to the deployer, mark the checkbox on the issue, and the Safe team will sign the transaction and deploy the contract.
The Safe team will aim to respond to new network requests within two weeks.
OP Stack and ZKsync Networks
OP Stack networks and ZKsync based networks with the
EVM bytecode interpreter
include the Safe Singleton Factory as a pre-installed contract, meaning that there is no need to deploy it. Therefore, there is no need to create a signed deployment transaction for such networks. These networks can be added to this repository by submitting a PR adding a
`deployment.json`
with the following contents:
```
{
	"gasPrice": 0,
	"gasLimit": 0,
	"signerAddress": "0x0000000000000000000000000000000000000000",
	"transaction": "0x",
	"address": "0x914d7Fec6aaC8cd542e72Bca78B30650d45643d7"
}
```
Expected Addresses
For all networks, the same deployer key is used. The address for this key is
`0xE1CB04A0fA36DdD16a06ea828007E35e1a3cBC37`
.
This results in the address for the factory being
`0x914d7Fec6aaC8cd542e72Bca78B30650d45643d7`
for all bytecode-compatible EVM networks.
For legacy ZKsync based networks without the EVM bytecode interpreter, the same deployer is used but the factory is deployed with EraVM bytecode, and the expected factory address is
`0xaECDbB0a3B1C6D1Fe1755866e330D82eC81fD4FD`
. The factory is deployed using the
`create2`
method of the system deployer using the zero hash (
`0x0000000000000000000000000000000000000000000000000000000000000000`
).
List of deployments:
`0x914d7Fec6aaC8cd542e72Bca78B30650d45643d7`
and
`0xaECDbB0a3B1C6D1Fe1755866e330D82eC81fD4FD`
(not maintained by the Safe team).
NPM Package Release Cycle
The Safe team will aim to release a new version of the package every two weeks.
Please note that the package is not required for the factory to work. The package is only a convenience for developers to use the factory.
Most libraries that support deterministic deployments accept the factory address as a parameter, so you can use the factory without the package.
For example, see the
documentation
for the
`deterministicDeployment`
option in the
`hardhat-deploy`
plugin.
Safe developers documentation
Adding New Networks
Using the
`github-deploy`
Tool
This repository contains a bash script
`bin/github-deploy.sh`
for automatically deploying the Safe singleton factory for a given GitHub issue
`$NUMBER`
:
Install
`gh`
GitHub CLI tool
Run
`bash bin/github-deploy.sh $NUMBER`
Note that this utility does not currently support legacy ZKsync based network deployments
.
Manual Process
Optionally, deployment may be done by manual configuration and execution of NPM scripts. To generate the deployment data for a new network, the following steps are necessary:
Set
`RPC`
in the
`.env`
file for the new network.
Estimate transaction params via
`npm run estimate`
Run
`npm run compile <chain_id> [--gasPrice <overwrite_gas_price>] [--gasLimit <overwrite_gas_limit>]`
To do the
`estimate`
and
`compile`
steps together:
Run
`npm run estimate-compile ["$RPC"]`
To submit a transaction after the deployment data is created:
Run
`npm run submit`
For Legacy ZKsync Based Networks
Use the same steps as above, but instead compile with:
Run
`npm run compile:zk`
Verifying Networks
Using the
`github-review`
Tool
This repository contains a bash script
`bin/github-review.sh`
for automatically verifying Safe singleton factory deployments to new networks and approving PRs by
`$NUMBER`
:
Install
`gh`
GitHub CLI tool
Run
`bash bin/github-review.sh $NUMBER`
Note that this utility does not currently support legacy ZKsync based network deployments
.
Manual Process
Optionally, the deployment may verified manually with the
`verify`
NPM script:
Set
`RPC`
in the
`.env`
file for the network.
Run
`npm run verify`
About
Singleton factory used by Safe related contracts
Resources
Readme
MIT license
Activity
Custom properties
Stars
141
stars
Watchers
15
watching
Forks
144
forks
Report repository
Releases
Packages
Used by
Contributors
Languages
You can’t perform that action at this time.