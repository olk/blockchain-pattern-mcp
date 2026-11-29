---
title: Get Started with Uniswap v3 Flash Swaps | Uniswap Developers
id: get-started-with-uniswap-v3-flash-swaps-uniswap-developers
tags:
- flash-swap
- flash-swap-verified
created: '2026-10-24T10:20:43.326831Z'
updated: '2026-10-24T10:22:32.866456Z'
source: https://developers.uniswap.org/docs/protocols/v3/guides/flash-swaps/getting-started
source_domain: developers.uniswap.org
fetched_at: '2026-10-24T10:20:43.325691Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Get Started with Uniswap v3 Flash Swaps | Uniswap Developers
LLMs.txt: agent-readable Markdown index of this site at /llms.txt
Copy Markdown
Open in...
This page documents
Uniswap v3
.
See
Uniswap v4
for the current version.
Get Started with Uniswap v3 Flash Swaps
Set up a Uniswap v3 flash swap environment and prepare the contract workflow end to end.
In this guide, we will write a smart contract that calls
`flash`
on a v3 pool and swaps the full amount withdrawn of
`token0`
and
`token1`
in the corresponding pools with the same token pair - but different fee tiers. After the swap, the contract will pay back the first pool and transfer profits to the original calling address.
The ability to make a profit comes from the difference in the price ratio between
`token0`
and
`token1`
in the different pools, not necessarily from the different fee tiers. While the fee tiers can affect the overall cost of the trade, the primary factor that allows for profitable swaps is the difference in price ratios.
The contract is designed to withdraw tokens from a v3 pool, swap them in a different v3 pool with the same token pair but different price ratio and fee tier, and then pay back the original pool and transfer any profits to the calling address. By swapping the tokens in a different pool with a different price ratio, the contract is able to take advantage of the price difference and make a profit.
The fees charged by the pools have an impact on the profitability of the trade. Lower fees can make it easier to profit from the trade because the price difference needed to cover the fees and still make a profit is smaller. However, other factors such as the amount of liquidity available in the pools, slippage, gas fees, and market volatility also play a role in determining the profitability of the trade. So while lower fees can make it easier to profit from a trade, it's not the only factor to consider.
This code is intended to be just an example. For this reason, readers should do their own research to avoid losing their funds.
Flash Transactions Overview
Flash transactions are an approach to transferring tokens on Ethereum that transfer token balances
before
the necessary conditions are met for those balances to be transferred. In the context of a swap, this would mean the output is sent from the swap before the input is received.
Uniswap v3 introduces a new function,
`flash`
, within the Pool contract.
`Flash`
withdraws a specified amount of both
`token0`
and
`token1`
to the
`recipient`
address. The withdrawn amount, plus the swap fees, will be due to the pool at the end of the transaction.
`flash`
includes a fourth parameter,
`data`
, which allows the caller to abi.encode any necessary data to be passed through the function and decoded later.
```
    function flash(
        address recipient,
        uint256 amount0,
        uint256 amount1,
        bytes calldata data
    ) external override lock noDelegateCall {
```
The Flash Callback
`flash`
will withdraw the tokens, but how are they paid back? To understand this, we must look inside the flash function code. midway through the
flash
function, we see this:
```
IUniswapV3FlashCallback(msg.sender).uniswapV3FlashCallback(fee0, fee1, data);
```
This step calls the
`FlashCallback`
function on
`msg.sender`
- which passes the fee data needed to calculate the balances due to the pool, as well as any data encoded into the
`data`
parameter.
In v3 there are three separate callback functions,
`uniswapV3SwapCallback`
,
`uniswapV3MintCallback`
, and
`uniswapV3FlashCallback`
, each available to be overridden with custom logic. To write our arbitrage contract, we'll be calling
`flash`
and overriding the
`uniswapV3FlashCallback`
with the steps needed to finish executing our transaction.
Inheriting the v3 Contracts
Inherit
`IUniswapV3FlashCallback`
and
`PeripheryPayments`
, as we will use each in our program. Note these two inherited contracts already extend many other contracts that we will be using, such as
`LowGasSafeMath`
which we
attach
, to types
`uint256`
and
`int256`
.
```
contract PairFlash is IUniswapV3FlashCallback, PeripheryPayments {
    using LowGasSafeMath for uint256;
    using LowGasSafeMath for int256;
```
Declare an immutable public variable
`swapRouter`
of type
`ISwapRouter`
:
```
    ISwapRouter public immutable swapRouter;
```
Declare the constructor here, which is executed once when the contract is deployed. Our constructor hardcodes the address of the v3 router, factory, and the address of weth9, the
ERC-20 wrapper
for ether.
```
    constructor(
        ISwapRouter _swapRouter,
        address _factory,
        address _WETH9
    ) PeripheryImmutableState(_factory, _WETH9) {
        swapRouter = _swapRouter;
    }
```
The full import section and contract declaration:
```
pragma solidity =0.7.6;
pragma abicoder v2;

import '@uniswap/v3-core/contracts/interfaces/callback/IUniswapV3FlashCallback.sol';
import '@uniswap/v3-core/contracts/libraries/LowGasSafeMath.sol';

import '@uniswap/v3-periphery/contracts/base/PeripheryPayments.sol';
import '@uniswap/v3-periphery/contracts/base/PeripheryImmutableState.sol';
import '@uniswap/v3-periphery/contracts/libraries/PoolAddress.sol';
import '@uniswap/v3-periphery/contracts/libraries/CallbackValidation.sol';
import '@uniswap/v3-periphery/contracts/libraries/TransferHelper.sol';
import '@uniswap/v3-periphery/contracts/interfaces/ISwapRouter.sol';

contract PairFlash is IUniswapV3FlashCallback, PeripheryPayments {
    using LowGasSafeMath for uint256;
    using LowGasSafeMath for int256;

    ISwapRouter public immutable swapRouter;

    constructor(
        ISwapRouter _swapRouter,
        address _factory,
        address _WETH9
    ) PeripheryImmutableState(_factory, _WETH9) {
        swapRouter = _swapRouter;
    }
}
```
Where to Go Next
Calling Flash
The Flash Callback
The Final Contract
The Full Contract
Calling Flash
On this page
Flash Transactions Overview
The Flash Callback
Inheriting the v3 Contracts
Where to Go Next
Feedback