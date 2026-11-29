---
title: GitHub - sparkdotfi/sparklend-deployments · GitHub
id: github-sparkdotfisparklend-deployments-github
tags:
- lending
created: '2026-10-24T10:57:16.546044Z'
source: https://github.com/marsfoundation/sparklend
source_domain: github.com
fetched_at: '2026-10-24T10:57:16.544854Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - sparkdotfi/sparklend-deployments · GitHub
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
150 Commits
150 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.assets
.assets
.github/
workflows
.github/
workflows
lib
lib
script
script
src
src
test
test
.gitignore
.gitignore
.gitmodules
.gitmodules
LICENSE
LICENSE
Makefile
Makefile
README.md
README.md
foundry.toml
foundry.toml
validate-deploy.sh
validate-deploy.sh
View all files
Repository files navigation
Spark Lend
This is the repository for Spark Lend deploy scripts and custom code. Primarily this repository acts as an orchestration toolkit for deploying and managing Spark Lend instances across many chains. Apart from the custom code below everything is combined from third party vendors.
Usage
Run tests:
`make test`
Deploy Spark Lend:
`ETH_RPC_URL=<YOUR RPC ENDPOINT> make deploy`
Deploy Config Engine:
`ETH_RPC_URL=<YOUR RPC ENDPOINT> make deploy-engine`
Deploy Spark Lend (Custom Instance):
`INSTANCE_ID=<Custom Instance Name> ETH_RPC_URL=<YOUR RPC ENDPOINT> make deploy`
Deploy Config Engine (Custom Instance):
`INSTANCE_ID=<Custom Instance Name> ETH_RPC_URL=<YOUR RPC ENDPOINT> make deploy-engine`
Deploy Pool Upgrade:
`ETH_RPC_URL=<YOUR RPC ENDPOINT> make deploy-pool`
(Please note you need to set the proper
`POOL_REVISION`
in
`Pool.sol`
)
Please note there may be some custom configs so please check the
`Makefile`
.
Full Instructions to Deploy
These instructions assume that an
`admin`
L2 Executor governance relay has already been deployed. If you haven't deployed this already then please follow the instructions to deploy in
https://github.com/marsfoundation/spark-gov-relay
.
As deployer:
Create directory
`script/input/<CHAINID>/`
.
Copy
`primary.json`
from
`script/input/100/`
to your newly created directory.
Update relevant fields in the json.
`admin`
will usually point to the L2 Executor governance relay.
Run
`ETH_RPC_URL=<YOUR RPC ENDPOINT> make deploy`
to deploy an empty instance of Spark Lend.
This will generate an output file in
`script/output/<CHAINID>/primary-<TIMESTAMP>.json`
. Rename this to
`primary-latest.json`
.
Inside
`script/output/<CHAINID>/`
create the directory
`broadcast`
.
Copy the broadcast file generated from
`broadcast/DeploySpark.s.sol/<CHAINID>/run-latest.json`
into the newly created broadcast directory. Rename it to
`primary-<DATE>.json`
. This broadcast file will be used to validate the deploy by reviewers.
Run
`ETH_RPC_URL=<YOUR RPC ENDPOINT> make deploy-engine`
to deploy an instance of the config engine.
This will generate an output file in
`script/output/<CHAINID>/primary-sce-<TIMESTAMP>.json`
. Rename this to
`primary-sce-latest.json`
.
Copy the broadcast file generated from
`broadcast/DeploySparkConfigEngine.s.sol/<CHAINID>/run-latest.json`
into the broadcast directory. Rename it to
`primary-sce-<DATE>.json`
.
Copy the file
`test/deploys/100/primary/SparkDeploy_20230714_GnosisPrimary.t.sol`
to
`test/deploys/<CHAINID>/primary/SparkDeploy_<DATE>_<CHAINNAME>Primary.t.sol`
.
Update the file as necessary. Tests should pass.
Notify the reviewers that the deploy is ready for review.
As reviewer:
Verify the deployer followed all steps above.
Verify all contract addresses in the json files makes sense. IE
`admin`
is the L2 Executor.
`pool`
is the pool proxy, etc.
Run
`forge test`
. This will ensure the deployment configuration was done correctly, and will check most of the permissions (not all - you need to check some manually below).
Verify the bytecode of all deployed contracts for both the Spark Lend and Config Engine Deploys. (see detailed instructions below on how to do this)
Manually verify no extra permissions have been added on the
`ACLManager`
. The automated checks will prove that
`admin`
has access and
`deployer`
doesn't, but the
`deployer`
may have added another address in an intermediate transaction. In the transactions tab for the
`ACLManager`
ensure that only the proper adds and removes that correspond to the deployer script are present with either the address
`deployer`
(which should be the deployer address) and the
`admin`
.
Verifying Bytecode on Deploys
To Install
Install local instance of sourcify via
https://docs.sourcify.dev/docs/run-locally/#running-the-server
Default
`.env.dev`
is mostly fine, but update
`NODE_URL_MAINNET`
to be a valid rpc endpoint.
Start the server
`npm run server:start`
.
To Run
Run
`./validate-deploy.sh path/to/broadcast.json --local`
(Be sure to
`forge build`
with proper settings first)
If you want to delete previously verified contracts then run
`rm -rf /tmp/sourcify/repository/contracts/*`
Custom Code
DaiInterestRateStrategy
A special interest rate strategy is used for the DAI market which anchors to the Dai Savings Rate (DSR). It is a flat rate up to the debt ceiling. If Maker needs to bring back liquidity by lowering the debt ceiling then the interest rate will spike to ensure user deposits and borrow repayments.
You can read more about this
here
.
SavingsDaiOracle
This is the oracle for sDAI which will take the input of a standard DAI price feed and convert it via the
`pot.chi`
factor.
Bug Bounty
There is a bug bounty program at
https://immunefi.com/bounty/sparklend/
About
No description, website, or topics provided.
Resources
Readme
AGPL-3.0 license
Activity
Custom properties
Stars
64
stars
Watchers
3
watching
Forks
38
forks
Report repository
Releases
Packages
Used by
Contributors
Languages
You can’t perform that action at this time.