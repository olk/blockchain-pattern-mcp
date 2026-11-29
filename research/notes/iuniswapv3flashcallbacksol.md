---
title: IUniswapV3FlashCallback.sol
id: iuniswapv3flashcallbacksol
tags:
- flash-swap
- flash-swap-verified
created: '2026-10-24T10:20:44.264565Z'
updated: '2026-10-24T10:22:33.425144Z'
source: https://raw.githubusercontent.com/Uniswap/v3-core/main/contracts/interfaces/callback/IUniswapV3FlashCallback.sol
source_domain: raw.githubusercontent.com
fetched_at: '2026-10-24T10:20:44.263998Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

// SPDX-License-Identifier: GPL-2.0-or-later
pragma solidity >=0.5.0;

/// @title Callback for IUniswapV3PoolActions#flash
/// @notice Any contract that calls IUniswapV3PoolActions#flash must implement this interface
interface IUniswapV3FlashCallback {
    /// @notice Called to `msg.sender` after transferring to the recipient from IUniswapV3Pool#flash.
    /// @dev In the implementation you must repay the pool the tokens sent by flash plus the computed fee amounts.
    /// The caller of this method must be checked to be a UniswapV3Pool deployed by the canonical UniswapV3Factory.
    /// @param fee0 The fee amount in token0 due to the pool by the end of the flash
    /// @param fee1 The fee amount in token1 due to the pool by the end of the flash
    /// @param data Any data passed through by the caller via the IUniswapV3PoolActions#flash call
    function uniswapV3FlashCallback(
        uint256 fee0,
        uint256 fee1,
        bytes calldata data
    ) external;
}