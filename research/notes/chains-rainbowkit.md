---
title: Chains — RainbowKit
id: chains-rainbowkit
tags:
- rainbowkit
created: '2026-10-24T11:06:00.149129Z'
source: https://rainbowkit.com/en-US/docs/chains
source_domain: rainbowkit.com
fetched_at: '2026-10-24T11:06:00.148220Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Chains — RainbowKit
RainbowKit
2.2.11
Search
Search...
K
Overview
Introduction
Migration Guide
Getting Started
Installation
ConnectButton
Modal Sizes
Theming
Chains
Localization
Authentication
Recent Transactions
Advanced
Modal Hooks
Custom ConnectButton
Custom Theme
Custom Wallet List
Custom Wallets
Custom Chains
Custom App Info
Custom Avatars
Custom Authentication
WalletButton
Cool Mode
Chains
Chains
Customizing chains
RainbowKit is designed to integrate with
wagmi’s
`chain`
object
. Check out the list of supported chains
here
.
Customizing the initial chain
By default, RainbowKit will connect to the first chain supplied to Wagmi. This behavior can be customized via the
`initialChain`
prop.
The initial chain can be configured using a chain ID.
```
<RainbowKitProvider initialChain={1}>
```
Copy
As a convenience, you can also pass a chain object.
```
<RainbowKitProvider initialChain={mainnet}>
```
Copy
Custom chain metadata
Several chain icons and backgrounds are provided by default, but you can customize the icon and background for each chain using the
`iconUrl`
and
`iconBackground`
properties.
Example with
`getDefaultConfig`
```
import { mainnet, optimism } from 'wagmi/chains';

const config = getDefaultConfig({
  chains: [
    {
      ...mainnet,
      iconBackground: '#000',
      iconUrl: 'https://example.com/icons/ethereum.png',
    },
    {
      ...optimism,
      iconBackground: '#ff0000',
      iconUrl: 'https://example.com/icons/optimism.png',
    },
  ],
});
```
Copy
Example with
`createConfig`
```
import { mainnet, optimism } from 'wagmi/chains';
import { Chain } from '@rainbow-me/rainbowkit';

const chains: readonly [Chain, ...Chain[]] = [
  {
    ...mainnet,
    iconBackground: '#000',
    iconUrl: 'https://example.com/icons/ethereum.png',
  },
  {
    ...optimism,
    iconBackground: '#ff0000',
    iconUrl: 'https://example.com/icons/optimism.png',
  },
];

const config = createConfig({
  chains,
});
```
Copy
Previous
Theming
Localization
Next