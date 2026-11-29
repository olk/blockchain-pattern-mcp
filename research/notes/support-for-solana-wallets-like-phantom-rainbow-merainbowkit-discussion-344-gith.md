---
title: 'Support for Solana wallets like phantom · rainbow-me/rainbowkit · Discussion
  #344 · GitHub'
id: support-for-solana-wallets-like-phantom-rainbow-merainbowkit-discussion-344-gith
tags:
- rainbowkit
created: '2026-10-24T11:07:15.392797Z'
source: https://github.com/rainbow-me/rainbowkit/discussions/344
source_domain: github.com
fetched_at: '2026-10-24T11:07:15.391206Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

Support for Solana wallets like phantom · rainbow-me/rainbowkit · Discussion #344 · GitHub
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
Support for Solana wallets like phantom
#344
anoushk1234
started this conversation in
Ideas
Support for Solana wallets like phantom
#344
anoushk1234
May 8, 2022
·
2 comments
·
2 replies
Return to top
Discussion options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
anoushk1234
May 8, 2022
We could easily plug in solana wallet adapter and support for wallets like phantom and solflare which would truly make this a multichain solution
15
You must be logged in to vote
😄
3
All reactions
😄
3
Replies:
2 comments
·
2 replies
Comment options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
nickbytes
May 9, 2022
I like this idea.
Based on my limited knowledge of how Solana works + current ecosystem, I think there's a bit of work to get support for Solana into RainbowKit. First, RainbowKit relies on
wagmi
and
ethers
. Ethers does not support Solana, and to my knowledge, there does not exist a fork of Ethers for Solana. This is a major hurdle.
Once we had that Solana Ethers fork (or similar), we'd need to separate Ethereum-specific logic from wagmi core and react libraries.  This seems doable, especially given recent updates to modularize the wagmi codebase.
After that, I imagine there are still some challenges within the RainbowKit UI and core logic, plus some differences between Solana and EVM-chains, dapps, etc etc etc.
All that being said, I don't think this is impossible, and would frankly be excited to see community involvement and support to make this happen. If you and/or other Solana contributors want to put together an RFC laying out how you see this working, that'd be super cool. We might find out that the best path forward is a fork of the mentioned libraries (including RainbowKit), and that's okay too.
Pumped about pushing all developer tools (and user experience) forward, regardless of chain or wallet.
3
You must be logged in to vote
All reactions
2 replies
Comment options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
anoushk1234
May 10, 2022
Author
Thanks for the response
@nickbytes
, I think we could get this to work without the ethers fork, but we would have to use Solana-wallet-adapter to do that and we can refer their
code
as they have also built a modal so we just have to integrate those functions into the rainbow modal. I could be wrong though since I haven't explored much of how Rainbow Kit is designed but ill try to implement it myself.
All reactions
Comment options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
nickbytes
May 10, 2022
Cool, good luck! Excited to see what ya come up with here.
We'll hopefully be sharing more of what's on our roadmap over the coming weeks. We don't have Solana support on the roadmap currently, but I'm interested to see what it might take to make non-EVM chains work here.
All reactions
Comment options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
anoushk1234
Jul 29, 2022
Author
Hey
@nickbytes
we've implemented our own version of a unified wallet modal in our dapp
https://app.metapasshq.xyz
Try connecting your wallet, it supports Metamask, Wallet Connect and Solana Wallets and we use wagmi under the hood
The code is open source at
https://github.com/Metapass/metapass-v2/tree/prod/components/Navigation
3
You must be logged in to vote
🎉
6
❤️
1
All reactions
🎉
6
❤️
1
0 replies
Sign up for free
to join this conversation on GitHub
.
    Already have an account?
Sign in to comment
Category
💡
Ideas
Labels
None yet
2 participants
You can’t perform that action at this time.