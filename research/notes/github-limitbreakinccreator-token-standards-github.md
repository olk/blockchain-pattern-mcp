---
title: GitHub - limitbreakinc/creator-token-standards · GitHub
id: github-limitbreakinccreator-token-standards-github
tags:
- royalty
created: '2026-10-24T11:14:01.703181Z'
source: https://github.com/limitbreakinc/creator-token-standards
source_domain: github.com
fetched_at: '2026-10-24T11:14:01.701455Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - limitbreakinc/creator-token-standards · GitHub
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
main
Branches
Tags
Go to file
Code
Open more actions menu
Latest commit
History
190 Commits
190 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.github
.github
lib
lib
script
script
src
src
test
test
.env.common
.env.common
.env.secrets.example
.env.secrets.example
.gitignore
.gitignore
.gitmodules
.gitmodules
LICENSE
LICENSE
README.md
README.md
RELEASE-NOTES.md
RELEASE-NOTES.md
SECURITY.md
SECURITY.md
foundry.toml
foundry.toml
remappings.txt
remappings.txt
View all files
Repository files navigation
Creator Token Standards
A backwards compatible library of NFT contract standards and mix-ins that power programmable royalty use cases and expand possible NFT use cases by introducing creator tokens.
Installation with Foundry
With an existing foundry project:
```
forge install OpenZeppelin/openzeppelin-contracts@v4.8.3
forge install chiru-labs/ERC721A@v4.2.3
forge install dmfxyz/murky
forge install limitbreakinc/creator-token-standards
```
Add a
`remappings.txt`
file to the root of your project and add the following contents to resolve imports.
```
@limitbreak/creator-token-standards/=lib/creator-token-standards/
@openzeppelin/=lib/openzeppelin-contracts/
ds-test/=lib/forge-std/lib/ds-test/src/
forge-std/=lib/forge-std/src/
murky/=lib/murky/src
erc721a/=lib/ERC721A/
```
Installation with Hardhat
With an existing hardhat project:
```
npm install --save @limitbreak/creator-token-standards
```
Note: Should be used in conjunection with openzeppelin v4.8.3
Usage
Once installed, you can use the contracts in the library by importing them.
Note: This contract library contains Initializable variations of several contracts an mix-ins.  The initialization functions are meant for use ONLY with EIP-1167 Minimal Proxies (Clones).  The use of the term "Initializable" is not meant to imply that these contracts are suitable for use in Upgradeable Proxy contracts.  This contract library should NOT be used in any upgradeable contract, as they do not provide storage-safety should additional contract variables be added in future versions.  Limit Break has no intentions to make this library suitable for upgradeability and developers are solely responsible for adapting the code should they use it in an upgradeable contract.
Cloning The Source Code
```
git clone https://github.com/limitbreakinc/creator-token-standards.git
```
Build
```
forge build
```
Test
```
forge test
```
Code Coverage
```
./scripts/test/generate-coverage-report.sh
```
Documentation
```
forge doc -s
> Serving on: http://localhost:3000
```
Open a browser to
http://localhost:3000
to view docs.
Deploying The Registry
```
./script/common/0-create2-transfer-validator-v2.sh
./script/common/1-deploy-transfer-validator-v2.sh --gas-price <gas-price> --priority-gas-price <priority-gas-price> --chain-id <chain-id>
```
Overview
Extended NFT Standards
AdventureERC721
- Limit Break's adventure token standard that provides flexible hard and soft staking mechanics to enable on-chain adventures and quests.
ERC721C
- Extends OpenZeppelin's ERC721 implementation, adding creator-definable transfer security profiles that are the foundation for enforceable, programmable royalties.
ERC1155C
- Extends OpenZeppelin's ERC1155 implementation, adding creator-definable transfer security profiles that are the foundation for enforceable, programmable royalties.
AdventureERC721C
- Extends Limit Break's AdventureERC721 implementation, adding creator-definable transfer security profiles that are the foundation for enforceable, programmable royalties.
ERC721AC
- Extends Azuki's ERC721-A implementation, adding creator-definable transfer security profiles that are the foundation for enforceable, programmable royalties.
ERC20C
- Extends OpenZeppelin's ERC20 implementation, adding creator-definable transfer security profiles that are the foundation for enforceable, programmable royalties.
Wrapper Standards
ERC721CW
- Extends ERC721C and introduces opt-in staking/unstaking as a form of token wrapping/unwrapping. This is backwards compatible and enables any vanilla ERC721 token to be upgraded to an ERC721C with enhanced utility at the discretion of token holders who can choose whether to stake into the new state or not.
ERC1155CW
- Extends ERC1155C and introduces opt-in staking/unstaking as a form of token wrapping/unwrapping. This is backwards compatible and enables any vanilla ERC1155 token to be upgraded to an ERC1155C with enhanced utility at the discretion of token holders who can choose whether to stake into the new state or not.
AdventureERC721CW
- Extends AdventureERC721C and introduces opt-in staking/unstaking as a form of token wrapping/unwrapping. This is backwards compatible and enables any vanilla ERC721 token to be upgraded to an AdventureERC721C with enhanced utility at the discretion of token holders who can choose whether to stake into the new state or not.
ERC20CW
- Extends ERC20C and introduces opt-in staking/unstaking as a form of token wrapping/unwrapping. This is backwards compatible and enables any vanilla ERC20 token to be upgraded to an ERC20C with enhanced utility at the discretion of token holders who can choose whether to stake into the new state or not.
Interfaces
- for ease of integration, the following interfaces have been defined for 3rd party consumption
ICreatorToken
- Base interface for all Creator Token Implementations.
ICreatorTokenWrapperERC721
- Base interface for all Wrapper Creator Token ERC721 Implementations.
ICreatorTokenWrapperERC1155
- Base interface for all Wrapper Creator Token ERC1155 Implementations.
ICreatorTokenWrapperERC20
- Base interface for all Wrapper Creator Token ERC20 Implementations.
IEOARegistry
- Base interface for an EOA Registry.
ITransferValidator
- Base interface for a transfer validator to apply transfer security to token transfers.
Infrastructure
EOARegistry
- A deployable contract where users can sign a message to prove they are an EOA. A global community-use EOA registry will be deployed and made available as there is no real need for users to prove they are an EOA in more than one contract.
CreatorTokenTransferValidator
- Enables creators to set transfer security levels, create and manage whitelists/contract receiver allow lists, and apply their creator-defined policies to one or more creator token collections they own.  All the different implementations of creator token standards point to this registry for application of transfer security policies.
Programmable Royalty Sample Mix-Ins for ERC-721
ImmutableMinterRoyalties
- A mix-in that grants minters permanent royalty rights to the NFT token ID they minted.  Royalty fee cannot be changed.
MutableMinterRoyalties
- A mix-in that grants minters permanent royalty rights to the NFT token ID they minted.  Royalty fee for each token ID can be changed by the minter of that token id.
MinterCreatorSharedRoyalties
- A mix-in that grants minters a permanent share of royalty rights to the NFT token ID they minted.  Royalty fees for each token ID are shared between the NFT creator and the minter according to a ratio of shares defined at contract creation.  A payment splitter is created for each token ID to split funds between the minter and creator.
Miscellaneous
EOARegistryAccess
- A mix-in that can be applied to any contract that has a need to verify an arbitrary address is a verified EOA.
TransferValidation
- A mix-in that can be used to decompose _beforeTransferToken and _afterTransferToken into granular pre and post mint/burn/transfer validation hooks.  These hooks provide finer grained controls over the lifecycle of an ERC721 token.
Presets
ERC721CWPermanent
- does not allow unstaking to retrieve the wrapped token.
ERC721CWPaidUnstake
- allows unstaking with payment of an unstaking fee.
ERC721CWTimeLockedUnstake
-  allows unstaking any time after a time lock expires.
ERC1155CWPermanent
- does not allow unstaking to retrieve the wrapped token.
ERC1155CWPaidUnstake
- allows unstaking with payment of an unstaking fee.
ERC20CWPermanent
- does not allow unstaking to retrieve the wrapped token.
ERC20CWPaidUnstake
- allows unstaking with payment of an unstaking fee.
Examples
ERC721CWithImmutableMinterRoyalties
ERC721CWithMutableMinterRoyalties
ERC721CWithMinterCreatorSharedRoyalties
ERC721ACWithImmutableMinterRoyalties
ERC721ACWithMutableMinterRoyalties
ERC721ACWithMinterCreatorSharedRoyalties
AdventureERC721CWithImmutableMinterRoyalties
AdventureERC721CWithMutableMinterRoyalties
AdventureERC721CWithMinterCreatorSharedRoyalties
How To Guides
How To Build, Deploy, and Setup a Creator Token
Choose a standard (ERC721-C, ERC721-AC, AdventureERC721-C, ERC1155-C, or ERC20-C)
Inherit the selected standard and desired mix-ins.  The following example is a basic ERC721-C with an open mint and basic royalties.
```
pragma solidity ^0.8.4;

import "@limitbreak/creator-token-standards/src/access/OwnableBasic.sol";
import "@limitbreak/creator-token-standards/src/erc721c/ERC721C.sol";
import "@limitbreak/creator-token-standards/src/programmable-royalties/BasicRoyalties.sol";

contract ERC721CWithBasicRoyalties is OwnableBasic, ERC721C, BasicRoyalties {

    constructor(
        address royaltyReceiver_,
        uint96 royaltyFeeNumerator_,
        string memory name_,
        string memory symbol_) 
        ERC721OpenZeppelin(name_, symbol_) 
        BasicRoyalties(royaltyReceiver_, royaltyFeeNumerator_) {
    }

    function supportsInterface(bytes4 interfaceId) public view virtual override(ERC721C, ERC2981) returns (bool) {
        return super.supportsInterface(interfaceId);
    }

    function mint(address to, uint256 tokenId) external {
        _mint(to, tokenId);
    }

    function safeMint(address to, uint256 tokenId) external {
        _safeMint(to, tokenId);
    }

    function burn(uint256 tokenId) external {
        _burn(tokenId);
    }

    function setDefaultRoyalty(address receiver, uint96 feeNumerator) public {
        _requireCallerIsContractOwner();
        _setDefaultRoyalty(receiver, feeNumerator);
    }

    function setTokenRoyalty(uint256 tokenId, address receiver, uint96 feeNumerator) public {
        _requireCallerIsContractOwner();
        _setTokenRoyalty(tokenId, receiver, feeNumerator);
    }
}
```
Deploy and verify contract.  It is assumed developers already know how to do this, but instructions for
Foundry can be found here.
It is strongly encouraged to transfer ownership of your contracts to a multi-sig, such as Gnosis Safe and to require multiple keys to sign off on each transaction.
To configure collection security and trading settings, use
developers.apptokens.com
.
How To Use The Creator Token Transfer Validator To Manage Security Settings For Collections
View Creator Token Standards Documentation
.
Disclaimer
It is crucial to thoroughly test the integration of this mixin with your specific marketplace implementation to ensure the security and proper functioning of your platform. This mixin provides a general-purpose solution but may require adjustments or customizations depending on your use case.
Limit Break Curated Whitelist / Blacklist
Limit Break curates the default whitelist that is applied unless a creator opts into a custom whitelist/blacklist.  To be considered for the whitelist or to propose a new exchange, teams can reach out to
blockchain@limitbreak.com
.
Security and License
This project is made available by Limit Break in an effort to provide an open-source functional library of smart contract components to be used by other parties as precedent for individual user’s creation and deployment of smart contracts in the Etherium ecosystem (the “Limit Break Contracts”). Limit Break is committed to following, and has sought to apply, commercially reasonable best practices as it pertains to safety and security in making the Limit Break Contracts publicly available for use as precedent. Nevertheless, smart contracts are a new and emerging technology and carry a high level of technical risk and uncertainty. Despite Limit Break’s commitment and efforts to foster safety and security in their adoption, using the precedent contracts made available by this project is not a substitute for a security audit conducted by the end user. Please report any actual or suspected security vulnerabilities to our team at
security@limitbreak.com
.
The Limit Break Contracts are made available under the
MIT License
, which disclaims all warranties in relation to the project and which limits the liability of those that contribute and maintain the project, including Limit Break. As set out further in Limit Break’s
Terms of Service
, as may be amended and revised from time to time, you acknowledge that you are solely responsible for any use of the Limit Break Contracts and you assume all risks associated with any such use. For the avoidance of doubt, such assumption of risk by the user also implies all risks associated with the legality or related implications tied to the use of smart contracts in any given jurisdiction, whether now known or yet to be determined.
Limit Break's offering of the code in Creator Token Contracts has no bearing on Limit Break's own implementations of programmable royalties.
About
No description, website, or topics provided.
Resources
Readme
MIT license
Security policy
Security policy
Activity
Custom properties
Stars
46
stars
Watchers
2
watching
Forks
25
forks
Report repository
Releases
Packages
Used by
Contributors
Languages
You can’t perform that action at this time.