---
title: 'Polygon CDK: private blockchains with public liquidity - Polygon Developer
  Docs'
id: polygon-cdk-private-blockchains-with-public-liquidity-polygon-developer-docs
tags:
- validium
created: '2026-10-24T11:41:26.501582Z'
source: https://docs.polygon.technology/chain-development/cdk/
source_domain: docs.polygon.technology
fetched_at: '2026-10-24T11:41:26.500248Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Polygon CDK: private blockchains with public liquidity - Polygon Developer Docs
Documentation Index
Fetch the complete documentation index at:
/llms.txt
Use this file to discover all available pages before exploring further.
Skip to main content
Build private blockchains. Connect to public liquidity.
For institutions that need dedicated, private blockspace but also connection to broad crypto liquidity, Polygon Chain Development Kit (CDK) provides a composable, privacy-on-a-spectrum selection of features for financial institutions: custom throughput, compliance controls, and Agglayer connectivity bundled in. Work with Polygon to design and launch a bespoke chain; CDK is the product, not a self-serve kit.
Every CDK chain is part of the wider Open Money Stack: bundled with non-custodial wallets, on- and off-ramps, stablecoin orchestration, and cross-chain interoperability, so your chain has access to the same payments infrastructure as Polygon Chain from day one.
​
Key capabilities
Privacy as a spectrum
Configure private validium, gated access, or fully sovereign blockspace. Privacy controls that institutions need without isolating from the broader ecosystem.
Connected via Agglayer
Every CDK chain ships with Agglayer connectivity, the secure cross-chain bridge that connects the liquidity and users of heterogeneous blockchains in a single interoperability protocol.
High performance
20,000+ TPS when tuned for payment workloads. 100+ Mgas/s capacity and managed uptime, with lower operational complexity than self-hosted alternatives.
Granular network control
API keys and access control lists let you filter read/write permissions and specific contract or RPC method calls. Deploy fully private or selectively gated.
​
Operating modes
Mode
Description
Sovereign
Agglayer connectivity secured by pessimistic proofs. No prover required. Default configuration.
Validium
ZK-secured execution with offchain data availability. Available today via OP Succinct AltDA; see
Privacy Configuration
.
Private validium
Validium configuration tuned for institutional privacy requirements.
Chains run on the OP Stack with op-geth or op-reth, or on Hyperledger Besu with
CDK Besu
. CDK Besu chains run in sovereign mode only.
​
Get started
Start with CDK docs
Review the architecture, execution stacks, and rollup modes before planning a deployment.
Request managed CDK deployment
Contact Polygon about a dedicated enterprise chain and managed deployment support.
​
Resources
What is CDK?
Architecture, execution stacks, and technical capabilities.
Why choose CDK?
Key benefits and why enterprises choose CDK over alternatives.
CDK Besu
Run a Hyperledger Besu chain with QBFT consensus, connected to Agglayer.
cdk-besu runbook
Step-by-step deployment guide for CDK Besu chains.
FAQs
Frequently asked questions from developers and infrastructure providers.
Product page
Polygon CDK product overview on agglayer.dev.
Was this page helpful?
Yes
No