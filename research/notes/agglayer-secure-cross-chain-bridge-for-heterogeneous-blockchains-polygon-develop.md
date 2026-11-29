---
title: 'Agglayer: secure cross-chain bridge for heterogeneous blockchains - Polygon
  Developer Docs'
id: agglayer-secure-cross-chain-bridge-for-heterogeneous-blockchains-polygon-develop
tags:
- sidechain
created: '2026-10-24T11:18:20.063701Z'
source: https://docs.polygon.technology/interoperability/agglayer
source_domain: docs.polygon.technology
fetched_at: '2026-10-24T11:18:20.062928Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Agglayer: secure cross-chain bridge for heterogeneous blockchains - Polygon Developer Docs
Documentation Index
Fetch the complete documentation index at:
/llms.txt
Use this file to discover all available pages before exploring further.
Skip to main content
​
Overview
Agglayer is a secure cross-chain bridge that connects the liquidity and users of heterogeneous blockchains in a single interoperability protocol so assets can move between them. It provides the secure foundation that the Open Money Stack uses for cross-chain payments.
Agglayer is bundled with Polygon CDK: every CDK chain ships with Agglayer connectivity by default. Other chains can also integrate independently, and the network is no longer EVM-only: Miden joined as a non-EVM connected chain.
What Agglayer provides:
Unified liquidity
: Assets maintain their identity across connected chains. No wrapped tokens required.
Atomic cross-chain operations
: Transactions either succeed on all involved chains or fail entirely. No partial states.
Mathematical security
: Pessimistic proofs ensure a compromised chain cannot drain more than its own deposits. Damage is contained.
Chain sovereignty
: Connected chains keep their own architecture and governance. Agglayer adds interoperability without requiring changes to how a chain operates.
​
Explore Agglayer
Core Concepts
Understand how Agglayer works: the three security gateways, proof systems, and how chains connect to the network.
Get Started
Start building cross-chain applications on Agglayer-connected chains.
Integrations
APIs and services for integrating Agglayer bridge functionality into your applications.
Was this page helpful?
Yes
No