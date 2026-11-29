---
title: Interest Rate Strategy | Aave Protocol Documentation
id: interest-rate-strategy-aave-protocol-documentation
tags:
- interest-rate
created: '2026-10-24T10:25:00.070851Z'
source: https://www.aave.com/docs/aave-v3/smart-contracts/interest-rate-strategy
source_domain: www.aave.com
fetched_at: '2026-10-24T10:25:00.070114Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Interest Rate Strategy | Aave Protocol Documentation
Interest Rate Strategy
#
Copy
Copy for LLM
Borrow / Withdraw
Supply / Repay
Borrow rate
Supply rate
Implements the calculation of the interest rates depending on the reserve state. The model of interest rate is based on two slopes, one before the
`OPTIMAL_USAGE_RATIO`
point of usage and another from that point to 100%.
An instance of this same contract can't be used across different Aave markets
due to the caching of the
PoolAddressesProvider
.
The source code is available on
GitHub
.
View Methods
#
Copy
getVariableRateSlope1
#
Copy
```
function getVariableRateSlope1(address reserve) external view returns (uint256)
```
Returns the variable rate slope below the optimal usage ratio for the specified reserve. This is the variable rate when the usage ratio is between 0 and
`OPTIMAL_USAGE_RATIO`
.
Input Parameters:
#
Copy
Name
Type
Description
reserve
`address`
The address of the reserve
Return Values:
#
Copy
Type
Description
`uint256`
The variable rate slope
getVariableRateSlope2
#
Copy
```
function getVariableRateSlope2(address reserve) external view returns (uint256)
```
Returns the variable rate slope above the optimal usage ratio for the specified reserve. This is the variable rate when the usage ratio is greater than
`OPTIMAL_USAGE_RATIO`
.
Input Parameters:
#
Copy
Name
Type
Description
reserve
`address`
The address of the reserve
Return Values:
#
Copy
Type
Description
`uint256`
The variable rate slope
getBaseVariableBorrowRate
#
Copy
```
function getBaseVariableBorrowRate(address reserve) external view override returns (uint256)
```
Returns the base variable borrow rate for the specified reserve.
Input Parameters:
#
Copy
Name
Type
Description
reserve
`address`
The address of the reserve
Return Values:
#
Copy
Type
Description
`uint256`
The base variable borrow rate, expressed in ray
getMaxVariableBorrowRate
#
Copy
```
function getMaxVariableBorrowRate(address reserve) external view override returns (uint256)
```
Returns the maximum variable borrow rate for the specified reserve.
Input Parameters:
#
Copy
Name
Type
Description
reserve
`address`
The address of the reserve
Return Values:
#
Copy
Type
Description
`uint256`
The maximum variable borrow rate, expressed in ray
calculateInterestRates
#
Copy
```
function calculateInterestRates(    DataTypes.CalculateInterestRatesParams memory params) external view override returns (uint256, uint256)
```
Calculates the interest rates depending on the reserve's state and configurations. This function returns only two values: the liquidity rate and the variable borrow rate.
Input Parameters:
#
Copy
Name
Type
Description
params
`DataTypes.CalculateInterestRatesParams`
The parameters needed to calculate interest rates
The
`DataTypes.CalculateInterestRatesParams`
struct is composed of the following fields:
Name
Type
Description
unbacked
`uint256`
The amount of unbacked tokens
liquidityAdded
`uint256`
The liquidity added during the operation
liquidityTaken
`uint256`
The liquidity taken during the operation
totalDebt
`uint256`
The total borrowed from the reserve
reserveFactor
`uint256`
The reserve portion of the interest that goes to the treasury of the market
reserve
`address`
The address of the reserve
usingVirtualBalance
`bool`
Flag to indicate if the virtual balance is being used
virtualUnderlyingBalance
`uint256`
The virtual balance of underlying asset used for mintable assets
Return Values:
#
Copy
Name
Type
Description
liquidityRate
`uint256`
The liquidity rate, expressed in ray
variableBorrowRate
`uint256`
The variable borrow rate, expressed in ray
Previous
Tokenization
Next
Access Control Manager