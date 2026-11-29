---
title: Data Structures | WalletConnect Specs
id: data-structures-walletconnect-specs
tags:
- walletconnect
created: '2026-10-24T11:41:42.498935Z'
source: https://specs.walletconnect.com/2.0/specs/clients/sign/data-structures
source_domain: specs.walletconnect.com
fetched_at: '2026-10-24T11:41:42.498119Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Data Structures | WalletConnect Specs
Skip to main content
On this page
Sign Data Structures
​
In this document we define data structures and definitions used in the v2.0-rc protocol
Relay
​
Relay is defined by the transport protocol used for the two clients to publish and subscribe messages between each other.
```
{  "protocol": string,  "data": string, // optional}
```
Session
​
Session is a topic encrypted by a symmetric key derived using a key agreement established after an approved proposal and it has a controller participant that can update its accounts, methods, events and expiry.
```
{  "topic": string,  "pairingTopic: string,  "relay": {    "protocol": string,    "data": string  },  "self": {    "publicKey": string,    "metadata": Metadata  },  "peer": {    "publicKey": string,    "metadata": Metadata  },  "expiry": Int64, // timestamp (seconds)  "acknowledged": boolean,  "controller": string,  "namespaces": {    "<namespace_name>" : {      "chains": [string], // Optional      "accounts": [string],      "methods": [string],      "events": [string]    }  },  "requiredNamespaces": {    "<namespace_name>" : {      "chains": [string],      "methods": [string],      "events": [string]    }  },  "specialNamespaces": {    "<namespace_name>" : {      "methods": [string],      "events": [string]    }  }}
```
Proposal
​
Proposal is sent by the proposer client to be approved or rejected by the responder who is assumed to be the controller of the resulting session and will respond with its public key to derive the future topic and symKey.
```
{  "id": number, // json-rpc request id  "relays": [    {      "protocol": string,      "data": string    }  ],  "proposer": {    "publicKey": string,    "metadata": Metadata  },  "requiredNamespaces": {    "<namespace_name>" : {      "chains": [string],      "methods": [string],      "events": [string]    }  },  "pairingTopic": string}
```
Response
​
Response is sent by the responder client and can either be an approval or rejection to the proposal made and if approved will be followed by a settlement request on the new topic derived from the hashed symmetric key from the key agreement
```
// Approval{  "relay": {    "protocol": string,    "data": string // Optional  },  "responderPublicKey": string}// Rejection{  "error": {    "code": Int64,    "message": string  }}
```
Settlement
​
Settlement is sent by the responder after approval and it's broadcasted right after the response on the new topic derived from the hashed symmetric key from the key agreement
```
{  "relay": {    "protocol": string,    "data": string // Optional  },  "controller": {    "publicKey": string,    "metadata": Metadata  },  "namespaces": {    "<namespace_name>": {      "accounts": [string],      "methods": [string],      "events": [string]    }  },  "requiredNamespaces": {    "<namespace_name>": {      "chains": [string],      "methods": [string],      "events": [string]    }  },  "optionalNamespaces": {    "<namespace_name_OR_chain>": {      "chains": [string],      "methods": [string],      "events": [string]    }  },  "specialNamespaces": {    "<namespace_name>" : {      "methods": [string],      "events": [string]    }  },  "sessionProperties": {    "property": string  },  "expiry": Int64, // seconds  "sessionProperties": [string, string] //optional}
```
Verify Context
​
Verify Context is appended to Session Proposals and Session Requests to provide metadata that was constructed internally by the client that is relevant to the specific proposal or request
```
{  "verified": {    "origin": string,    "validation": "UNKNOWN" | "VALID" | "INVALID",    "verifyUrl": string  }}
```
Namespace Config
​
Namespace Config is set within the setNamespaceConfig method that is a part of the Sign client. It defines Special and Supported Namespaces and must be called after initialization of the SDK and before approve session method.
```
{   "supportedNamespaces": {    "<namespace_name>": {      "chains": [string],      "methods": [string],      "events": [string],      "accounts": [string]    }  },  "specialNamespaces": {    "<namespace_name>" : {      "methods": [string],      "events": [string]    }  }}
```
Wallet Authentication Data Structures
​
Miscellaneous
​
```
interface Participant {  publicKey: string;  metadata: Metadata;}interface SessionAuthenticateRequest {  id: number;  topic: string;  params: {    requester: Participant;    authPayload: PayloadParams;    expiryTimestamp: number;  };}
```
Request Params
​
```
interface RequestParams {  chains: string[];  domain: string;  nonce: string;  aud?: string;  type?: string;  nbf?: string;  exp?: string;  statement?: string;  requestId?: string;  resources?: string[];  pairingTopic?: string;  methods?: string[];}
```
Respond Params
​
```
type RespondParams = ResultResponse | ErrorResponse;
```
Payload Params (partial Cacao)
​
Used for requester to authenticate wallet
```
interface PayloadParams {  type: string; // same as Cacao Header type (t)  chains: string[];  domain: string;  aud: string;  version: string;  nonce: string;  iat: string;  nbf?: string;  exp?: string;  statement?: string;  requestId?: string;  resources?: string[];}
```
Response
​
```
interface SessionAuthenticateResponseParams {  responder: Participant;  cacaos: Cacao[];}type Response = SessionAuthenticateResponseParams | ErrorResponse;
```
Pending Request
​
```
interface PendingRequest {  id: number;  pairingTopic: string;  requester: Participant;  authPayload: PayloadParams;  expiryTimestamp: number;  verifyContext: Verify.Context;;}
```
Cacao Header (
CAIP-74
)
​
```
interface CacaoHeader {  t: string;}
```
Cacao Payload (
CAIP-74
)
​
```
interface CacaoPayload {  iss: string;  domain: string;  aud: string;  version: string;  nonce: string;  iat: string;  nbf?: string;  exp?: string;  statement?: string;  requestId?: string;  resources?: string[];}
```
Cacao Signature (
CAIP-74
)
​
```
interface CacaoSignature {  t: string;  s: string;  m?: string;}
```
Cacao (
CAIP-74
)
​
```
interface Cacao {  h: CacaoHeader;  p: CacaoPayload;  s: CacaoSignature;}
```
Result Response
​
```
// signatures is an array of signed CACAOs for each requested chaininterface ResultResponse {  id: number;  auths: Cacao[];}
```
Error Response
​
```
interface ErrorResponse {  id: number;  error: {    code: number;    message: string;  };}
```
Sign Data Structures
Relay
Session
Proposal
Response
Settlement
Verify Context
Namespace Config
Wallet Authentication Data Structures
Miscellaneous
Request Params
Respond Params
Payload Params (partial Cacao)
Response
Pending Request
Cacao Header (CAIP-74)
Cacao Payload (CAIP-74)
Cacao Signature (CAIP-74)
Cacao (CAIP-74)
Result Response
Error Response