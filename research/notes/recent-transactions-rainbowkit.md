---
title: Recent Transactions — RainbowKit
id: recent-transactions-rainbowkit
tags:
- rainbowkit
created: '2026-10-24T11:06:33.001543Z'
source: https://rainbowkit.com/docs/recent-transactions
source_domain: rainbowkit.com
fetched_at: '2026-10-24T11:06:33.000874Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Recent Transactions — RainbowKit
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
Recent Transactions
Recent Transactions
Show your recent transactions
You can opt in to displaying recent transactions within RainbowKit's account modal. Note that all transactions are kept in local storage and must be manually registered with RainbowKit in order to be displayed.
The default
`ConnectButton`
implementation will also display a loading indicator around the user's avatar if there are any pending transactions. Custom
`ConnectButton`
implementations can recreate this behavior via the
`account.hasPendingTransactions`
property that is passed to your render function.
To use this feature, first enable the
`showRecentTransactions`
option on
`RainbowKitProvider`
.
```
import { RainbowKitProvider } from '@rainbow-me/rainbowkit';

const App = () => {
  return (
    <RainbowKitProvider showRecentTransactions={true} {...etc}>
      {/* ... */}
    </RainbowKitProvider>
  );
};
```
Copy
Transactions can then be registered with RainbowKit using the
`useAddRecentTransaction`
hook.
```
import { useAddRecentTransaction } from '@rainbow-me/rainbowkit';

export default () => {
  const addRecentTransaction = useAddRecentTransaction();

  return (
    <button
      onClick={() => {
        addRecentTransaction({
          hash: '0x...',
          description: '...',
        });
      }}
    >
      Add recent transaction
    </button>
  );
};
```
Copy
Once a transaction has been registered with RainbowKit, its status will be updated upon completion.
By default the transaction will be considered completed once a single block has been mined on top of the block in which the transaction was mined, but this can be configured by specifying a custom
`confirmations`
value.
```
import { useAddRecentTransaction } from '@rainbow-me/rainbowkit';

export default () => {
  const addRecentTransaction = useAddRecentTransaction();

  return (
    <button
      onClick={() => {
        addRecentTransaction({
          hash: '0x...',
          description: '...',
          confirmations: 100,
        });
      }}
    >
      Add recent transaction
    </button>
  );
};
```
Copy
Previous
Authentication
Modal Hooks
Next