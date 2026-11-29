---
title: Custom Wallet List — RainbowKit
id: custom-wallet-list-rainbowkit
tags:
- rainbowkit
created: '2026-10-24T11:06:32.066716Z'
source: https://rainbowkit.com/docs/custom-wallet-list
source_domain: rainbowkit.com
fetched_at: '2026-10-24T11:06:32.065499Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Custom Wallet List — RainbowKit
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
Custom Wallet List
Custom Wallet List
Customizing the wallet list
You can import individual wallets from
`'@rainbow-me/rainbowkit/wallets'`
along with the
`connectorsForWallets`
function to build your own list of wallets with their necessary connectors. This way you have full control over which wallets to display, and in which order.
For example, you can choose to only show Rainbow along with generic fallback wallets.
```
import { connectorsForWallets } from '@rainbow-me/rainbowkit';
import {
  rainbowWallet,
  walletConnectWallet,
} from '@rainbow-me/rainbowkit/wallets';

const connectors = connectorsForWallets(
  [
    {
      groupName: 'Recommended',
      wallets: [rainbowWallet, walletConnectWallet],
    },
  ],
  {
    appName: 'My RainbowKit App',
    projectId: 'YOUR_PROJECT_ID',
  }
);
```
Copy
You can then pass your connectors to Wagmi's
`createConfig`
.
```
import { connectorsForWallets } from '@rainbow-me/rainbowkit';
import { createConfig } from 'wagmi';

const connectors = connectorsForWallets(/* ... */);

const config = createConfig({
  connectors,
  {/* Wagmi config */}
});

const queryClient = new QueryClient();

const App = () => (
  <WagmiProvider config={config}>
    <QueryClientProvider client={queryClient}>
      <RainbowKitProvider {...etc}>
        {/* Your App */}
      </RainbowKitProvider>
    </QueryClientProvider>
  </WagmiProvider>
);
```
Copy
Built-in wallets
The following wallets are provided via the
`wallet`
object.
Generic Wallets
The following wallets are scoped to generic connection methods rather than specific apps. As a result, it’s recommended that these wallets are always included.
WalletConnect
This is a fallback wallet option designed for WalletConnect-based wallets that haven’t been provided by another wallet in the list.
It's recommended that you always include this wallet in the list to ensure all WalletConnect-based wallets are supported.
```
import { walletConnectWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Injected Wallet
This is a fallback wallet option designed for scenarios where
`window.ethereum`
exists but hasn’t been provided by another wallet in the list. This wallet will automatically hide itself from the list when the fallback is not necessary or if there is no injected wallet available.
It's recommended that you always include this wallet in the list to ensure all injected wallets are supported.
```
import { injectedWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Safe Wallet
For dApps that support Safe Apps to allow users to easily connect with their Safe vault or multi-sig, include the
`safeWallet`
option for automatic connections. The Safe option will only appear in the Safe Wallet browser environment.
```
import { safeWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Specific Wallets
The following wallets are provided via the
`wallet`
object (in alphabetical order).
1inch Wallet
```
import { oneInchWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Anchorage Digital
```
import { anchorageDigitalWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Backpack
```
import { backpackWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Base (formerly Coinbase Wallet)
This wallet connector supports Base, the evolution of Coinbase Smart Wallet. It provides seamless authentication and enhanced features like sub-accounts and spend permissions.
Configuration options align with the
Base SDK reference
.
`baseAccount`
and
`coinbaseWallet`
remain available as backwards-compatible aliases.
```
import { base } from '@rainbow-me/rainbowkit/wallets';
import { base as baseChain } from 'wagmi/chains';

// Configure attribution (choose one approach)
base.preference = {
  attribution: { auto: true }, // Smart Wallet generates origin-based identifier
};

// Or use custom attribution
base.preference = {
  attribution: { dataSuffix: '0x1234567890abcdef' }, // 16-byte hex identifier
};

// Configure sub-accounts
base.subAccounts = {
  creation: 'on-connect', // or 'manual'
  defaultAccount: 'sub', // or 'universal'
  funding: 'spend-permissions', // or 'manual'
};

// Configure paymaster URLs for gasless transactions
base.paymasterUrls = {
  [baseChain.id]: 'https://api.developer.coinbase.com/rpc/v1/base/...',
};
```
Copy
BeraSig
```
import { berasigWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Best Wallet
```
import { bestWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Bifrost Wallet
```
import { bifrostWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Binance Web3 Wallet
```
import { binanceWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Bitget
```
import { bitgetWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Bitski
```
import { bitskiWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Bitverse
```
import { bitverseWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Bloom Wallet
```
import { bloomWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Brave Wallet
```
import { braveWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Bybit Wallet
```
import { bybitWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Coin98 Wallet
```
import { coin98Wallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Compass Wallet
```
import { compassWallet } from '@rainbow-me/rainbowkit/compassWallet';
```
Copy
Core
```
import { coreWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
CTRL Wallet
```
import { ctrlWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Dawn Wallet
```
import { dawnWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Enkrypt Wallet
```
import { enkryptWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
FoxWallet
```
import { foxWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Frame Wallet
```
import { frameWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Frontier Wallet
```
import { frontierWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Gate Wallet
```
import { gateWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Gemini Wallet
This smart wallet connector enables seamless authentication through passkeys at keys.gemini.com - no downloads, extensions, or API keys required. It just works out of the box.
The
`appName`
parameter is required for identifying your dApp, and
`appIcon`
is optional for branding your connection experience.
```
import { geminiWallet } from '@rainbow-me/rainbowkit/wallets';

const gemini = geminiWallet({
  appName: 'My App',
  appIcon: 'https://my-app.com/logo.png', // Optional
});
```
Copy
imToken
```
import { imTokenWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
ioPay Wallet
```
import { iopayWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Kaia Wallet
```
import { kaiaWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Kaikas
```
import { kaikasWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Kraken Wallet
```
import { krakenWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Kresus Wallet
```
import { kresusWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Ledger Live
```
import { ledgerWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Magic Eden Wallet
```
import { magicEdenWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
MetaMask
```
import { metaMaskWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
MEW Wallet
```
import { mewWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
MeCo Wallet
```
import { mecoWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Nova Wallet
```
import { novaWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
OKX Wallet
```
import { okxWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Omni
```
import { omniWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
OneKey
```
import { oneKeyWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
ParaSwap
```
import { paraSwapWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Phantom
```
import { phantomWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Porto
```
import { portoWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Rabby Wallet
```
import { rabbyWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Rainbow
```
import { rainbowWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Ramper Wallet
```
import { ramperWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Ready
```
import { readyWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Ronin Wallet
```
import { roninWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Safeheron
```
import { safeheronWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Taho
```
import { tahoWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Talisman
```
import { talismanWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Tokenary
```
import { tokenaryWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
TokenPocket
```
import { tokenPocketWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Trust Wallet
```
import { trustWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Uniswap Wallet
```
import { uniswapWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Valora
```
import { valoraWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Wigwam
```
import { wigwamWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
xPortal
```
import { xPortalWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Zerion
```
import { zerionWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
ZilPay
```
import { zilPayWallet } from '@rainbow-me/rainbowkit/wallets';
```
Copy
Examples
Ordering
Here are a few examples of displaying different wallets, in different order.
Show MetaMask along with generic fallback wallets.
```
import { connectorsForWallets } from '@rainbow-me/rainbowkit';
import {
  metaMaskWallet,
  walletConnectWallet,
} from '@rainbow-me/rainbowkit/wallets';

const connectors = connectorsForWallets(
  [
    {
      groupName: 'Recommended',
      wallets: [metaMaskWallet, walletConnectWallet],
    },
  ],
  { appName: 'RainbowKit App', projectId: 'YOUR_PROJECT_ID' },
);
```
Copy
Show Rainbow, MetaMask and Base along with generic fallback wallets.
```
import { connectorsForWallets } from '@rainbow-me/rainbowkit';
import {
  rainbowWallet,
  metaMaskWallet,
  base,
  walletConnectWallet,
} from '@rainbow-me/rainbowkit/wallets';

const connectors = connectorsForWallets(
  [
    {
      groupName: 'Suggested',
      wallets: [
        rainbowWallet,
        metaMaskWallet,
        base,
        walletConnectWallet,
      ],
    },
  ],
  { appName: 'RainbowKit App', projectId: 'YOUR_PROJECT_ID' },
);
```
Copy
Reminder: The order of the
`wallets`
array defines the order in which wallets will be displayed in the UI.
Multiple groups
You can use the
`groupName`
key to name different wallet groups. This is useful if you want to communicate to your users which wallets you recommend, as well as other possible wallets.
Recommend Rainbow and MetaMask, but also offer Base along with generic fallback wallets.
```
import { connectorsForWallets } from '@rainbow-me/rainbowkit';
import {
  rainbowWallet,
  metaMaskWallet,
  base,
  walletConnectWallet,
} from '@rainbow-me/rainbowkit/wallets';

const connectors = connectorsForWallets(
  [
    {
      groupName: 'Recommended',
      wallets: [rainbowWallet, metaMaskWallet],
    },
    {
      groupName: 'Others',
      wallets: [base, walletConnectWallet],
    },
  ],
  { appName: 'RainbowKit App', projectId: 'YOUR_PROJECT_ID' },
);
```
Copy
Previous
Custom Theme
Custom Wallets
Next