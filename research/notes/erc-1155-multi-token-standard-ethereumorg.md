---
title: ERC-1155 Multi-Token Standard | ethereum.org
id: erc-1155-multi-token-standard-ethereumorg
tags:
- semifungible
created: '2026-10-24T11:16:11.136830Z'
source: https://ethereum.org/developers/docs/standards/tokens/erc-1155/
source_domain: ethereum.org
fetched_at: '2026-10-24T11:16:11.135464Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

ERC-1155 Multi-Token Standard | ethereum.org
Skip to main content
Change page
ERC-1155 Multi-Token Standard
Copy .md
Copy .md
Edit page
(opens in a new tab)
On this page
Introduction
A standard interface for contracts that manage multiple token types. A single deployed contract may include any combination of fungible tokens, non-fungible tokens or other configurations (e.g., semi-fungible tokens).
What is meant by Multi-Token Standard?
The idea is simple and seeks to create a smart contract interface that can represent and control any number of fungible and non-fungible token types. In this way, the ERC-1155 token can do the same functions as an
ERC-20
and
ERC-721
token, and even both at the same time. It improves the functionality of both the ERC-20 and ERC-721 standards, making it more efficient and correcting obvious implementation errors.
The ERC-1155 token is described fully in
EIP-1155
(opens in a new tab)
.
Prerequisites
To better understand this page, we recommend you first read about
token standards
,
ERC-20
, and
ERC-721
.
ERC-1155 Functions and Features:
Batch Transfer
: Transfer multiple assets in a single call.
Batch Balance
: Get the balances of multiple assets in a single call.
Batch Approval
: Approve all tokens to an address.
Hooks
: Receive tokens hook.
NFT Support
: If supply is only 1, treat it as NFT.
Safe Transfer Rules
: Set of rules for secure transfer.
Batch Transfers
The batch transfer works very similar to regular ERC-20 transfers. Let's look at the regular ERC-20
`transferFrom`
function:
```
// ERC-20
function transferFrom(address from, address to, uint256 value) external returns (bool);

// ERC-1155
function safeBatchTransferFrom(
    address _from,
    address _to,
    uint256[] calldata _ids,
    uint256[] calldata _values,
    bytes calldata _data
) external;
```
Copy
Solidity
Show all
(
11
)
The only difference in ERC-1155 is that we pass the values as an array and we also pass an array of ids. For example given
`ids=[3, 6, 13]`
and
`values=[100, 200, 5]`
, the resulting transfers will be
Transfer 100 tokens with id 3 from
`_from`
to
`_to`
.
Transfer 200 tokens with id 6 from
`_from`
to
`_to`
.
Transfer 5 tokens with id 13 from
`_from`
to
`_to`
.
In ERC-1155 we only have
`transferFrom`
, no
`transfer`
. To use it like a regular
`transfer`
, just set the from address to the address that's calling the function.
Batch Balance
The respective ERC-20
`balanceOf`
call likewise has its partner function with batch support. As a reminder, this is the ERC-20 version:
```
// ERC-20
function balanceOf(address owner) external view returns (uint256);

// ERC-1155
function balanceOfBatch(
    address[] calldata _owners,
    uint256[] calldata _ids
) external view returns (uint256[] memory);
```
Copy
Solidity
Even simpler for the balance call, we can retrieve multiple balances in a single call. We pass the array of owners, followed by the array of token ids.
For example given
`_ids=[3, 6, 13]`
and
`_owners=[0xbeef..., 0x1337..., 0x1111...]`
, the return value will be
```
[
    balanceOf(0xbeef...),
    balanceOf(0x1337...),
    balanceOf(0x1111...)
]
```
Copy
Solidity
Batch Approval
```
// ERC-1155
function setApprovalForAll(
    address _operator,
    bool _approved
) external;

function isApprovedForAll(
    address _owner,
    address _operator
) external view returns (bool);
```
Copy
Solidity
Show all
(
10
)
The approvals are slightly different than ERC-20. Instead of approving specific amounts, you set an operator to approved or not approved via
`setApprovalForAll`
.
Reading the current status can be done via
`isApprovedForAll`
. As you can see, it's an all-or-nothing operation. You cannot define how many tokens to approve or even which token class.
This is intentionally designed with simplicity in mind. You can only approve everything for one address.
Receive Hook
```
function onERC1155BatchReceived(
    address _operator,
    address _from,
    uint256[] calldata _ids,
    uint256[] calldata _values,
    bytes calldata _data
) external returns(bytes4);
```
Copy
Solidity
Given the
EIP-165
(opens in a new tab)
support, ERC-1155 supports receive hooks for smart contracts only. The hook function must return a magic predefined bytes4 value which is given as:
```
bytes4(keccak256("onERC1155BatchReceived(address,address,uint256[],uint256[],bytes)"))
```
Copy
Solidity
When the receiving contract returns this value, it is assumed the contract accepts the transfer and knows how to handle the ERC-1155 tokens. Great, no more stuck tokens in a contract!
NFT Support
When the supply is just one, the token is essentially a non-fungible token (NFT). And as is standard for ERC-721, you can define a metadata URL. The URL can be read and modified by clients, see
here
(opens in a new tab)
.
Safe Transfer Rule
We've touched on a few safe transfer rules already in the previous explanations. But let's look at the most important of the rules:
The caller must be approved to spend the tokens for the
`_from`
address or the caller must equal
`_from`
.
The transfer call must revert if
`_to`
address is 0.
length of
`_ids`
is not the same as length of
`_values`
.
any of the balance(s) of the holder(s) for token(s) in
`_ids`
is lower than the respective amount(s) in
`_values`
sent to the recipient.
any other error occurs.
Note
: All batch functions including the hook also exist as versions without batch. This is done for gas efficiency, considering transferring just one asset will likely still be the most commonly used way. We've left them out for simplicity in the explanations, including safe transfer rules. The names are identical, just remove the 'Batch'.
Further reading
EIP-1155: Multi Token Standard
(opens in a new tab)
ERC-1155: Openzeppelin Docs
(opens in a new tab)
ERC-1155: GitHub Repo
(opens in a new tab)
Alchemy NFT API
(opens in a new tab)