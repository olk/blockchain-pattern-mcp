---
title: Social recovery | Cometh
id: social-recovery-cometh
tags:
- social-recovery
created: '2026-10-24T11:21:09.921522Z'
source: https://docs.cometh.io/advanced/social-recovery
source_domain: docs.cometh.io
fetched_at: '2026-10-24T11:21:09.919764Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Social recovery | Cometh
For the complete documentation index, see
llms.txt
. This page is also available as
Markdown
.
What is a recovery
Users of Cometh Connect will generate and use a Safe as their wallet, with exclusive ownership and access to the funds it contains. Nonetheless, in the event of a lost key (such as misplacing their device or any other unforeseen circumstance), we aim to facilitate user's recovery of wallet access without compromising their security or self-custody. To achieve this, we have implemented a default feature in any Safe deployed to allow a guardian to initiate a recovery request. Upon the completion of a recovery request, the ownership structure of the Safe will be modified.
Our decentralized recovery model implementation is based on
Safe{RecoveryHub}
.
For now, the recovery process works with
Cometh as guardian.
We have a default setting of
24h for recovery cooldown
period and
7 days for recovery expiration
.
Prerequesites
Before initiating a recovery request, the following conditions are assumed to be met:
The application using Cometh SDK should have identified their users before starting any recovery procedure.
Recovery flow
A recovery request consists of three phases:
Activate the recovery module: User need to activate the recovery module on his smart wallet (This has to be done only once per wallet)
Creating a new passkey owner: end user must create a signer that will be the new owner of his lost wallet.
User identification and submitting the recovery request: after identification of the user by the application, the recovery request can be created and sent to the guardian for signature.
Finalizing the recovery request: after Cometh's verification, provided the cooldown period is over (24h by default), the request can be processed. This action effectively modifies the ownership structure of the user's Safe.
1. User activates the social recovery module (if not already done,
check
)
The wallet created by Cometh Connect does not have the module right away, the user needs to activate it by signing a transaction. Here is the transaction:
2. User creates a new owner for their wallet
In the case of lost access to the wallet, you can start a recovery procedure by calling the
createNewSignerWithAccountAddress
function from the SDK. It will return an object that contains the new signer that will be the new owner of your wallet.
3. Submit the recovery request
Following the creation of the new owner, they can then initiate a recovery request. This process is similar to a "Forgot password" feature, requiring the user to specify the new addresses they wish to designate as the new owners of their Safe.
From a technical standpoint, after identification of the user at the application level, this is done by calling Cometh Connect API.
Recovery endpoints are protected with an
apisecret,
indicating that requests should be done from your backend for privacy concerns.
There are two ways to perform a recovery. If you want to remove all existing owners of the safe and replace them with a new owner, use the
`/recovery/start`
service. If the safe uses the SafeWebAuthnSharedSigner, you can simply modify the passkey associated with your wallet on this contract. In this case, use
`/recovery/start-shared`
.
/recovery/start
/recovery/start-with-shared
4. Finalize the recovery request
Once the 24h recovery period is over without the owner of the Safe canceling the recovery, the request can be finalized. This step does not require any signature and can be executed by any party. Either Cometh, the project or the user can finalize the request.
An easy way to finalize the recovery request is by calling Cometh Connect API:
Check if social recovery module is active
You can get the current recovery request using the
isRecoveryActive
method of the SDK.
Parameters
`effectiveDelayAddress`
(string, optional): The address of the delay module. By default, the delay module address related to the guardian address of Cometh is used.
Here is the method to call from the SDK:
Get a recovery Request
You can get the current recovery request using the
getRecoveryRequest
method of the SDK. You'll get the creation date of the request and the hash of the transaction.
Parameters
`effectiveDelayAddress`
(string, optional): The address of the delay module. By default, the delay module address related to the guardian address of Cometh is used.
Here is the method to call from the SDK:
Cancel a recovery request
If a recovery request is still in the cooldown period, the user can cancel it if he has access to a device with a valid signer. This is done using the SDK method
cancelRecoveryRequest
, triggering an onchain transaction that will cancel the recovery request.
Parameters
`effectiveDelayAddress`
(string, optional): The address of the delay module. By default, the delay module address related to the guardian address of Cometh is used.
Additional functions
Setup a Custom Delay Module
This function sets up a delay module for the wallet. The setup involves deploying the delay module, enabling it on the wallet, and configuring it with the provided guardian address.
Parameters
`guardianAddress`
(string): The address of the guardian.
`expiration`
(number, optional): The expiration time for the delay module, 0 by default.
`cooldown`
(number, optional): The cooldown period for the delay module, 600 by default.
Here is the method to call from the SDK:
Get delay module address given expiration and cooldown
This function retrieves the delay module address for the wallet based on the specified expiration time and cooldown period.
Parameters
`expiration`
(number): The expiration time for the delay module.
`cooldown`
(number): The cooldown period for the delay module.
Here is the method to call from the SDK:
Get Guardian Address
This function retrieves the guardian address for the specified delay module address. It ensures that the provided delay module address is enabled on the wallet before fetching the guardian address.
Parameters
`delayModuleAddress`
(string): The address of the delay module from which the guardian address will be retrieved.
Here is the method to call from the SDK:
Disable Guardian
This function disables a guardian's access to the delay module associated with the wallet by revoking the permissions previously granted to the specified guardian.
Parameters
`guardianAddress`
(string): The address of the guardian whose access is being disabled.
`expiration`
(number, optional): The expiration time for the delay module.
`cooldown`
(number, optional): The cooldown period for the delay module.
It requires the expiration and cooldown parameters only when the delay module has been set up using the
`setupDelayModule`
function with specific expiration and cooldown periods.
Here is the method to call from the SDK:
Add Guardian
This function allows to reactivate a guardian for the wallet. This function can only be used to reactivate a guardian that has been deactivated. It is important to note that at any given time, only
one guardian can be linked to the delay module
.
Parameters
`delayModuleAddress`
(string): The address of the delay module associated with the wallet. This module must already be enabled on the wallet.
`guardianAddress`
(string): The address of the new guardian to be added.
Here is the method to call from the SDK:
Previous
isModuleInstalled
Next
Add a passkey signer on a different OS
Last updated
1 year ago
What is a recovery
Prerequesites
Recovery flow
1. User activates the social recovery module (if not already done,
check
)
2. User creates a new owner for their wallet
3. Submit the recovery request
4. Finalize the recovery request
Check if social recovery module is active
Get a recovery Request
Cancel a recovery request
Additional functions
Setup a Custom Delay Module
Get delay module address given expiration and cooldown
Get Guardian Address
Disable Guardian
Add Guardian
Copy
```
import { createSafeSmartAccount, 
  createSmartAccountClient, 
  createComethPaymasterClient 
  } from "@cometh/connect-sdk-4337";
import { http } from "viem"
import { arbitrumSepolia } from "viem/chains";

const apiKey = process.env.COMETH_API_KEY;
const bundlerUrl = process.env.4337_BUNDLER_URL;
const chain = arbitrumSepolia

const publicClient = createPublicClient({
    chain,
    transport: http(),
    cacheTime: 60_000,
    batch: {
        multicall: { wait: 50 },
    },
});

const smartAccount = await createSafeSmartAccount({
    apiKey,
    publicClient,
    chain
 });
 
const paymasterClient = await createComethPaymasterClient({
    transport: http(paymasterUrl),
    chain,
    publicClient,
})
    
const smartAccountClient = createSmartAccountClient({
    account: smartAccount,
    chain,
    paymaster: paymasterClient,
    bundlerTransport: http(bundlerUrl),
    userOperation: {
        estimateFeesPerGas: async () => {
            return await paymasterClient.getUserOperationGasPrice();
        },
    },
})
        

await smartAccountClient.setUpRecoveryModule({});
```
Copy
```
const signer = await createNewSignerWithAccountAddress({
    apiKey: API_KEY_CONNECT,
    smartAccountAddress: smartAccount.account.address,
});

/*
In the case of passkeys, the signer object should look like:
{ 
    signerAddress: "0x...",
    deviceData: {
        browser: "Firefox",
        os: "macOS",
        platform: "desktop",
    };
    publicKeyId: "0x...";
    publicKeyX: "0x...";
    publicKeyY: "0x...";
}
*/
```
Copy
```
export const api = axios.create({
    baseURL:"https://api.4337.cometh.io"
});

api.defaults.headers.common["apisecret"] = process.env.COMETH_API_SECRET;

const body = {
    chainId: arbitrumSepolia.id.toString(),
    walletAddress: smartAccountClient.account.address,
    newOwner: signer.signerAddress,
    publicKeyId: signer.publicKeyId,
    publicKeyX: signer.publicKeyX,
    publicKeyY: signer.publicKeyY,
    deviceData: signer.deviceData
};

await api.post("/recovery/start", body);
```
Copy
```
export const api = axios.create({
    baseURL:"https://api.4337.cometh.io"
});

api.defaults.headers.common["apisecret"] = process.env.COMETH_API_SECRET;

const body = {
    chainId: arbitrumSepolia.id.toString(),
    walletAddress: smartAccountClient.account.address,
    publicKeyId: signer.publicKeyId, // Returned by the system, or you can concatenate X and Y  
    publicKeyX: signer.publicKeyX,
    publicKeyY: signer.publicKeyY,
    deviceData: signer.deviceData // {"os":"iOS"}
};

await api.post("/recovery/start-with-shared", body);
```
Copy
```
export const api = axios.create({
    baseURL:"https://api.4337.cometh.io"
});

api.defaults.headers.common["apisecret"] = process.env.COMETH_API_SECRET;

const body = {
  chainId: arbitrumSepolia.id.toString(),
  walletAddress: WALLET_ADDRESS,
};
            
await api.post(`/recovery/finalize`, body);
```
Copy
```
await smartAccountClient.isRecoveryActive({publicClient});

/* returned params:
{
    isDelayModuleDeployed = true,
    guardianAddress = "0x..."
}
*/
```
Copy
```
await smartAccountClient.getRecoveryRequest({  });

or 

await smartAccountClient.getRecoveryRequest({ effectiveDelayAddress });

/* returned params:
{
    txCreatedAt = UNIX_TIMESTAMP,
    txHash = "0x..."
}
*/
```
Copy
```
await smartAccountClient.cancelRecoveryRequest({effectiveDelayAddress});
```
Copy
```
const txHash = await smartAccountClient.setupCustomDelayModule({
    guardianAddress:GUARDIAN_ADDRESS,
    expiration: 3800,
    cooldown: 40800,
})
```
Copy
```
const delayModuleAddress = await smartAccountClient.getDelayModuleAddress({
    expiration: 3800,
    cooldown: 40800,
});
```
Copy
```
const guardianAddress = await smartAccountClient.getGuardianAddress({
    delayModuleAddress:DELAY_MODULE_ADDRESS,
});
```
Copy
```
const txHash = await smartAccountClient.disableGuardian({
    guardianAddress:GUARDIAN_ADDRESS,
    expiration: 3800,
    cooldown: 40800,
});
```
Copy
```
const txHash = await smartAccountClient.addGuardian(
    {
        delayModuleAddress:DELAY_MODULE_ADDRESS,
        guardianAddress:GUARDIAN_ADDRESS,
    }
);
```