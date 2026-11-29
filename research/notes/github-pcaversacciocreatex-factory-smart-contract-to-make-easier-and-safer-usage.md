---
title: 'GitHub - pcaversaccio/createx: Factory smart contract to make easier and safer
  usage of the `CREATE` and `CREATE2` EVM opcodes as well as of `CREATE3`-based (i.e.
  without an initcode factor) contract creations. · GitHub'
id: github-pcaversacciocreatex-factory-smart-contract-to-make-easier-and-safer-usage
tags:
- multichain
created: '2026-10-24T10:43:46.983692Z'
source: https://github.com/pcaversaccio/createx/
source_domain: github.com
fetched_at: '2026-10-24T10:43:46.980781Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - pcaversaccio/createx: Factory smart contract to make easier and safer usage of the `CREATE` and `CREATE2` EVM opcodes as well as of `CREATE3`-based (i.e. without an initcode factor) contract creations. · GitHub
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
841 Commits
841 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.github
.github
abis/
src
abis/
src
artifacts
artifacts
deployments
deployments
interface
interface
lib
lib
scripts
scripts
src
src
test
test
verification
verification
.editorconfig
.editorconfig
.gas-snapshot
.gas-snapshot
.gitignore
.gitignore
.gitmodules
.gitmodules
.prettierignore
.prettierignore
.prettierrc.yml
.prettierrc.yml
.solhintignore
.solhintignore
FUNDING.json
FUNDING.json
LICENSE
LICENSE
README.md
README.md
SECURITY.md
SECURITY.md
eslint.config.js
eslint.config.js
foundry.lock
foundry.lock
foundry.toml
foundry.toml
hardhat.config.ts
hardhat.config.ts
package.json
package.json
pnpm-lock.yaml
pnpm-lock.yaml
pnpm-workspace.yaml
pnpm-workspace.yaml
remappings.txt
remappings.txt
renovate.json
renovate.json
slither.config.json
slither.config.json
tsconfig.json
tsconfig.json
View all files
Repository files navigation
`CreateX`
– A Trustless, Universal Contract Deployer
Factory smart contract to make easier and safer usage of the
`CREATE`
and
`CREATE2`
EVM opcodes as well as of
`CREATE3`
-based (i.e. without an initcode factor) contract creations.
Note
The
`CreateX`
contract should be considered as maximally extensible. Be encouraged to build on top of it! The Solidity-based interface can be found
here
.
So What on Earth Is a Contract Factory?
Available Versatile Functions
Special Features
Permissioned Deploy Protection and Cross-Chain Redeploy Protection
Pseudo-Random Salt Value
Design Principles
Security Considerations
Tests
Test Coverage
ABI (Application Binary Interface)
New Deployment(s)
`ethers.js`
`cast`
Contract Verification
`CreateX`
Deployments
EVM-Based Production Networks
Ethereum Test Networks
Additional EVM-Based Test Networks
Integration With External Tooling
Community-Maintained Dune Dashboards
🙏🏼 Acknowledgement
So What on Earth Is a Contract Factory?
It is important to understand that Ethereum Virtual Machine (EVM) opcodes can only be called via a smart contract. A contract factory in the context of the EVM refers to a special smart contract that is used to create and deploy other smart contracts on EVM-compatible blockchains using contract creation opcodes (i.e.
`CREATE`
or
`CREATE2`
). Using a contract factory provides a flexible and efficient way to deploy and manage smart contracts that share similar functionalities but may have different configurations or settings.
Different approaches can be used to create contracts using a factory contract, and this is exactly what
`CreateX`
offers:
a comprehensive range of contract creation functions that are triggered by a smart contract itself
. It is worth emphasising the two differences in the address calculation of the opcodes
`CREATE`
and
`CREATE2`
(
`||`
stands for byte-wise concatenation,
`[12:]`
refers to the last 20 bytes of a 32-byte expression, and
`rlp`
is an abbreviation for Ethereum's "Recursive Length Prefix" serialisation scheme):
`CREATE`
:
`address computedAddress = keccak256(rlpEncode([deployerAddress, deployerNonce]))[12:]`
,
`CREATE2`
:
`address computedAddress = keccak256(0xff||deployerAddress||salt||keccak256(initCode))[12:]`
.
Available Versatile Functions
```
CreateX
├── CREATE
│   ├── Read-Only Functions
│   │   ├── "function computeCreateAddress(uint256) view returns (address)"
│   │   └── "function computeCreateAddress(address,uint256) view returns (address)"
│   └── Write Functions
│       ├── "function deployCreate(bytes) payable returns (address)"
│       ├── "function deployCreateAndInit(bytes,bytes,tuple(uint256,uint256)) payable returns (address)"
│       ├── "function deployCreateAndInit(bytes,bytes,tuple(uint256,uint256),address) payable returns (address)"
│       └── "function deployCreateClone(address,bytes) payable returns (address)"
├── CREATE2
│   ├── Read-Only Functions
│   │   ├── "function computeCreate2Address(bytes32,bytes32) view returns (address)"
│   │   └── "function computeCreate2Address(bytes32,bytes32,address) pure returns (address)"
│   └── Write Functions
│       ├── "function deployCreate2(bytes) payable returns (address)"
│       ├── "function deployCreate2(bytes32,bytes) payable returns (address)"
│       ├── "function deployCreate2AndInit(bytes,bytes,tuple(uint256,uint256)) payable returns (address)"
│       ├── "function deployCreate2AndInit(bytes32,bytes,bytes,tuple(uint256,uint256)) payable returns (address)"
│       ├── "function deployCreate2AndInit(bytes,bytes,tuple(uint256,uint256),address) payable returns (address)"
│       ├── "function deployCreate2AndInit(bytes32,bytes,bytes,tuple(uint256,uint256),address) payable returns (address)"
│       ├── "function deployCreate2Clone(address,bytes) payable returns (address)"
│       └── "function deployCreate2Clone(bytes32,address,bytes) payable returns (address)"
└── CREATE3
    ├── Read-Only Functions
    │   ├── "function computeCreate3Address(bytes32) view returns (address)"
    │   └── "function computeCreate3Address(bytes32,address) pure returns (address)"
    └── Write Functions
        ├── "function deployCreate3(bytes) payable returns (address)"
        ├── "function deployCreate3(bytes32,bytes) payable returns (address)"
        ├── "function deployCreate3AndInit(bytes,bytes,tuple(uint256,uint256)) payable returns (address)"
        ├── "function deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256)) payable returns (address)"
        ├── "function deployCreate3AndInit(bytes,bytes,tuple(uint256,uint256),address) payable returns (address)"
        └── "function deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256),address) payable returns (address)"
```
`computeCreateAddress(uint256)`
Returns the address where a contract will be stored if deployed via
this contract
(i.e.
`CreateX`
) using the
`CREATE`
opcode. For the specification of the Recursive Length Prefix (RLP) encoding scheme, please refer to p. 20 of the
Ethereum Yellow Paper
and the
Ethereum Wiki
. Based on the
EIP-161
specification, all contract accounts on the Ethereum mainnet are initiated with
`nonce = 1`
. Thus, the first contract address created by another contract is calculated with a non-zero nonce.
```
# /*:°• Function Argument •°:*/ #
- name: nonce
  type: uint256
  description: The next 32-byte nonce of this contract.

# /*:°• Return Value •°:*/ #
- name: computedAddress
  type: address
  description: The 20-byte address where a contract will be stored.
```
`computeCreateAddress(address,uint256)`
Returns the address where a contract will be stored if deployed via
`deployer`
using the
`CREATE`
opcode. For the specification of the Recursive Length Prefix (RLP) encoding scheme, please refer to p. 20 of the
Ethereum Yellow Paper
and the
Ethereum Wiki
. Based on the
EIP-161
specification, all contract accounts on the Ethereum mainnet are initiated with
`nonce = 1`
. Thus, the first contract address created by another contract is calculated with a non-zero nonce.
```
# /*:°• Function Arguments •°:*/ #
- name: deployer
  type: address
  description: The 20-byte deployer address.
- name: nonce
  type: uint256
  description: The next 32-byte nonce of the deployer address.

# /*:°• Return Value •°:*/ #
- name: computedAddress
  type: address
  description: The 20-byte address where a contract will be stored.
```
`deployCreate(bytes)`
Deploys a new contract via calling the
`CREATE`
opcode and using the creation bytecode
`initCode`
and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`msg.value`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Argument •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
`deployCreateAndInit(bytes,bytes,tuple(uint256,uint256))`
Deploys and initialises a new contract via calling the
`CREATE`
opcode and using the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor, and any excess ether is returned to
`msg.sender`
.
```
# /*:°• Function Arguments •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreateAndInit(bytes,bytes,tuple(uint256,uint256),address)`
Deploys and initialises a new contract via calling the
`CREATE`
opcode and using the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, the refund address
`refundAddress`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Arguments •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.
- name: refundAddress
  type: address
  description: The 20-byte address where any excess ether is returned to.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreateClone(address,bytes)`
Deploys a new
EIP-1167
minimal proxy contract using the
`CREATE`
opcode, and initialises the implementation contract using the implementation address
`implementation`
, the initialisation code
`data`
, and
`msg.value`
as inputs. Note that if
`msg.value`
is non-zero, the initialiser function called via
`data`
must be
`payable`
.
```
# /*:°• Function Arguments •°:*/ #
- name: implementation
  type: address
  description: The 20-byte implementation contract address.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed proxy contract.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the clone was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`computeCreate2Address(bytes32,bytes32)`
Returns the address where a contract will be stored if deployed via
this contract
(i.e.
`CreateX`
) using the
`CREATE2`
opcode. Any change in the
`initCodeHash`
or
`salt`
values will result in a new destination address.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the contract address.
- name: initCodeHash
  type: bytes32
  description: The 32-byte bytecode digest of the contract creation bytecode.

# /*:°• Return Value •°:*/ #
- name: computedAddress
  type: address
  description: The 20-byte address where a contract will be stored.
```
`computeCreate2Address(bytes32,bytes32,address)`
Returns the address where a contract will be stored if deployed via
`deployer`
using the
`CREATE2`
opcode. Any change in the
`initCodeHash`
or
`salt`
values will result in a new destination address.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the contract address.
- name: initCodeHash
  type: bytes32
  description: The 32-byte bytecode digest of the contract creation bytecode.
- name: deployer
  type: address
  description: The 20-byte deployer address.

# /*:°• Return Value •°:*/ #
- name: computedAddress
  type: address
  description: The 20-byte address where a contract will be stored.
```
`deployCreate2(bytes)`
Deploys a new contract via calling the
`CREATE2`
opcode and using the creation bytecode
`initCode`
and
`msg.value`
as inputs. The salt value is calculated
pseudo-randomly
using a diverse selection of block and transaction properties. This approach does not guarantee true randomness! In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`msg.value`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Argument •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
`deployCreate2(bytes32,bytes)`
Deploys a new contract via calling the
`CREATE2`
opcode and using the salt value
`salt`
, the creation bytecode
`initCode`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`msg.value`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the contract address.
- name: initCode
  type: bytes
  description: The creation bytecode.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
`deployCreate2AndInit(bytes,bytes,tuple(uint256,uint256))`
Deploys and initialises a new contract via calling the
`CREATE2`
opcode and using the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, and
`msg.value`
as inputs. The salt value is calculated
pseudo-randomly
using a diverse selection of block and transaction properties. This approach does not guarantee true randomness! In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor, and any excess ether is returned to
`msg.sender`
.
```
# /*:°• Function Arguments •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreate2AndInit(bytes32,bytes,bytes,tuple(uint256,uint256))`
Deploys and initialises a new contract via calling the
`CREATE2`
opcode and using the salt value
`salt`
, creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor, and any excess ether is returned to
`msg.sender`
.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the contract address.
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreate2AndInit(bytes,bytes,tuple(uint256,uint256),address)`
Deploys and initialises a new contract via calling the
`CREATE2`
opcode and using the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, the refund address
`refundAddress`
, and
`msg.value`
as inputs. The salt value is calculated
pseudo-randomly
using a diverse selection of block and transaction properties. This approach does not guarantee true randomness! In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Arguments •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.
- name: refundAddress
  type: address
  description: The 20-byte address where any excess ether is returned to.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreate2AndInit(bytes32,bytes,bytes,tuple(uint256,uint256),address)`
Deploys and initialises a new contract via calling the
`CREATE2`
opcode and using the salt value
`salt`
, the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, the refund address
`refundAddress`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the contract address.
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.
- name: refundAddress
  type: address
  description: The 20-byte address where any excess ether is returned to.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreate2Clone(address,bytes)`
Deploys a new
EIP-1167
minimal proxy contract using the
`CREATE2`
opcode and the salt value
`salt`
, and initialises the implementation contract using the implementation address
`implementation`
, the initialisation code
`data`
, and
`msg.value`
as inputs. The salt value is calculated
pseudo-randomly
using a diverse selection of block and transaction properties. This approach does not guarantee true randomness! Note that if
`msg.value`
is non-zero, the initialiser function called via
`data`
must be
`payable`
.
```
# /*:°• Function Arguments •°:*/ #
- name: implementation
  type: address
  description: The 20-byte implementation contract address.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed proxy contract.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the clone was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreate2Clone(bytes32,address,bytes)`
Deploys a new
EIP-1167
minimal proxy contract using the
`CREATE2`
opcode and the salt value
`salt`
, and initialises the implementation contract using the implementation address
`implementation`
, the initialisation code
`data`
, and
`msg.value`
as inputs. Note that if
`msg.value`
is non-zero, the initialiser function called via
`data`
must be
`payable`
.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the proxy contract address.
- name: implementation
  type: address
  description: The 20-byte implementation contract address.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed proxy contract.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the clone was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`computeCreate3Address(bytes32)`
Returns the address where a contract will be stored if deployed via
this contract
(i.e.
`CreateX`
) using the
`CREATE3`
pattern (i.e. without an initcode factor). Any change in the
`salt`
value will result in a new destination address.
```
# /*:°• Function Argument •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the proxy contract address.

# /*:°• Return Value •°:*/ #
- name: computedAddress
  type: address
  description: The 20-byte address where a contract will be stored.
```
`computeCreate3Address(bytes32,address)`
Returns the address where a contract will be stored if deployed via
`deployer`
using the
`CREATE3`
pattern (i.e. without an initcode factor). Any change in the
`salt`
value will result in a new destination address.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the proxy contract address.
- name: deployer
  type: address
  description: The 20-byte deployer address.

# /*:°• Return Value •°:*/ #
- name: computedAddress
  type: address
  description: The 20-byte address where a contract will be stored.
```
`deployCreate3(bytes)`
Deploys a new contract via employing the
`CREATE3`
pattern (i.e. without an initcode factor) and using the salt value
`salt`
, the creation bytecode
`initCode`
, and
`msg.value`
as inputs. The salt value is calculated
pseudo-randomly
using a diverse selection of block and transaction properties. This approach does not guarantee true randomness! In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`msg.value`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Argument •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
`deployCreate3(bytes32,bytes)`
Deploys a new contract via employing the
`CREATE3`
pattern (i.e. without an initcode factor) and using the salt value
`salt`
, the creation bytecode
`initCode`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`msg.value`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the proxy contract address.
- name: initCode
  type: bytes
  description: The creation bytecode.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
We strongly recommend implementing a permissioned deploy protection by setting the first 20 bytes equal to
`msg.sender`
in the
`salt`
to prevent maliciously intended frontrun proxy deployments on other chains.
`deployCreate3AndInit(bytes,bytes,tuple(uint256,uint256))`
Deploys and initialises a new contract via employing the
`CREATE3`
pattern (i.e. without an initcode factor) and using the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
,
`msg.value`
as inputs. The salt value is calculated
pseudo-randomly
using a diverse selection of block and transaction properties. This approach does not guarantee true randomness! In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor, and any excess ether is returned to
`msg.sender`
.
```
# /*:°• Function Arguments •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256))`
Deploys and initialises a new contract via employing the
`CREATE3`
pattern (i.e. without an initcode factor) and using the salt value
`salt`
, the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor, and any excess ether is returned to
`msg.sender`
.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the proxy contract address.
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system. Furthermore, we strongly recommend implementing a permissioned deploy protection by setting the first 20 bytes equal to
`msg.sender`
in the
`salt`
to prevent maliciously intended frontrun proxy deployments on other chains.
`deployCreate3AndInit(bytes,bytes,tuple(uint256,uint256),address)`
Deploys and initialises a new contract via employing the
`CREATE3`
pattern (i.e. without an initcode factor) and using the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, the refund address
`refundAddress`
, and
`msg.value`
as inputs. The salt value is calculated
pseudo-randomly
using a diverse selection of block and transaction properties. This approach does not guarantee true randomness! In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Arguments •°:*/ #
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.
- name: refundAddress
  type: address
  description: The 20-byte address where any excess ether is returned to.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
`deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256),address)`
Deploys and initialises a new contract via employing the
`CREATE3`
pattern (i.e. without an initcode factor) and using the salt value
`salt`
, the creation bytecode
`initCode`
, the initialisation code
`data`
, the struct for the
`payable`
amounts
`values`
, the refund address
`refundAddress`
, and
`msg.value`
as inputs. In order to save deployment costs, we do not sanity check the
`initCode`
length. Note that if
`values.constructorAmount`
is non-zero,
`initCode`
must have a
`payable`
constructor.
```
# /*:°• Function Arguments •°:*/ #
- name: salt
  type: bytes32
  description: The 32-byte random value used to create the proxy contract address.
- name: initCode
  type: bytes
  description: The creation bytecode.
- name: data
  type: bytes
  description: The initialisation code that is passed to the deployed contract.
- name: values
  type: tuple(uint256,uint256)
  description: The specific `payable` amounts for the deployment and initialisation call.
- name: refundAddress
  type: address
  description: The 20-byte address where any excess ether is returned to.

# /*:°• Return Value •°:*/ #
- name: newContract
  type: address
  description: The 20-byte address where the contract was deployed.
```
ℹ️
Note
This function allows for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system. Furthermore, we strongly recommend implementing a permissioned deploy protection by setting the first 20 bytes equal to
`msg.sender`
in the
`salt`
to prevent maliciously intended frontrun proxy deployments on other chains.
Special Features
Tip
Note that the separate project
`createXcrunch`
is a
Rust
-based program designed to efficiently find
zero-leading
,
zero-containing
, or
pattern-matching
deployment addresses, taking into account the subsequent special features of
`CreateX`
.
Permissioned Deploy Protection and Cross-Chain Redeploy Protection
The
`salt`
value implements different safeguarding mechanisms depending on the encoded values in the salt (
`||`
stands for byte-wise concatenation):
```
=> salt (32 bytes) = 0xbebebebebebebebebebebebebebebebebebebebe||ff||1212121212121212121212
```
The first 20 bytes (i.e.
`bebebebebebebebebebebebebebebebebebebebe`
) may be used to implement a permissioned deploy protection by setting them equal to
`msg.sender`
,
The 21st byte (i.e.
`ff`
) may be used to implement a cross-chain redeploy protection by setting it equal to
`0x01`
,
The last random 11 bytes (i.e.
`1212121212121212121212`
) allow for
$2^{88}$
bits of entropy for mining a salt.
The full logic is implemented in the
`internal`
`_guard`
function:
```
function _guard(bytes32 salt) internal view returns (bytes32 guardedSalt) {
  (
    SenderBytes senderBytes,
    RedeployProtectionFlag redeployProtectionFlag
  ) = _parseSalt({ salt: salt });

  if (
    senderBytes == SenderBytes.MsgSender &&
    redeployProtectionFlag == RedeployProtectionFlag.True
  ) {
    // Configures a permissioned deploy protection as well as a cross-chain redeploy protection.
    guardedSalt = keccak256(abi.encode(msg.sender, block.chainid, salt));
  } else if (
    senderBytes == SenderBytes.MsgSender &&
    redeployProtectionFlag == RedeployProtectionFlag.False
  ) {
    // Configures solely a permissioned deploy protection.
    guardedSalt = _efficientHash({
      a: bytes32(uint256(uint160(msg.sender))),
      b: salt
    });
  } else if (senderBytes == SenderBytes.MsgSender) {
    // Reverts if the 21st byte is greater than `0x01` in order to enforce developer explicitness.
    revert InvalidSalt({ emitter: _SELF });
  } else if (
    senderBytes == SenderBytes.ZeroAddress &&
    redeployProtectionFlag == RedeployProtectionFlag.True
  ) {
    // Configures solely a cross-chain redeploy protection. In order to prevent a pseudo-randomly
    // generated cross-chain redeploy protection, we enforce the zero address check for the first 20 bytes.
    guardedSalt = _efficientHash({ a: bytes32(block.chainid), b: salt });
  } else if (
    senderBytes == SenderBytes.ZeroAddress &&
    redeployProtectionFlag == RedeployProtectionFlag.Unspecified
  ) {
    // Reverts if the 21st byte is greater than `0x01` in order to enforce developer explicitness.
    revert InvalidSalt({ emitter: _SELF });
  } else {
    // For the non-pseudo-random cases, the salt value `salt` is hashed to prevent the safeguard mechanisms
    // from being bypassed. Otherwise, the salt value `salt` is not modified.
    guardedSalt =
      (salt != _generateSalt()) ? keccak256(abi.encode(salt)) : salt;
  }
}
```
Please note that when you configure a permissioned deploy protection, you
must
specify whether you want cross-chain redeploy protection (i.e. 21st byte equals
`0x01`
) or not (i.e. the 21st byte equals
`0x00`
). The underlying reason for this logic is to enforce developer explicitness. If you don't specify a cross-chain redeploy protection decision (i.e. the 21st byte is greater than
`0x01`
) the function reverts.
Furthermore, you can configure
only
cross-chain redeploy protection by setting the first 20 bytes equal to the zero address
`0x0000000000000000000000000000000000000000`
. The rationale behind this logic is to prevent a pseudo-randomly generated 32 byte salt from inadvertently activating cross-chain redeploy protection. Also in this case, if you don't specify a cross-chain redeploy protection, i.e. the 21st byte is greater than
`0x01`
, the function reverts. The underlying reason for this logic is as well to enforce developer explicitness.
Important
When using the read-only functions
`computeCreate2Address(bytes32,bytes32)`
or
`computeCreate3Address(bytes32)`
, it is essential to provide the
guarded
`salt`
value, meaning the value after being processed by the
`_guard`
function, as the input parameter. This ensures the correct computation of the deployment address. For more details, refer to
this issue
.
Pseudo-Random Salt Value
For developer convenience, the
`CreateX`
contract offers several overloaded functions that generate the salt value pseudo-randomly using a diverse selection of block and transaction properties. Please note that this approach does not guarantee true randomness!
The full logic is implemented in the
`internal`
`_generateSalt`
function:
```
function _generateSalt() internal view returns (bytes32 salt) {
  unchecked {
    salt = keccak256(
      abi.encode(
        // We don't use `block.number - 256` (the maximum value on the EVM) to accommodate
        // any chains that may try to reduce the amount of available historical block hashes.
        // We also don't subtract 1 to mitigate any risks arising from consecutive block
        // producers on a PoS chain. Therefore, we use `block.number - 32` as a reasonable
        // compromise, one we expect should work on most chains, which is 1 epoch on Ethereum
        // mainnet. Please note that if you use this function between the genesis block and block
        // number 31, the block property `blockhash` will return zero, but the returned salt value
        // `salt` will still have a non-zero value due to the hashing characteristic and the other
        // remaining properties.
        blockhash(block.number - 32),
        block.coinbase,
        block.number,
        block.timestamp,
        block.prevrandao,
        block.chainid,
        msg.sender
      )
    );
  }
}
```
Design Principles
`CreateX`
should cover
most
but not all contract creation use cases.
`CreateX`
should be human-readable and should be simple to understand for readers with low prior experience.
`CreateX`
should be maximally secure, i.e. no hidden footguns.
`CreateX`
should be trustless.
`CreateX`
should be stateless.
`CreateX`
should be extensible (i.e. it can be used to deploy protocols, within protocols, or to deploy other types of deterministic deployer factories).
The following consequences result from these principles:
We only use inline assembly if it is required or if the code section itself is based on short and/or audited code.
We document the contract to the smallest detail.
We extensively fuzz test all functions.
We deliberately do not implement special functions for
clones with immutable arguments
, as there is neither a finalised standard nor a properly audited contract version.
We do not implement any special functions for
EIP-5202
(a.k.a. blueprint contracts), as all existing functions in
`CreateX`
are already cost-effective alternatives in our opinion.
Security Considerations
Warning
This contract is unaudited!
Special thanks go to
Oleksii Matiiasevych
for his thorough review and feedback 🙏🏽.
Generally, for security issues, see our
Security Policy
. Furthermore, you must be aware of the following aspects:
Several functions allow for reentrancy, however we refrain from adding a mutex lock to keep it as use-case agnostic as possible. Please ensure at the protocol level that potentially malicious reentrant calls do not affect your smart contract system.
In the functions:
`deployCreate3(bytes32,bytes)`
,
`deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256))`
, and
`deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256),address)`
we strongly recommend implementing a permissioned deploy protection by setting the first 20 bytes equal to
`msg.sender`
in the
`salt`
to prevent maliciously intended frontrun proxy deployments on other chains.
The target EVM version for compilation is set to
`paris`
, i.e. neither the contract creation bytecode of
`CreateX`
nor the returned runtime bytecode contains a
`PUSH0`
instruction.
Please refer to our comment in the discussion
here
for background information on the risks of our private-key-based deployment approach. We recommend verifying prior to interacting with
`CreateX`
on any chain, that the
`keccak256`
hash of the broadcasted contract creation bytecode is
`0x12ec861579b63a3ab9db3b5a23c57d56402ad3061475b088f17054e2f2daf22f`
or of the deployed runtime bytecode is
`0xbd8a7ea8cfca7b4e5f5041d7d4b17bc317c5ce42cfbc42066a00cf26b43eb53f`
.
Tests
For all (fuzz) tests available in the
`test`
directory, we have consistently applied the
Branching Tree Technique
with
`bulloak`
. This means that each test file is accompanied by a
`.tree`
file that defines all the necessary branches to be tested.
Example (
`CreateX._guard.tree`
):
```
CreateX_Guard_Internal_Test
├── When the first 20 bytes of the salt equals the caller
│   ├── When the 21st byte of the salt equals 0x01
│   │   └── It should return the keccak256 hash of the ABI-encoded values msg.sender, block.chainid, and the salt.
│   ├── When the 21st byte of the salt equals 0x00
│   │   └── It should return the keccak256 hash of the ABI-encoded values msg.sender and the salt.
│   └── When the 21st byte of the salt is greater than 0x01
│       └── It should revert.
├── When the first 20 bytes of the salt equals the zero address
│   ├── When the 21st byte of the salt equals 0x01
│   │   └── It should return the keccak256 hash of the ABI-encoded values block.chainid and the salt.
│   ├── When the 21st byte of the salt equals 0x00
│   │   └── It should return the keccak256 hash of the ABI-encoded value salt.
│   └── When the 21st byte of the salt is greater than 0x01
│       └── It should revert.
└── When the first 20 bytes of the salt do not equal the caller or the zero address
    ├── It should return the keccak256 hash of the ABI-encoded value salt.
    └── When the salt value is generated pseudo-randomly
        └── It should return the unmodified salt value.
```
Test Coverage
This project repository uses
`forge coverage`
. Simply run:
```
forge coverage
```
In order to generate an
`HTML`
file with the coverage data, you can invoke:
```
pnpm coverage:report
```
The written tests available in the directory
`test`
achieve a test coverage of
100%
for the
`CreateX`
contract:
```
| File            | % Lines           | % Statements      | % Branches      | % Funcs         |
|-----------------|-------------------|-------------------|-----------------|-----------------|
| src/CreateX.sol | 100.00% (206/206) | 100.00% (211/211) | 100.00% (61/61) | 100.00% (31/31) |
```
Important
A test coverage of 100% does not mean that there are no vulnerabilities. What really counts is the quality and spectrum of the tests themselves!
ABI (Application Binary Interface)
Tip
If you
`forge install`
this repository, the Solidity-based interface can also be found
here
.
Solidity
```
// SPDX-License-Identifier: AGPL-3.0-only
pragma solidity ^0.8.4;

/**
 * @title CreateX Factory Interface Definition
 * @author pcaversaccio (https://web.archive.org/web/20230921103111/https://pcaversaccio.com/)
 * @custom:coauthor Matt Solomon (https://web.archive.org/web/20230921103335/https://mattsolomon.dev/)
 */
interface ICreateX {
  /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
  /*                            TYPES                           */
  /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/

  struct Values {
    uint256 constructorAmount;
    uint256 initCallAmount;
  }

  /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
  /*                           EVENTS                           */
  /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/

  event ContractCreation(address indexed newContract, bytes32 indexed salt);
  event ContractCreation(address indexed newContract);
  event Create3ProxyContractCreation(
    address indexed newContract,
    bytes32 indexed salt
  );

  /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
  /*                        CUSTOM ERRORS                       */
  /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/

  error FailedContractCreation(address emitter);
  error FailedContractInitialisation(address emitter, bytes revertData);
  error InvalidSalt(address emitter);
  error InvalidNonceValue(address emitter);
  error FailedEtherTransfer(address emitter, bytes revertData);

  /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
  /*                           CREATE                           */
  /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/

  function deployCreate(
    bytes memory initCode
  ) external payable returns (address newContract);

  function deployCreateAndInit(
    bytes memory initCode,
    bytes memory data,
    Values memory values,
    address refundAddress
  ) external payable returns (address newContract);

  function deployCreateAndInit(
    bytes memory initCode,
    bytes memory data,
    Values memory values
  ) external payable returns (address newContract);

  function deployCreateClone(
    address implementation,
    bytes memory data
  ) external payable returns (address proxy);

  function computeCreateAddress(
    address deployer,
    uint256 nonce
  ) external view returns (address computedAddress);

  function computeCreateAddress(
    uint256 nonce
  ) external view returns (address computedAddress);

  /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
  /*                           CREATE2                          */
  /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/

  function deployCreate2(
    bytes32 salt,
    bytes memory initCode
  ) external payable returns (address newContract);

  function deployCreate2(
    bytes memory initCode
  ) external payable returns (address newContract);

  function deployCreate2AndInit(
    bytes32 salt,
    bytes memory initCode,
    bytes memory data,
    Values memory values,
    address refundAddress
  ) external payable returns (address newContract);

  function deployCreate2AndInit(
    bytes32 salt,
    bytes memory initCode,
    bytes memory data,
    Values memory values
  ) external payable returns (address newContract);

  function deployCreate2AndInit(
    bytes memory initCode,
    bytes memory data,
    Values memory values,
    address refundAddress
  ) external payable returns (address newContract);

  function deployCreate2AndInit(
    bytes memory initCode,
    bytes memory data,
    Values memory values
  ) external payable returns (address newContract);

  function deployCreate2Clone(
    bytes32 salt,
    address implementation,
    bytes memory data
  ) external payable returns (address proxy);

  function deployCreate2Clone(
    address implementation,
    bytes memory data
  ) external payable returns (address proxy);

  function computeCreate2Address(
    bytes32 salt,
    bytes32 initCodeHash,
    address deployer
  ) external pure returns (address computedAddress);

  function computeCreate2Address(
    bytes32 salt,
    bytes32 initCodeHash
  ) external view returns (address computedAddress);

  /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
  /*                           CREATE3                          */
  /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/

  function deployCreate3(
    bytes32 salt,
    bytes memory initCode
  ) external payable returns (address newContract);

  function deployCreate3(
    bytes memory initCode
  ) external payable returns (address newContract);

  function deployCreate3AndInit(
    bytes32 salt,
    bytes memory initCode,
    bytes memory data,
    Values memory values,
    address refundAddress
  ) external payable returns (address newContract);

  function deployCreate3AndInit(
    bytes32 salt,
    bytes memory initCode,
    bytes memory data,
    Values memory values
  ) external payable returns (address newContract);

  function deployCreate3AndInit(
    bytes memory initCode,
    bytes memory data,
    Values memory values,
    address refundAddress
  ) external payable returns (address newContract);

  function deployCreate3AndInit(
    bytes memory initCode,
    bytes memory data,
    Values memory values
  ) external payable returns (address newContract);

  function computeCreate3Address(
    bytes32 salt,
    address deployer
  ) external pure returns (address computedAddress);

  function computeCreate3Address(
    bytes32 salt
  ) external view returns (address computedAddress);
}
```
ethers.js
```
[
  "error FailedContractCreation(address)",
  "error FailedContractInitialisation(address,bytes)",
  "error FailedEtherTransfer(address,bytes)",
  "error InvalidNonceValue(address)",
  "error InvalidSalt(address)",
  "event ContractCreation(address indexed,bytes32 indexed)",
  "event ContractCreation(address indexed)",
  "event Create3ProxyContractCreation(address indexed,bytes32 indexed)",
  "function computeCreate2Address(bytes32,bytes32) view returns (address)",
  "function computeCreate2Address(bytes32,bytes32,address) pure returns (address)",
  "function computeCreate3Address(bytes32,address) pure returns (address)",
  "function computeCreate3Address(bytes32) view returns (address)",
  "function computeCreateAddress(uint256) view returns (address)",
  "function computeCreateAddress(address,uint256) view returns (address)",
  "function deployCreate(bytes) payable returns (address)",
  "function deployCreate2(bytes32,bytes) payable returns (address)",
  "function deployCreate2(bytes) payable returns (address)",
  "function deployCreate2AndInit(bytes32,bytes,bytes,tuple(uint256,uint256),address) payable returns (address)",
  "function deployCreate2AndInit(bytes,bytes,tuple(uint256,uint256)) payable returns (address)",
  "function deployCreate2AndInit(bytes,bytes,tuple(uint256,uint256),address) payable returns (address)",
  "function deployCreate2AndInit(bytes32,bytes,bytes,tuple(uint256,uint256)) payable returns (address)",
  "function deployCreate2Clone(bytes32,address,bytes) payable returns (address)",
  "function deployCreate2Clone(address,bytes) payable returns (address)",
  "function deployCreate3(bytes) payable returns (address)",
  "function deployCreate3(bytes32,bytes) payable returns (address)",
  "function deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256)) payable returns (address)",
  "function deployCreate3AndInit(bytes,bytes,tuple(uint256,uint256)) payable returns (address)",
  "function deployCreate3AndInit(bytes32,bytes,bytes,tuple(uint256,uint256),address) payable returns (address)",
  "function deployCreate3AndInit(bytes,bytes,tuple(uint256,uint256),address) payable returns (address)",
  "function deployCreateAndInit(bytes,bytes,tuple(uint256,uint256)) payable returns (address)",
  "function deployCreateAndInit(bytes,bytes,tuple(uint256,uint256),address) payable returns (address)",
  "function deployCreateClone(address,bytes) payable returns (address)"
]
```
viem
```
[
  "error FailedContractCreation(address emitter)",
  "error FailedContractInitialisation(address emitter, bytes revertData)",
  "error FailedEtherTransfer(address emitter, bytes revertData)",
  "error InvalidNonceValue(address emitter)",
  "error InvalidSalt(address emitter)",
  "event ContractCreation(address indexed newContract, bytes32 indexed salt)",
  "event ContractCreation(address indexed newContract)",
  "event Create3ProxyContractCreation(address indexed newContract, bytes32 indexed salt)",
  "function computeCreate2Address(bytes32 salt, bytes32 initCodeHash) view returns (address computedAddress)",
  "function computeCreate2Address(bytes32 salt, bytes32 initCodeHash, address deployer) pure returns (address computedAddress)",
  "function computeCreate3Address(bytes32 salt, address deployer) pure returns (address computedAddress)",
  "function computeCreate3Address(bytes32 salt) view returns (address computedAddress)",
  "function computeCreateAddress(uint256 nonce) view returns (address computedAddress)",
  "function computeCreateAddress(address deployer, uint256 nonce) view returns (address computedAddress)",
  "function deployCreate(bytes initCode) payable returns (address newContract)",
  "function deployCreate2(bytes32 salt, bytes initCode) payable returns (address newContract)",
  "function deployCreate2(bytes initCode) payable returns (address newContract)",
  "function deployCreate2AndInit(bytes32 salt, bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values, address refundAddress) payable returns (address newContract)",
  "function deployCreate2AndInit(bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values) payable returns (address newContract)",
  "function deployCreate2AndInit(bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values, address refundAddress) payable returns (address newContract)",
  "function deployCreate2AndInit(bytes32 salt, bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values) payable returns (address newContract)",
  "function deployCreate2Clone(bytes32 salt, address implementation, bytes data) payable returns (address proxy)",
  "function deployCreate2Clone(address implementation, bytes data) payable returns (address proxy)",
  "function deployCreate3(bytes initCode) payable returns (address newContract)",
  "function deployCreate3(bytes32 salt, bytes initCode) payable returns (address newContract)",
  "function deployCreate3AndInit(bytes32 salt, bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values) payable returns (address newContract)",
  "function deployCreate3AndInit(bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values) payable returns (address newContract)",
  "function deployCreate3AndInit(bytes32 salt, bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values, address refundAddress) payable returns (address newContract)",
  "function deployCreate3AndInit(bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values, address refundAddress) payable returns (address newContract)",
  "function deployCreateAndInit(bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values) payable returns (address newContract)",
  "function deployCreateAndInit(bytes initCode, bytes data, (uint256 constructorAmount, uint256 initCallAmount) values, address refundAddress) payable returns (address newContract)",
  "function deployCreateClone(address implementation, bytes data) payable returns (address proxy)",
] as const;
```
JSON
```
[
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "emitter",
        "type": "address"
      }
    ],
    "name": "FailedContractCreation",
    "type": "error"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "emitter",
        "type": "address"
      },
      {
        "internalType": "bytes",
        "name": "revertData",
        "type": "bytes"
      }
    ],
    "name": "FailedContractInitialisation",
    "type": "error"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "emitter",
        "type": "address"
      },
      {
        "internalType": "bytes",
        "name": "revertData",
        "type": "bytes"
      }
    ],
    "name": "FailedEtherTransfer",
    "type": "error"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "emitter",
        "type": "address"
      }
    ],
    "name": "InvalidNonceValue",
    "type": "error"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "emitter",
        "type": "address"
      }
    ],
    "name": "InvalidSalt",
    "type": "error"
  },
  {
    "anonymous": false,
    "inputs": [
      {
        "indexed": true,
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      },
      {
        "indexed": true,
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      }
    ],
    "name": "ContractCreation",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      {
        "indexed": true,
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "name": "ContractCreation",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      {
        "indexed": true,
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      },
      {
        "indexed": true,
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      }
    ],
    "name": "Create3ProxyContractCreation",
    "type": "event"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes32",
        "name": "initCodeHash",
        "type": "bytes32"
      }
    ],
    "name": "computeCreate2Address",
    "outputs": [
      {
        "internalType": "address",
        "name": "computedAddress",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes32",
        "name": "initCodeHash",
        "type": "bytes32"
      },
      {
        "internalType": "address",
        "name": "deployer",
        "type": "address"
      }
    ],
    "name": "computeCreate2Address",
    "outputs": [
      {
        "internalType": "address",
        "name": "computedAddress",
        "type": "address"
      }
    ],
    "stateMutability": "pure",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "address",
        "name": "deployer",
        "type": "address"
      }
    ],
    "name": "computeCreate3Address",
    "outputs": [
      {
        "internalType": "address",
        "name": "computedAddress",
        "type": "address"
      }
    ],
    "stateMutability": "pure",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      }
    ],
    "name": "computeCreate3Address",
    "outputs": [
      {
        "internalType": "address",
        "name": "computedAddress",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "uint256",
        "name": "nonce",
        "type": "uint256"
      }
    ],
    "name": "computeCreateAddress",
    "outputs": [
      {
        "internalType": "address",
        "name": "computedAddress",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "deployer",
        "type": "address"
      },
      {
        "internalType": "uint256",
        "name": "nonce",
        "type": "uint256"
      }
    ],
    "name": "computeCreateAddress",
    "outputs": [
      {
        "internalType": "address",
        "name": "computedAddress",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      }
    ],
    "name": "deployCreate",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      }
    ],
    "name": "deployCreate2",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      }
    ],
    "name": "deployCreate2",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      },
      {
        "internalType": "address",
        "name": "refundAddress",
        "type": "address"
      }
    ],
    "name": "deployCreate2AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      }
    ],
    "name": "deployCreate2AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      },
      {
        "internalType": "address",
        "name": "refundAddress",
        "type": "address"
      }
    ],
    "name": "deployCreate2AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      }
    ],
    "name": "deployCreate2AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "address",
        "name": "implementation",
        "type": "address"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      }
    ],
    "name": "deployCreate2Clone",
    "outputs": [
      {
        "internalType": "address",
        "name": "proxy",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "implementation",
        "type": "address"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      }
    ],
    "name": "deployCreate2Clone",
    "outputs": [
      {
        "internalType": "address",
        "name": "proxy",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      }
    ],
    "name": "deployCreate3",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      }
    ],
    "name": "deployCreate3",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      }
    ],
    "name": "deployCreate3AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      }
    ],
    "name": "deployCreate3AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes32",
        "name": "salt",
        "type": "bytes32"
      },
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      },
      {
        "internalType": "address",
        "name": "refundAddress",
        "type": "address"
      }
    ],
    "name": "deployCreate3AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      },
      {
        "internalType": "address",
        "name": "refundAddress",
        "type": "address"
      }
    ],
    "name": "deployCreate3AndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      }
    ],
    "name": "deployCreateAndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "bytes",
        "name": "initCode",
        "type": "bytes"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      },
      {
        "components": [
          {
            "internalType": "uint256",
            "name": "constructorAmount",
            "type": "uint256"
          },
          {
            "internalType": "uint256",
            "name": "initCallAmount",
            "type": "uint256"
          }
        ],
        "internalType": "struct CreateX.Values",
        "name": "values",
        "type": "tuple"
      },
      {
        "internalType": "address",
        "name": "refundAddress",
        "type": "address"
      }
    ],
    "name": "deployCreateAndInit",
    "outputs": [
      {
        "internalType": "address",
        "name": "newContract",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "implementation",
        "type": "address"
      },
      {
        "internalType": "bytes",
        "name": "data",
        "type": "bytes"
      }
    ],
    "name": "deployCreateClone",
    "outputs": [
      {
        "internalType": "address",
        "name": "proxy",
        "type": "address"
      }
    ],
    "stateMutability": "payable",
    "type": "function"
  }
]
```
New Deployment(s)
We offer two options for deploying
`CreateX`
to your desired chain:
Deploy it yourself by using one of the pre-signed transactions. Details can be found in the subsequent paragraph.
Request a deployment by opening an
issue
. You can significantly reduce the time to deployment by sending funds to cover the deployment cost (a reliable amount with a small tip 😏 would be ~0.3 ETH) to the deployer account:
`0xeD456e05CaAb11d66C4c797dD6c1D6f9A7F352b5`
.
Caution
Prior to using a pre-signed transaction, you
MUST
ensure that the gas metering of the target chain is
EQUIVALENT
to that of Ethereum's EVM version!
The
default
pre-signed transaction has a gas limit of 3,000,000 gas, so if the target chain requires more than 3 million gas to deploy, the contract creation transaction will revert and we will not be able to deploy
`CreateX`
to the address
`0xba5Ed099633D3B313e4D5F7bdc1305d3c28ba5Ed`
. In this case, the only way to get
`CreateX`
deployed at the expected address is for the chain to store the contract there as a predeploy.
If you are not sure how to validate this, you can either use the
`eth_estimateGas`
JSON-RPC method or simply deploy the
`CreateX`
contract from another account and see how much gas is needed for the deployment. Standard EVM chains should require exactly 2,580,902 gas to deploy
`CreateX`
.
We repeat: PLEASE DO NOT BROADCAST ANY PRE-SIGNED TRANSACTION WITHOUT LOCAL TESTING! Also, before deploying, you MUST send at least 0.3 ETH to the deployer address
`0xeD456e05CaAb11d66C4c797dD6c1D6f9A7F352b5`
. We offer three pre-signed, pre-
`EIP-155`
transactions with the same gas price of 100 gwei, but different
`gasLimit`
levels:
Default Case:
`gasLimit = 3_000_000`
;
`signed_serialised_transaction_gaslimit_3000000_.json`
,
Medium Case:
`gasLimit = 25_000_000`
;
`signed_serialised_transaction_gaslimit_25000000_.json`
,
Heavy Case:
`gasLimit = 45_000_000`
;
`signed_serialised_transaction_gaslimit_45000000_.json`
.
You can broadcast the transaction using either
`ethers.js`
or
`cast`
:
`ethers.js`
It is recommended to install
`pnpm`
through the
`npm`
package manager, which comes bundled with
Node.js
when you install it on your system. It is recommended to use a Node.js version
`>=26.4.0`
.
Once you have
`npm`
installed, you can run the following both to install and upgrade
`pnpm`
:
```
npm install -g pnpm
```
After having installed
`pnpm`
, simply run:
```
git clone https://github.com/pcaversaccio/createx.git
cd createx
pnpm install
```
Now configure your target chain in the
`hardhat.config.ts`
file with the
`networks`
and
`etherscan`
properties, or use one of the preconfigured network configurations. After you have locally ensured that the
`gasLimit`
of 3 million works on your target chain, you can invoke:
```
npx hardhat run --no-compile --network <NETWORK_NAME> scripts/deploy.ts
```
The
`deploy.ts`
script ensures that
`CreateX`
is automatically verified if you have configured the
`etherscan`
property accordingly. The current script broadcasts the
default
pre-signed transaction, which has a gas limit of 3,000,000 gas. If you want to use a different pre-signed transaction, you must change the import of the pre-signed transaction in the
`deploy.ts`
script.
`cast`
It is recommended to install
Foundry
via:
```
curl -L https://foundry.paradigm.xyz | bash
foundryup
```
To broadcast a pre-signed transaction, you can invoke:
```
# $TX is the pre-signed transaction.
# $RPC_URL is the RPC URL of the target chain to which you want to deploy.
cast publish $TX --rpc-url $RPC_URL
```
You must verify the
`CreateX`
contract separately, as specified in the next section.
Important
After deployment, please open a pull request that updates the
`deployments.json`
file and the
`CreateX`
Deployments
section with the new deployment so that other users can easily know that it has been deployed.
Contract Verification
To verify a deployed
`CreateX`
contract on a block explorer, use the following parameters:
Verification Method / Compiler Type:
`Solidity (Standard JSON Input)`
,
Compiler Version:
`v0.8.23+commit.f704f362`
,
Open Source License Type:
`GNU Affero General Public License (GNU AGPLv3)`
,
Standard Input JSON File:
Upload the file
here
,
Constructor Arguments ABI-Encoded:
Leave empty.
Important
We removed the metadata hash
`bytecodeHash`
from the bytecode in order to guarantee a deterministic compilation across all operating systems. This implies that all
sourcify.eth
verifications have partial verification, as opposed to
perfect verification
, which requires a matching metadata hash.
`CreateX`
Deployments
📌 The deployment address of
`CreateX`
is
`0xba5Ed099633D3B313e4D5F7bdc1305d3c28ba5Ed`
.
Tip
The complete list with additional chain information per deployment can be retrieved via
createx.rocks
. In addition, all
sourcify.eth
verification links (for the chains that are
supported
by
sourcify.eth
) can be found in the
`deployments.json`
file.
EVM-Based Production Networks
Ethereum
BNB Smart Chain
opBNB
OP (Optimism)
Arbitrum One
Arbitrum Nova
Polygon
Polygon zkEVM
Fantom
Avalanche
Gnosis Chain
Moonriver
Moonbeam
Celo
Aurora
Harmony
Fuse Network
Cronos
Evmos
Boba Network
Canto
Base
Mantle
Filecoin
Scroll
Linea
Zora
LUKSO
Manta Pacific
Blast
DOS Chain
Fraxtal
Endurance
Kava
Metis Andromeda
Mode
Sei
X Layer
BOB
Core
Telos
Rootstock
Chiliz
Taraxa
Gravity Alpha
Taiko Alethia
ZetaChain
5ireChain
Oasis Sapphire
World Chain
Plume
Unichain
XDC Network
SX Network
Lisk
Metal L2
Superseed
DATA Network
Sonic
EVM on Flow
Ink
Morph
Shape
Etherlink
Soneium
Swellchain
Hemi
Berachain
Monad
Corn Maizenet
Arena-Z
IoTeX
HYCHAIN
Zircuit
MegaETH
Bitlayer
Ronin
ZKsync Era
Immutable zkEVM
Abstract
HyperEVM
Kaia
ApeChain
Botanix
TAC
Katana
Plasma
Sophon
Jovay
Intuition
MemeCore
LightLink Phoenix
XRPL EVM
Arc
DMD Diamond
Citrea
Tempo
Lens
PulseChain
Robinhood Chain
Stable
Shibarium
Ethereum Test Networks
Sepolia
Hoodi
Additional EVM-Based Test Networks
BNB Smart Chain Testnet
opBNB Testnet
OP (Optimism) Sepolia Testnet
Arbitrum Sepolia Testnet
Polygon Sepolia Testnet (Amoy)
Polygon Testnet (zkEVM)
Fantom Testnet
Avalanche Testnet (Fuji)
Gnosis Chain Testnet (Chiado)
Moonbeam Testnet (Moonbase Alpha)
Celo Sepolia Testnet
Aurora Testnet
Harmony Testnet
Fuse Network Testnet (Spark)
Cronos Testnet
Evmos Testnet
Boba Network Sepolia Testnet
Canto Testnet
Base Sepolia Testnet
Mantle Sepolia Testnet
Filecoin Testnet (Calibration)
Scroll Sepolia Testnet
Linea Sepolia Testnet
Zora Sepolia Testnet
LUKSO Testnet
Manta Pacific Sepolia Testnet
Blast Sepolia Testnet
DOS Chain Testnet
Fraxtal Hoodi Testnet
Metis Sepolia Testnet
Mode Sepolia Testnet
Sei Arctic Devnet
Sei Atlantic Testnet
X Layer Sepolia Testnet
BOB Sepolia Testnet
Core Testnet
Telos Testnet
Rootstock Testnet
Chiliz Testnet (Spicy)
Taraxa Testnet
Taiko Hoodi Testnet
ZetaChain Testnet (Athens-3)
5ireChain Testnet
Oasis Sapphire Testnet
World Chain Sepolia Testnet
Plume Sepolia Testnet
Unichain Sepolia Testnet
XDC Network Testnet (Apothem)
SX Network Sepolia Testnet (Toronto)
Lisk Sepolia Testnet
Metal L2 Sepolia Testnet
Superseed Sepolia Testnet
DATA Network Testnet (Aeneid)
Sonic Testnet (Blaze)
EVM on Flow Testnet
Ink Sepolia Testnet
Morph Hoodi Testnet
Shape Sepolia Testnet
Etherlink Testnet (Shadownet)
Soneium Sepolia Testnet (Minato)
Swellchain Sepolia Testnet
Hemi Sepolia Testnet
Berachain Testnet (Bepolia)
Monad Testnet
Corn Sepolia Testnet
Arena-Z Sepolia Testnet
IoTeX Testnet
HYCHAIN Testnet
Zircuit Sepolia Testnet (Garfield)
MegaETH Testnet
Bitlayer Testnet
Ronin Testnet (Saigon)
ZKsync Era Sepolia Testnet
Immutable zkEVM Sepolia Testnet
Abstract Sepolia Testnet
HyperEVM Testnet
ApeChain Sepolia Testnet (Curtis)
Botanix Testnet
TAC Testnet (Saint Petersburg)
Katana Sepolia Testnet (Bokuto)
Plasma Testnet
Sophon Sepolia Testnet
Jovay Sepolia Testnet
Intuition Sepolia Testnet
MemeCore Testnet (Insectarium)
LightLink Testnet (Pegasus)
XRPL EVM Testnet
Arc Testnet
DMD Diamond Testnet
Citrea Testnet
Tempo Testnet (Moderato)
Lens Sepolia Testnet
PulseChain Testnet (Testnet-V4)
Robinhood Chain Testnet
Stable Sepolia Testnet
Tezos X Testnet (Previewnet)
Shibarium Sepolia Testnet (Puppynet)
Integration With External Tooling
A list of external tooling that integrates with
`CreateX`
:
`xdeployer`
`createx-forge`
`createXcrunch`
`hardhat-ignition`
`vanity-miner`
Safe
`1.4.1`
Deployment via
`CreateX`
`createx-py`
Community-Maintained Dune Dashboards
`CreateX`
Factory
🙏🏼 Acknowledgement
All the work has been done jointly by myself and
Matt Solomon
as a public good for our ecosystem. Public good software is not just code; it's the embodiment of collective progress, a testament to collaboration's power, and a canvas where innovation meets the needs of the many. I hope we can live up to these principles! 🫡
About
Factory smart contract to make easier and safer usage of the `CREATE` and `CREATE2` EVM opcodes as well as of `CREATE3`-based (i.e. without an initcode factor) contract creations.
createx.rocks
Topics
create
create2
create3
deployment
ethereum
factory-contract
solidity
Resources
Readme
AGPL-3.0 license
Security policy
Security policy
Activity
Stars
575
stars
Watchers
4
watching
Forks
85
forks
Report repository
Releases
Used by
Contributors
Languages
You can’t perform that action at this time.