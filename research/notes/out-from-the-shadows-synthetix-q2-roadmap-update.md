---
title: Out from the Shadows - Synthetix Q2 Roadmap Update
id: out-from-the-shadows-synthetix-q2-roadmap-update
tags:
- perps
created: '2026-10-24T11:00:07.119419Z'
source: https://blog.synthetix.io/2026-roadmap-update-q2/
source_domain: blog.synthetix.io
fetched_at: '2026-10-24T11:00:07.118588Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Out from the Shadows - Synthetix Q2 Roadmap Update
The
Synthetix 2026 Roadmap
laid out a simple ambition: take the foundations we’d spent 2025 building to scale Synthetix Perps into a venue on Ethereum Mainnet that can genuinely go toe-to-toe with the centralized incumbents.
We’ve eaten a lot of vegetables in the first four months of this year, focused on turning our private-beta foundation into a scalable trading venue as well as shaping the foundations for future product improvements. Most of this work isn’t glamorous and doesn't make for a tweet. But it's where the product gets built, and it's where the team has been living for the last four months.
We’re finally excited to share that
Synthetix Perps on Ethereum Mainnet is live, volume/liquidity is scaling, and the roadmap foundations are in place for the raft of features coming soon(thetix).
Private Alpha Performance
Our private alpha phase gave us invaluable feedback on how the platform operates in a real trading environment - No public sign-up, no points program, no marketing push, no incentives. Every trade on Synthetix Perps over the last four months has come from an invited trader who wanted to be there.
The numbers since the start of 2026:
These are alpha numbers. As we close out this phase and open the doors more widely, we expect these numbers to look quaint pretty quickly.
You can follow the live numbers at
Synthetix Stats
.
What We’ve Shipped
Multi-Collateral
Multi-collateral is what unlocks billions of dollars of idle ETH and BTC on Mainnet as productive trading capital - deposit what you already hold, trade against it, no need to swap into USDT first.
The short version of where we're at:
Done
: the entire risk and accounting layer underneath multi-collateral is live in production. Pricing, valuations, withdrawable balances, liquidations, and SLP takeovers all handle non-USDT collateral correctly. This is the most difficult part, and it's now behind us.
Now
: final configuration of the supported assets, their risk parameters, and the deposit / withdraw flows on the front end.
Next
: phased rollout starting with ETH, then cbBTC, then a broader basket. Traders will see new deposit options appear directly in the app - no migration, no new account, just more assets you can use as margin.
Multi-collateral going live is the gateway to the rest of the 2026 roadmap: basis trade vaults, the SLP public launch, and eventually the ‘Digital Dollars’ vision for sUSD - all sit on top of this work.
SLP and Liquidations
The Synthetix Liquidity Provider (SLP) is our community-owned market-making and liquidation vault that the rest of the protocol revolves around. It's currently running privately, returning ~20% APY, whilst we refine the strategy. Public launch is on track for Q2.
Done
: SLP is the active market maker and the active liquidator on the alpha version of the exchange. The $2.43M of liquidations from the stats above all ran through it cleanly. Takeover machinery for unhealthy accounts, audit trails for every liquidation, and per-market exposure limits are all live and being battle-tested under real flow.
Now
: scaling deposit caps and tuning parameters ahead of opening it up.
Next
: open SLP deposits to anyone, paired with an incentive program. Target is at least $15M of sUSD in SLP by the end of Q3.
The reason we're being patient with public access isn't due to a lack of demand; it comes down to the fact that SLP is the load-bearing piece of the entire trading stack. When a trader gets liquidated, SLP is the counterparty. When a market needs depth, SLP is providing it. Letting people deposit before all of that is rock solid would be irresponsible. We're nearly there.
Trading Experience
A long list of smaller upgrades that add up to a more complete venue:
Python SDK
- official - covers public market data, authenticated trading, and async WebSocket streams in a few lines of code. Ships with a Claude Code skill so you can iterate on it conversationally rather than living in docs.
Go SDK
- unofficial - Use it directly if you want to drive the API from a Go program with no LLM in the loop, or as the building block for your own tooling.
MCP server
- unofficial - Plug any MCP-aware agent (Claude, Cursor, ChatGPT) directly into Synthetix Perps. The agent can read market data, manage subaccounts, place and cancel orders, and stream live updates. EIP-712 signing happens inside the MCP process you run yourself.
Standalone and linked TP/SL
- take profit and stop loss orders that fire on their own triggers, including on positions opened elsewhere.
TWAP orders
with configurable intervals - slice a large order into a time-weighted execution instead of dumping it into the book (soon)
Scaled orders
- lay a series of sub-orders across a price range with configurable count and distribution, so you can build (or unwind) a position with a single ticket instead of clicking your way through a ladder. (soon)
Public exchange status, rate limit, and trade-history endpoints
so integrators can build against us without guessing.
Nothing here on its own is a headline feature. Stacked together, they're the difference between "neat DApp" and "actual trading venue".
They're also what lets us start more serious conversations with wallet, aggregator, and frontend partners (Infinex and several others are actively in flight) - the kind of integrations that drive legitimate volume over airdrop tourists.
Markets
We began 2026 with 3 live markets. We're ending April with 10 crypto perps - BTC, ETH, SOL, ZEC, XRP, DOGE, XMR, PEPE, FARTCOIN, PUMP.
The bigger move is RWAs (Real World Assets). The roadmap had commodity markets going live in April, and the pricing, session-handling, and market configuration for our first commodity market - WTI crude oil - is in flight as I write this. Launch is imminent.
Forex
and
Redacted
is the next leg, scheduled for June.
It’s worth being upfront here. Commodities are not just "another market with a different ticker". They trade on session schedules, they need different oracle sources, and they need a venue that respects the rhythm of the underlying market rather than the always-on rhythm of crypto. Most of April was getting that infrastructure right and building a robust pricing design for when tradfi markets close. I'd rather launch a commodity market that behaves correctly than rush a placeholder out the door to hit a date.
Reliability
The unflashy work, but the work that decides whether a trading venue survives.
In four months of live trading, there were zero incidents that lost a trader money, zero unscheduled downtime that affected order entry, and zero situations where we couldn't fully account for a position. This stuff doesn't happen by accident - it's the result of a quiet but enormous amount of work on halt protocols, admin controls across every service, dead-letter queues on every messaging path, and observability on every hot path.
Worth calling out: this is also where being on Ethereum Mainnet pays off compared to a CEX. There's no "we're paused for maintenance, your funds are stuck" failure mode. Even when we deliberately halt the exchange, your collateral is sitting in a contract on Mainnet, and you can withdraw it at any time.
What This Means
The thing I keep coming back to is how different this update feels to write compared to the
last one
. That one was about a pivot - a vision, a rebuild, a set of bets we were placing on a blank page.
This one is about a venue that exists
.
That traders use. That processes real volume. That handles its own liquidations and ships new features every week.
The roadmap we put out in March was ambitious on purpose: multi-collateral margin, commodities, forex, launching SLP to the public, basis vaults, and sUSD reborn as a delta-hedged digital dollar. It is an incredible amount of work to achieve in a year. We’re four months in, and the cadence is right. The April promises are landing. The Q2 targets are queued up behind them, and the H2 timelines are shaping up as intended right now.
We are not done. We are nowhere near done. There is no version of this where I write a triumphant "we made it" post in December. Building a top-tier perps venue is not the kind of work that has an end; it's the kind of work that grows more interesting as more capital, more traders, and more integrations show up.
But for the first time in a long time, the question isn't "can Synthetix execute on its vision". It's "how fast can we open the doors?”
That's a much better problem to have.
About Synthetix
Synthetix is the first decentralized perpetual futures protocol built on Ethereum Mainnet, powered by the SNX token. Synthetix Mainnet offers offchain order matching on a high-performance central limit order book with onchain settlement on Ethereum, the world's most secure smart contract platform.
Need more info?
See
Infinex Support
for detailed instructions on account creation and more. For information about sUSD, see the
Synthetix Help Center.
Join the Community
Follow Synthetix as we usher in perps on Ethereum Mainnet.
Join the conversation:
discord.gg/synthetix
Subscribe to Telegram:
t.me/+v80TVt0BJN80Y2Yx
Follow on X:
x.com/synthetix
Sign up for updates like this.
Enter your email
Subscribe