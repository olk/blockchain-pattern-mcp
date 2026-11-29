---
title: WalletButton — RainbowKit
id: walletbutton-rainbowkit
tags:
- rainbowkit
created: '2026-10-24T11:05:51.398178Z'
source: https://rainbowkit.com/docs/wallet-button
source_domain: rainbowkit.com
fetched_at: '2026-10-24T11:05:51.397340Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

WalletButton — RainbowKit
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
WalletButton
WalletButton
Note: The
`WalletButton`
currently relies on the EIP-1193 wallet standard, but will support EIP-6963 in the near future.
The new
`WalletButton`
component helps dApps with custom wallet list implementations adopt RainbowKit and all of it's maintenance-free benefits.
```
import { WalletButton } from '@rainbow-me/rainbowkit';

<WalletButton wallet="rainbow" />
<WalletButton wallet="metamask" />
<WalletButton wallet="base" />
// Backwards-compatible wallet ids: "baseAccount" and "coinbaseWallet"
```
Copy
Like the
`ConnectButton`
, the
`WalletButton.Custom`
component is available for custom implementations and styling.
```
<WalletButton.Custom wallet="rainbow">
  {({ ready, connect }) => {
    return (
      <button
        type="button"
        disabled={!ready}
        onClick={connect}
      >
        Connect Rainbow
      </button>
    );
  }}
</WalletButton.Custom>
```
Copy
Most dApps are best served by the
ConnectButton
. Reference the docs
here
for more information about
`WalletButton`
adoption and usecases.
Demo
Press the buttons below to see what this RainbowKit entry point looks like.
Previous
Custom Authentication
Cool Mode
Next