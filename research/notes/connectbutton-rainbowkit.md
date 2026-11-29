---
title: ConnectButton — RainbowKit
id: connectbutton-rainbowkit
tags:
- rainbowkit
created: '2026-10-24T11:05:47.656493Z'
source: https://rainbowkit.com/docs/connect-button
source_domain: rainbowkit.com
fetched_at: '2026-10-24T11:05:47.655810Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

ConnectButton — RainbowKit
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
ConnectButton
ConnectButton
Using and customising the ConnectButton
This is the main component. It is responsible for rendering the connect/disconnect button, as well as chain-swapping UI.
```
import { ConnectButton } from '@rainbow-me/rainbowkit';

export const YourApp = () => {
  return <ConnectButton />;
};
```
Copy
Note: Make sure your app is wrapped in the necessary providers.
Read more
.
Props
The
`ConnectButton`
component exposes several props to customize its appearance, including toggling the visibility of different elements.
Prop
Type
Default
`label`
Information
`string `
`Connect Wallet`
`accountStatus`
Information
`enum `
Information
`full`
`chainStatus`
Information
`enum `
Information
`{ smallScreen: "icon", largeScreen: "full" }`
`showBalance`
Information
`enum `
Information
`{ smallScreen: false, largeScreen: true }`
Note: the built-in
`largeScreen`
breakpoint is
`768px`
.
Examples
Label
Use the
`label`
prop to set a custom
`ConnectButton`
text.
```
<ConnectButton label="Sign in" />
```
Copy
Account status
Here are a few different ways you can use the
`accountStatus`
prop.
Only show the account's avatar.
```
<ConnectButton accountStatus="avatar" />
```
Copy
Only show the account's address.
```
<ConnectButton accountStatus="address" />
```
Copy
Chain status
Here are a few different ways you can use the
`chainStatus`
prop.
Only show the current chain's icon.
```
<ConnectButton chainStatus="icon" />
```
Copy
Only show the current chain's name.
```
<ConnectButton chainStatus="name" />
```
Copy
Hide the chain UI entirely.
```
<ConnectButton chainStatus="none" />
```
Copy
Show balance
Use the
`showBalance`
prop to hide/show the balance.
Hide the balance.
```
<ConnectButton showBalance={false} />
```
Copy
Responsive
These props can also be defined in a responsive format.
On small screens, only show account icon. But on large screens, show icon and address.
```
<ConnectButton
  accountStatus={{
    smallScreen: 'avatar',
    largeScreen: 'full',
  }}
/>
```
Copy
On small screens, hide balance. But on large screens, show it.
```
<ConnectButton
  showBalance={{
    smallScreen: false,
    largeScreen: true,
  }}
/>
```
Copy
Previous
Installation
Modal Sizes
Next