---
title: Uniswap.md · GitHub
id: uniswapmd-github
tags:
- flash-swap
- flash-swap-verified
created: '2026-10-24T10:20:48.219833Z'
updated: '2026-10-24T10:22:34.400380Z'
source: https://gist.github.com/AkshayCHD/44ecfa1e576fe2b37a0e1cf301f8beb6
source_domain: gist.github.com
fetched_at: '2026-10-24T10:20:48.218631Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

Uniswap.md · GitHub
Skip to content
Search Gists
Search Gists
Sign in
Sign up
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
Instantly share code, notes, and snippets.
AkshayCHD
/
Uniswap.md
Last active
May 21, 2022 07:00
Show Gist options
Download ZIP
Star
1
(
1
)
You must be signed in to star a gist
Fork
0
(
0
)
You must be signed in to fork a gist
Embed
Select an option
Embed
Embed this gist in your website.
Share
Copy sharable link for this gist.
Clone via HTTPS
Clone using the web URL.
No results found
Learn more about clone URLs
Clone this repository at &lt;script src=&quot;https://gist.github.com/AkshayCHD/44ecfa1e576fe2b37a0e1cf301f8beb6.js&quot;&gt;&lt;/script&gt;
Save AkshayCHD/44ecfa1e576fe2b37a0e1cf301f8beb6 to your computer and use it in GitHub Desktop.
Embed
Select an option
Embed
Embed this gist in your website.
Share
Copy sharable link for this gist.
Clone via HTTPS
Clone using the web URL.
No results found
Learn more about clone URLs
Clone this repository at &lt;script src=&quot;https://gist.github.com/AkshayCHD/44ecfa1e576fe2b37a0e1cf301f8beb6.js&quot;&gt;&lt;/script&gt;
Save AkshayCHD/44ecfa1e576fe2b37a0e1cf301f8beb6 to your computer and use it in GitHub Desktop.
Download ZIP
Raw
Uniswap.md
Important Notes
Why UniswapV1 is not good for oracle?
However, Uniswap v1 is not safe to use as an on-chain price oracle, because it is very
easy to manipulate. Suppose some other contract uses the current ETH-DAI price to settle
a derivative. An attacker who wishes to manipulate the measured price can buy ETH from
the ETH-DAI pair, trigger settlement on the derivative contract (causing it to settle based
on the inflated price), and then sell ETH back to the pair to trade it back to the true price.1
This might even be done as an atomic transaction, or by a miner who controls the ordering
of transactions within a block.
What is invarient in pairs?
Pairs act as automated liquidity providers, standing ready to accept one token for the other as long as the “constant product” formula is preserved. This formula, most simply expressed as x * y = k, states that trades must not change the product (k) of a pair’s reserve balances (x and y). Because k remains unchanged from the reference frame of a trade, it is often referred to as the invariant. This formula has the desirable property that larger trades (relative to reserves) execute at exponentially worse rates than smaller ones.
How uniswap prices stay in sync with external prices?
Because the relative price of the two pair assets can only be changed through trading, divergences between the Uniswap price and external prices create arbitrage opportunities. This mechanism ensures that Uniswap prices always trend toward the market-clearing price.
Initializing liquidity
Instead, Uniswap v2 initially mints shares equal to the geometric mean of the amounts
deposited:
sminted =
√
xdeposited · ydeposited (13)
This formula ensures that the value of a liquidity pool share at any time is essentially
independent of the ratio at which liquidity was initially deposited. For example, suppose
that the price of 1 ABC is currently 100 XYZ. If the initial deposit had been 2 ABC and
200 XYZ (a ratio of 1:100), the depositor would have received √
2 · 200 = 20 shares. Those
shares should now still be worth 2 ABC and 200 XYZ, plus accumulated fees.
If the initial deposit had been 2 ABC and 800 XYZ (a ratio of 1:400), the depositor
would have received √
2 · 800 = 40 pool shares.10
The above formula ensures that a liquidity pool share will never be worth less than
the geometric mean of the reserves in that pool. However, it is possible for the value of
a liquidity pool share to grow over time, either by accumulating trading fees or through
“donations” to the liquidity pool. In theory, this could result in a situation where the value
of the minimum quantity of liquidity pool shares (1e-18 pool shares) is worth so much that
it becomes infeasible for small liquidity providers to provide any liquidity.
To mitigate this, Uniswap v2 burns the first 1e-15 (0.000000000000001) pool shares that
are minted (1000 times the minimum quantity of pool shares), sending them to the zero
address instead of to the minter. This should be a negligible cost for almost any token
pair.11 But it dramatically increases the cost of the above attack. In order to raise the
value of a liquidity pool share to $100, the attacker would need to donate $100,000 to the
pool, which would be permanently locked up as liquidity.
Sign up for free
to join this conversation on GitHub
.
    Already have an account?
Sign in to comment
You can’t perform that action at this time.