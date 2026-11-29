---
title: 'ERC-4626 Tokens in DeFi: Exchange Rate Manipulation Risks'
id: erc-4626-tokens-in-defi-exchange-rate-manipulation-risks
tags:
- erc4626
created: '2026-10-24T10:06:33.824627Z'
source: https://www.openzeppelin.com/news/erc-4626-tokens-in-defi-exchange-rate-manipulation-risks
source_domain: www.openzeppelin.com
fetched_at: '2026-10-24T10:06:33.823626Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

ERC-4626 Tokens in DeFi: Exchange Rate Manipulation Risks
S&P Global Enters Agreement to Acquire OpenZeppelin
|
Read the announcement
May 22, 2025
May 22, 2025
Henrique Scocco
Introduction
With the emergence of the ERC-4626 standard, its growing adoption since mid-2022 has positively influenced the use of tokenized vaults across DeFi protocols. However, its unique characteristics and exchange rate functionalities introduce inherent risks for protocols that are not adequately prepared to handle tokens capable of organic inflation.
This article explains the risks involved in integrating ERC-4626 tokens into various protocols and demonstrates how their built-in features—while not vulnerabilities in themselves—can still lead to critical exploits if not properly managed.
What are Yield-Bearing Vaults?
Before diving into ERC-4626, it is essential to understand how yield-bearing vaults work.
Yield-bearing vaults are smart contracts designed to optimize and maximize returns from deposited tokens. These vaults have an underlying asset, such as USDT, which users can deposit to start earning yield.
The generated yields come from multiple strategies executed across various DeFi protocols, including lending, borrowing, liquidity provisioning, staking, and arbitrage.
Each vault's profit strategy depends on its specific smart contract implementation. Typically, a yield-bearing vault ranks different protocols according to their profitability, allocating portions of the pooled assets to the most profitable protocols while maintaining reserves for withdrawals.
Users depositing assets into a vault receive shares—tokens representing their proportional ownership of the vault. These shares can later be redeemed for the initial deposit + any earned returns.
A simplified representation of a yield-bearing vault would look like this:
User deposits assets → Receives proportional shares
Vault allocates assets to yield-generating strategies
Yield accrues, increasing the vault's total assets
User redeems shares → Receives initial deposit + proportional yield
The ERC-4626 Standard
ERC-4626 is an extension of the ERC-20 standard and was introduced to standardize the creation of tokenized vaults, which can be used, for example, to create the yield-bearing vaults explained above. However, its utility extends beyond just yield-bearing vaults, and it also supports other token structures like liquid staking tokens (LSTs) or rebasing tokens in order to facilitate integration with other DeFi protocols. The standard establishes a universal interface facilitating consistent methods for deposits and withdrawals with accrued interest or yields.
However, it is crucial to emphasize that ERC-4626 vaults themselves do not execute yield strategies. Their functionality focuses solely on managing deposits and redemptions, allowing users to retrieve more tokens for the same amount of shares as the vault's underlying asset balance increases.
How ERC-4626 Works
When creating an ERC-4626 vault, developers must define an underlying asset token address (e.g., USDT). Users then deposit this asset into the ERC-4626 vault contract, receiving shares in return. The amount of shares received represents a user's proportional stake in the vault.
As the vault accumulates more assets—whether from yield farming, investments, or donations—the shares appreciate proportionally. Users redeem their shares to receive their original tokens plus their share of any additional gains accumulated by the vault.
Understanding the Math Behind Shares
In ERC-4626, the functions for depositing assets (
`deposit/mint`
) and redeeming assets (
`withdraw/redeem`
) utilize internal conversion functions (
`convertToShares`
and
`convertToAssets`
). These functions handle conversions between the underlying asset and shares, ensuring accurate proportional distribution.
Though it may seem complex at first, the exchange calculation between assets and shares is relatively simple, resembling a basic
rule of three
:
```
/**
 * @dev Internal conversion function (from assets to shares) with support for rounding direction.
 */
function _convertToShares(uint256 assets, Math.Rounding rounding) internal view virtual returns (uint256) {
    return assets.mulDiv(totalSupply() + 10 ** _decimalsOffset(), totalAssets() + 1, rounding);
}

/**
 * @dev Internal conversion function (from shares to assets) with support for rounding direction.
 */
function _convertToAssets(uint256 shares, Math.Rounding rounding) internal view virtual returns (uint256) {
    return shares.mulDiv(totalAssets() + 1, totalSupply() + 10 ** _decimalsOffset(), rounding);
}
```
When users deposit assets, both the vault's
`totalAssets`
and
`totalSupply`
(shares outstanding) increase proportionally.
Users only profit when the vault's
`totalAssets`
increase independently of
`totalSupply`
. This happens if the vault generates additional assets through yield farming, investments, or direct asset donations.
In other words, user profitability from shares is strictly tied to the organic growth of the vault's total assets, not from subsequent deposits by other users.
Note:
In conversion calculations, the
`_decimalsOffset()`
function is used to determine virtual share rates as a safety measure to mitigate the impact and profitability of vault inflation attacks. For more details about this specific attack type, please refer to our blog post:
A Novel Defense Against ERC-4626 Inflation Attacks
.
The Exchange Rate Manipulation
Due to the inherent functionality of ERC-4626 vaults, protocols integrating these tokens typically use the vault's internal exchange rate (assets per share) as a reference for pricing the tokens.
For example, consider a protocol that integrates a tokenized vault such as wUSDM (an ERC-4626 token). To price wUSDM in USD, the protocol:
calls the
`convertToAssets`
function on the vault contract to determine how many underlying assets (USDM) one share (wUSDM) currently represents
utilizes a reliable USDM/USD price feed to convert this amount into a final USD price
However, relying on internal exchange rates exposes protocols to a specific form of price manipulation known as the "Direct Donation Attack." In this scenario, a malicious actor inflates the vault’s
`totalAssets`
by directly donating assets. This is fundamentally different from a typical deposit because no new shares are created during this direct donation process.
Consequently, while a regular deposit would proportionally increase both the
`totalAssets`
and
`totalSupply`
(the number of shares), thereby preserving the share's value, a direct donation exclusively increases the
`totalAssets`
. This results in an immediate increase in the value represented by each existing share, creating significant risks for protocols unprepared for such rapid and unpredictable price movements.
Risks for Lending Protocols
In the context of lending protocols, when the exchange rate is determined directly from the vault contract and the ERC-4626 tokens are used as base assets (assets available for borrowing), inflation via donation attacks presents two major risks:
Unexpected Liquidations:
A significant increase in token valuation can abruptly raise user Loan-to-Value (LTV) ratios, potentially causing liquidations that borrowers did not anticipate.
Accumulation of Bad Debt:
If the price increase from asset donations is substantial enough to push users' LTV ratios above 100%, the protocol will accrue bad debt.
Practical Exploitation Scenario
Consider a lending protocol utilizing wUSDM as its base asset, and observe the following scenario:
An attacker deposits exactly $4,000,000 in collateral.
Then, the attacker borrows precisely $3,200,000 worth of wUSDM, establishing an 80% LTV ratio.
Next, exploiting the relatively low liquidity of the vault:
The attacker donates exactly $320,000 USDM directly into the wUSDM vault.
Due to low liquidity, this modest donation inflates the asset value per share significantly, increasing the price of wUSDM by exactly 50%.
As a consequence:
The attacker’s original borrowed amount ($3,200,000) minus the donation ($320,000) becomes effectively valued at $2,880,000 before inflation.
Post-donation inflation raises this amount by 1.5x to precisely $4,320,000.
This manipulation yields the attacker an immediate profit of $320,000, moving their effective LTV from 80% to 120%, causing bad debt for the protocol.
This clearly illustrates how lending protocols can suffer from bad debt if they fail to adequately handle ERC-4626 token inflation risks.
Risks for Protocols Relying on AMM TWAPs
The issues previously described concerning the manipulation of ERC-4626 token valuations become particularly pronounced in protocols that use Time-Weighted Average Price (TWAP) oracles from Automated Market Makers (AMMs). Typically, TWAP oracles help prevent sudden price manipulations by averaging token prices over extended periods.
However, ERC-4626 tokens are fundamentally different. When an attacker inflates the total asset count of an ERC-4626 vault, the increase is permanent. This permanence means that arbitrageurs, who would normally restore equilibrium by correcting token prices for standard ERC-20 assets, are unable to correct the ERC-4626 token price inflation. Instead, the attacker themselves captures the arbitrage immediately, locking the AMM price into alignment with the inflated vault price.
This results in an unavoidable gradual increase in the TWAP over its averaging period (commonly 30 minutes). An attacker who anticipates this predictable rise in price can exploit protocols that rely on AMM TWAP oracles initially recording lower token valuations.
As this price inflation occurs organically and irreversibly, usual market corrective actions like additional minting or redeeming by other users have no effect. Consequently, stopping the attack requires impractical measures such as:
Users completely withdrawing their assets (highly unlikely in practice)
Protocol administrators swiftly pausing the market (challenging if governance votes are required)
Manually resetting prices, an intervention often impractical in decentralized environments
Thus, protocols integrating ERC-4626 tokens with AMM TWAP oracles must recognize this unique risk of arbitrary manipulations.
The Recent Venus Exploit
Historically, there have been multiple critical exploits involving the price manipulation of ERC-4626 tokens, most notable being the 2021 attack against
CREAM Finance
. More recently, in February 2025, the Venus protocol experienced a similar attack on the ZKsync network, resulting in an attacker profiting approximately 86 WETH while leaving the protocol with significant bad debt. The attacker’s transaction can be found
here
.
Several factors enabled this exploitation:
The vault's low liquidity for wUSDM on ZKsync.
Using wUSDM (an ERC-4626 token) as a borrowable base asset.
Lack of protective measures against aggressive price manipulation.
To clearly illustrate how this exploit unfolded, we'll break it down into four key phases.
Phase 1: Leverage
Initially, the attacker borrowed 2100 WETH via a flash loan from AAVE, subsequently depositing these tokens into the Venus protocol to enhance borrowing capabilities.
Utilizing two separate accounts (Account A and Account B), the attacker performed multiple loops of borrowing and redepositing wUSDM:
Account A borrowed 466,000 wUSDM from the Venus pool and transferred these tokens to Account B.
Account B redeposited (supplied) the borrowed wUSDM into Venus, artificially inflating Account B’s recorded supply balance.
By repeatedly conducting these borrowing and redeposit cycles, Account A reached its maximum borrowing limit (collateral factor), while Account B amassed a considerable supply record.
Phase 2: Inflation
In the final leverage loop, Account B minted 303,000 wUSDM, transferring 107,000 wUSDM back to Account A, retaining 55,000 wUSDM.
Account A then borrowed an additional 303,000 wUSDM, totaling 411,000 wUSDM, and redeemed these for 439,000 USDM.
These USDM tokens were donated directly to the vault, inflating the wUSDM price approximately 1.7 times due to low vault liquidity.
Phase 3: Liquidation
Following the inflation, Account A’s loan became severely undercollateralized, allowing Account B to initiate liquidations:
Account B repeatedly liquidated Account A using its 55,000 wUSDM balance, exchanging wUSDM for WETH.
Account B continuously replenished its wUSDM balance from its inflated deposit recorded on the protocol, repeating this process until Account A’s debt was entirely liquidated.
Phase 4: Final Borrow
At the liquidation's conclusion, Account B retrieved approximately 1498 WETH and still maintained additional borrowing power due to the inflated deposit value. This allowed Account B to borrow an additional 162 WETH from the protocol. All WETH was subsequently transferred back to Account A.
Outcome
Ultimately, the attacker netted approximately 2186 WETH (1498 WETH from liquidation, 526 WETH unused from initial collateral, and 162 WETH borrowed post-liquidation), resulting in a profit of about 86 WETH and substantial bad debt for the Venus protocol.
Secure Integration Strategies
To effectively mitigate the risks outlined above, protocols integrating with ERC-4626 tokens must implement robust security measures. These may include adopting a Correlated-Assets Price Oracle (CAPO) to prevent rapid and excessive price inflation, as well as a rapid-response Kill-Switch mechanism to swiftly address severe volatility and manipulation attempts.
Correlated-Assets Price Oracle (CAPO)
A CAPO helps prevent sudden and aggressive asset price inflation by limiting how quickly an asset's exchange rate can increase over a specified timeframe. CAPO sets predefined constraints, including:
Snapshot Timestamp:
The initial timestamp marking the reference point for the exchange rate.
Snapshot Ratio:
The initial recorded exchange rate of the asset.
Max Yearly Ratio Growth Percent:
The maximum allowable yearly growth percentage of the asset's exchange rate.
The CAPO logic is straightforward:
Fetch Asset Price:
Retrieve the current asset exchange rate.
Compare with Maximum Rate:
Dynamically calculate the maximum allowable rate based on the snapshot ratio and allowed growth.
Return Adjusted Price:
If the current exchange rate exceeds the maximum rate, return the capped rate.
Otherwise, return the actual current exchange rate.
This strategy ensures that price manipulation via donation or other aggressive inflation tactics can be effectively controlled.
Rapid-Response Kill Switch
A kill-switch function, similar to the mechanism employed by AAVE, offers a rapid-response safeguard against extreme market volatility or manipulation. Unlike manual or governance-based emergency measures that can be slow and inefficient, a kill switch can immediately pause market activities when severe anomalies are detected, significantly reducing the risk of catastrophic outcomes.
This rapid-response mechanism can be implemented through:
Automated smart contract logic to halt borrowing or lending activities when prices deviate significantly from expected market values.
Administrative controls that enable protocol maintainers to respond swiftly to manipulation attempts or unusual market events, thereby enhancing protocol resilience.
Conclusion
This article explored the inherent risks associated with integrating ERC-4626 tokens into DeFi protocols, highlighting key vulnerabilities related to exchange rate manipulation via donation-based inflation attacks. Real-world cases, including the recent incident involving the Venus protocol, were analyzed to illustrate these risks clearly. Strategic defense measures, such as the implementation of a Correlated-Assets Price Oracle (CAPO) and a rapid-response Kill Switch, were also discussed. By proactively implementing robust protective measures, protocols can significantly reduce their exposure to manipulation risks and contribute to a more secure and stable DeFi ecosystem for all participants.