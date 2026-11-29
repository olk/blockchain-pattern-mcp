---
title: Lockup Linear | Sablier Docs
id: lockup-linear-sablier-docs
tags:
- sablier
created: '2026-10-24T11:29:23.284310Z'
source: https://docs.sablier.com/guides/lockup/examples/create-stream/lockup-linear
source_domain: docs.sablier.com
fetched_at: '2026-10-24T11:29:23.283535Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Lockup Linear | Sablier Docs
Skip to main content
Copy for LLM
On this page
Linear streams are streams with a linear distribution function. In this guide, we will show you how to create a Lockup
Linear stream using Solidity.
This guide assumes that you have already gone through the
Token Distribution
section.
caution
The code in this guide is not production-ready, and is implemented in a simplistic manner for the purpose of learning.
Set up a contract
​
Declare the Solidity version used to compile the contract:
```
loading...
```
Import the relevant symbols from
`@sablier/lockup`
:
```
loading...
```
Create a contract called
`LockupLinearStreamCreator`
, and declare a constant
`DAI`
of type
`IERC20`
and a constant
`LOCKUP`
of type
`ISablierLockup`
:
```
loading...
```
In the code above, the contract addresses are hard-coded for demonstration purposes. However, in production, you would
likely use input parameters to allow flexibility in changing the addresses.
Also, these addresses are deployed on Ethereum Sepolia. If you need to work with a different chain,
Lockup
addresses can be obtained from the
Lockup
Deployments
page.
There are two create functions in the Lockup contract that can be used to create Linear streams:
`createWithDurationsLL`
: takes duration and calculates the start and end timestamps based on the provided durations.
`createWithTimestampsLL`
: takes start and end timestamps.
Which one you choose depends upon your use case. In this guide, we will use
`createWithDurationsLL`
.
Function definition
​
Define a function called
`createStream`
which takes a single parameter
`depositAmount`
, and which returns the id of the
created stream:
```
loading...
```
ERC-20 steps
​
To create a stream, the caller must approve the creator contract to pull the tokens from the calling address's account.
Then, we have to approve the Lockup contract to pull the tokens that the creator contract will be in possession of after
they are transferred from the calling address (you):
```
loading...
```
For more guidance on how to approve and transfer ERC-20 tokens, see
this article
on the Ethereum website.
Parameters
​
The parameters for
`createWithDurationsLL`
include
`Lockup.CreateWithDurations`
(a shared
struct across all the lockup streams),
`LockupLinear.UnlockAmounts`
, a
`uint40 granularity`
, and
`LockupLinear.Durations`
.
Let's review each parameter in detail.
Create With Durations
​
```
loading...
```
Sender
​
The address distributing the tokens, with the ability to cancel the stream:
```
loading...
```
Recipient
​
The address receiving the tokens:
```
loading...
```
Deposit amount
​
The deposit amount of ERC-20 tokens to be paid, denoted in units of the token's decimals.
```
loading...
```
Token
​
The contract address of the ERC-20 token distributed by the stream. In this example, we will use DAI:
```
loading...
```
Cancelable
​
Boolean that indicates whether the stream will be cancelable or not.
```
loading...
```
Transferable
​
Boolean that indicates whether the stream will be transferable or not.
```
loading...
```
Unlock Amounts
​
Struct containing details on unlock amounts at start time and at cliff time.
```
loading...
```
Granularity
​
The smallest step in time (in seconds) between two consecutive token unlocks. A value of zero is a sentinel for 1
second. For standard linear distribution behavior, use
`1 seconds`
. For periodic unlock patterns (e.g., weekly), use the
period duration (e.g.,
`1 weeks`
).
```
loading...
```
Durations
​
Struct containing (i) cliff duration and (ii) total stream duration, both denoted in seconds.
```
loading...
```
Invoke the create function
​
With all parameters set, we can now call the
`createWithDurationsLL`
function, and assign the id of the newly created
stream to a variable:
```
loading...
```
Full code
​
Below you can see the full code. You can also access the code on GitHub through
this link
.
Lockup Linear Stream Creator
```
loading...
```
Set up a contract
Function definition
ERC-20 steps
Parameters
Create With Durations
Unlock Amounts
Granularity
Durations
Invoke the create function
Full code