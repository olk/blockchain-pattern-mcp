---
title: Security | Wormhole Docs
id: security-wormhole-docs
tags:
- wormhole
created: '2026-10-24T11:43:53.910709Z'
source: https://wormhole.com/docs/protocol/security/
source_domain: wormhole.com
fetched_at: '2026-10-24T11:43:53.909677Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Security | Wormhole Docs
Skip to content
Page Actions
Edit this page
Was this helpful?
Thanks for your feedback!
Thanks for your feedback! Help us improve this page by submitting
additional feedback
.
Security
＃
Copy page
View page in Markdown
Download page in Markdown
Open in ChatGPT
Open in Claude
Core Security Assumptions
＃
At its core, Wormhole is secured by a network of
Guardian
nodes that validate and sign messages. If a super majority (e.g., 13 out of 19) of Guardians sign the same message, it can be considered valid. A smart contract on the target chain will verify the signatures and format of the message before approving any transaction.
Wormhole's core security primitive is its signed messages (signed
VAAs
).
The Guardian network is currently secured by a collection of 19 of the world's top
validator companies
.
Guardians produce signed state attestations (signed VAAs) when requested by a Core Contract integrator.
Every Guardian runs full nodes (rather than light nodes) of every blockchain in the Wormhole network, so if a blockchain suffers a consensus attack or hard fork, the blockchain will disconnect from the network rather than potentially produce invalid signed VAAs.
Any Signed VAA can be verified as authentic by the Core Contract of any other chain.
The
Executor
is considered untrusted in the Wormhole ecosystem. It can affect message availability (timing of delivery) but cannot alter or forge VAAs, as validity is enforced by Guardian signatures.
In summary:
Core integrators are not exposed to risk from chains and contracts they do not integrate with
.
By default, you only trust Wormhole's signing process and the core contracts of the chains you're on.
You can expand your contract and chain dependencies as you see fit.
Core assumptions aside, many other factors impact the real-world security of decentralized platforms. Here is more information on additional measures that have been put in place to ensure the security of Wormhole.
Guardian Network
＃
Wormhole is an evolving platform. While the canonical Guardian set consists of 19 members, not all chains require all 19 Guardians to perform direct on-chain observation. For delegated chains, a delegated subset of Guardians performs direct on-chain observation while the final VAA signature threshold remains 13-of-19.
Delegated Guardian Sets introduces a per-chain trust assumption: the delegate quorum threshold determines how many Delegated Guardians must independently agree before Canonical Guardians sign. This model does not weaken the final 13-of-19 VAA requirement, but it means the observation layer for that chain depends on fewer nodes. The
`WormholeDelegatedGuardians`
governance contract allows these thresholds to be adjusted as network requirements evolve.
Governance
＃
Governance is the process through which contract upgrades happen. Guardians manually vote on governance proposals that originate inside the Guardian Network and are then submitted to ecosystem contracts.
This means that governance actions are held to the same security standard as the rest of the system. A two-thirds supermajority of the Guardians is required to pass any governance action.
Governance messages can target any of the various wormhole modules, including the core contracts and all currently deployed Wrapped Token Transfers (WTT) contracts. When a Guardian signs such a message, its signature implies a vote on the action in question. Once more than two-thirds of the Guardians have signed, the message and governance action are considered valid.
All governance actions and contract upgrades have been managed via Wormhole's on-chain governance system.
Via governance, the Guardians can:
Change the current Guardian set.
Expand the Guardian set.
Upgrade ecosystem contract implementations.
Configure per-chain Delegated Guardian sets and security thresholds via the
`WormholeDelegatedGuardians`
contract.
The governance system is fully open source in the core repository. See the
Open Source section
for contract source.
Monitoring
＃
A key element of Wormhole's defense-in-depth strategy is that each Guardian is a highly competent validator company with its own in-house processes for running, monitoring, and securing blockchain operations. This heterogeneous approach to monitoring increases the likelihood that fraudulent activity is detected and reduces the number of single failure points in the system.
For full Guardian Set chains, all Guardians run full nodes and independently monitor block production and contract activity. For delegated chains, Delegated Guardians perform direct on-chain monitoring while Canonical Guardians monitor delegate observations and enforce quorum safeguards.
Guardians monitor:
Block production and consensus of each blockchain
: If a blockchain's consensus is violated, it will be disconnected from the network until the Guardians resolve the issue.
Smart contract level data
: Via processes like the Governor, Guardians constantly monitor the circulating supply and token movements across all supported blockchains.
Guardian level activity
: The Guardian Network functions as an autonomous decentralized computing network, ensuring independent security measures across its validators.
Asset Layer Protections
＃
One key strength of the Wormhole ecosystem is the Guardians' ability to validate and protect the integrity of assets across multiple blockchains.
To enforce the Wormhole Asset Layer's core protections, the Global Accountant tracks the total circulating supply of all Wormhole assets across all chains, preventing any blockchain from bridging assets that could violate the supply invariant.
For delegated chains, delegate quorum must be reached before Canonical Guardians contribute signatures, ensuring that per-chain delegate thresholds are respected without altering the Global Accountant's 13-of-19 security model.
In addition to the Global Accountant, Guardians may only sign transfers that do not violate the requirements of the Governor. The
Governor
tracks inflows and outflows of all blockchains and delays suspicious transfers that may indicate an exploit.
Open Source
＃
Wormhole builds in the open and is always open source.
Wormhole core repository
Wormhole Foundation GitHub organization
Wormhole contract deployments
Audits
＃
Wormhole has been heavily audited, with
29 third-party audits completed
and more started. Audits have been performed by the following firms:
Trail of Bits
Neodyme
Kudelski
OtterSec
Certik
Hacken
Zellic
Coinspect
Halborn
Cantina
All audits and final reports can be found in
security page of the GitHub Repo
.
Bug Bounties
＃
Wormhole has one of the largest bug bounty programs in software development and has repeatedly shown commitment to engaging with the white hat community.
Wormhole runs a bug bounty program through
Immunefi
program.
If you are interested in contributing to Wormhole security, please look at this section for
Getting Started as a White Hat
, and follow the
Wormhole Contributor Guidelines
.
For more information about submitting to the bug bounty programs, refer to the
Wormhole Immunefi page
.
Next Steps
＃
View Latest Security Policies
The
`SECURITY.md`
from the official Wormhole repository on GitHub has the latest security policies and updates.
See SECURITY.md
Last update:
September 28, 2026
|
Created:
September 28, 2026