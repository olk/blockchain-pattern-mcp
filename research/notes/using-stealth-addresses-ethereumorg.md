---
title: Using Stealth Addresses | ethereum.org
id: using-stealth-addresses-ethereumorg
tags:
- stealth
created: '2026-10-24T11:26:18.157619Z'
source: https://ethereum.org/developers/tutorials/stealth-addr/
source_domain: ethereum.org
fetched_at: '2026-10-24T11:26:18.155939Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Using Stealth Addresses | ethereum.org
Skip to main content
Using Stealth Addresses
Stealth address
privacy
cryptography
rust
wasm
Intermediate
Ori Pomerantz
November 30, 2025
16
minute read
Copy .md
Copy .md
Edit page
(opens in a new tab)
On this page
You're Bill. For reasons we won't go into, you want to donate to the "Alice for Queen of the World" campaign and have Alice know you donated so she'll reward you if she wins. Unfortunately, her victory is not guaranteed. There is a competing campaign, "Carol for Empress of the Solar System". If Carol wins, and she finds out you donated to Alice, you'll be in trouble. So you can't just transfer 200 ETH from your account to Alice's.
ERC-5564
(opens in a new tab)
has the solution. This ERC explains how to use
stealth addresses
(opens in a new tab)
for anonymous transfer.
Warning
: The cryptography behind stealth addresses is, as far as we know, sound. However, there are potential side-channel attacks.
Below
, you will see what you can do to reduce this risk.
How stealth addresses work
This article will attempt to explain stealth addresses in two ways. The first is
how to use them
. This part is sufficient to understand the rest of the article. Then, there is
an explanation of the mathematics behind it
. If you are interested in cryptography, read this part as well.
The simple version (how to use stealth addresses)
Alice creates two private keys and publishes the corresponding public keys (which can be combined into a single double-length meta-address). Bill also creates a private key and publishes the corresponding public key.
Using one party's public key and the other's private key, you can derive a shared secret known only to Alice and Bill (it can't be derived from the public keys alone). Using this shared secret, Bill obtains the stealth address and can send assets to it.
Alice also gets the address from the shared secret, but because she knows the private keys to the public keys she published, she can also get the private key that lets her withdraw from that address.
The mathematics (why stealth addresses work like this)
Standard stealth addresses use
elliptic-curve cryptography (ECC)
(opens in a new tab)
to get better performance with fewer key bits, while still keeping the same level of security. But for the most part we can ignore that and pretend we are using regular arithmetic.
There is a number everybody knows,
G
. You can multiply by
G
. But because of the nature of ECC, it is practically impossible to divide by
G
. The way public key cryptography generally works in Ethereum is that you can use a private key,
P
priv
, to sign transactions that are then verified by a public key,
P
pub
= GP
priv
.
Alice creates two private keys,
K
priv
and
V
priv
.
K
priv
will be used to spend money out of the stealth address, and
V
priv
to view the addresses that belong to Alice. Alice then publishes the public keys:
K
pub
= GK
priv
and
V
pub
= GV
priv
Bill creates a third private key,
R
priv
, and publishes
R
pub
= GR
priv
to a central registry (Bill could also have sent it to Alice, but we assume Carol is listening).
Bill calculates
R
priv
V
pub
= GR
priv
V
priv
, which he expects Alice also to know (explained below). This value is called
S
, the shared secret. This gives Bill a public key,
P
pub
= K
pub
+G*hash(S)
. From this public key, he can calculate an address and send whatever resources he wants to it. In the future, if Alice wins, Bill can tell her
R
priv
to prove the resources came from him.
Alice calculates
R
pub
V
priv
= GR
priv
V
priv
. This gives her the same shared secret,
S
. Because she knows the private key,
K
priv
, she can calculate
P
priv
= K
priv
+hash(S)
. This key lets her access assets in the address that results from
P
pub
= GP
priv
= GK
priv
+G*hash(S) = K
pub
+G*hash(S)
.
We have a separate viewing key to allow Alice to subcontract to Dave's World Domination Campaign Services. Alice is willing to let Dave know the public addresses and inform her when more money is available, but she doesn't want him spending her campaign money.
Because viewing and spending use separate keys, Alice can give Dave
V
priv
. Then Dave can calculate
S = R
pub
V
priv
= GR
priv
V
priv
and that way get the public keys (
P
pub
= K
pub
+G*hash(S)
). But without
K
priv
Dave cannot get the private key.
To summarize, these are the values known by the different participants.
Alice
Published
Bill
Dave
G
G
G
G
K
priv
-
-
-
V
priv
-
-
V
priv
K
pub
= GK
priv
K
pub
K
pub
K
pub
V
pub
= GV
priv
V
pub
V
pub
V
pub
-
-
R
priv
-
R
pub
R
pub
R
pub
= GR
priv
R
pub
S = R
pub
V
priv
= GR
priv
V
priv
-
S = R
priv
V
pub
= GR
priv
V
priv
S =
R
pub
V
priv
= GR
priv
V
priv
P
pub
= K
pub
+G*hash(S)
-
P
pub
= K
pub
+G*hash(S)
P
pub
= K
pub
+G*hash(S)
Address=f(P
pub
)
-
Address=f(P
pub
)
Address=f(P
pub
)
P
priv
= K
priv
+hash(S)
-
-
-
When stealth addresses go wrong
There are no secrets on the blockchain
. While stealth addresses can provide you with privacy, that privacy is susceptible to traffic analysis. To pick a trivial example, imagine that Bill funds an address and immediately sends a transaction to publish an
R
pub
value. Without Alice's
V
priv
, we can't be sure that this is a stealth address, but that is the way to bet. Then, we see another transaction that transfers all the ETH from that address to Alice's campaign fund address. We may not be able to prove it, but it's likely that Bill just donated to Alice's campaign. Carol would certainly think so.
It is easy for Bill to separate the publication of
R
pub
from the funding of the stealth address (do them at different times, from different addresses). However, that is insufficient. The pattern Carol looks for is that Bill funds an address, and then Alice's campaign fund withdraws from it.
One solution is for Alice's campaign not to withdraw the money directly, but use it to pay a third party. If Alice's campaign sends 10 ETH to Dave's World Domination Campaign Services, Carol only knows that Bill donated to one of Dave's customers. If Dave has enough customers, Carol would not be able to know if Bill donated to Alice who competes with her, or to Adam, Albert, or Abigail that Carol doesn't care about. Alice can include a hashed value with the payment, and then provide Dave the preimage, to prove that it was her donation. Alternatively, as noted above, if Alice gives Dave her
V
priv
, he already knows who the payment came from.
The main problem with this solution is that it requires Alice to care about secrecy when that secrecy benefits Bill. Alice may want to maintain her reputation so Bill's friend Bob will also donate to her. But it's also possible that she wouldn't mind exposing Bill, because then he'll be afraid of what will happen if Carol wins. Bill might end up providing Alice even more support.
Using multiple stealth layers
Instead of relying on Alice to preserve Bill's privacy, Bill can do it himself. He can generate multiple meta-addresses for fictional people, Bob and Bella. Bill then sends ETH to Bob, and "Bob" (who is actually Bill) sends it to Bella. "Bella" (also Bill) sends it to Alice.
Carol can still do traffic analysis and see the Bill-to-Bob-to-Bella-to-Alice pipeline. However, if "Bob" and "Bella" also use ETH for other purposes, it won't appear that Bill transferred anything to Alice, even if Alice immediately withdraws from the stealth address to her known campaign address.
Writing a stealth-address application
This article explains a stealth-address application
available on GitHub
(opens in a new tab)
.
Tools
There is
a typescript stealth address library
(opens in a new tab)
we could use. However, cryptographic operations can be CPU-intensive. I prefer to implement them in a compiled language, such as
Rust
(opens in a new tab)
, and use
WASM
(opens in a new tab)
to run the code in the browser.
We are going to use
Vite
(opens in a new tab)
and
React
(opens in a new tab)
. These are industry-standard tools; if you are not familiar with them, you can use
this tutorial
. To use Vite, we need Node.
See stealth addresses in action
Install the necessary tools:
Rust
(opens in a new tab)
and
Node
(opens in a new tab)
.
Clone the GitHub repository.
```
git clone https://github.com/qbzzt/251022-stealth-addresses.git
cd 251022-stealth-addresses
```
Copy
Shell
Install prerequisites and compile the Rust code.
```
cd src/rust-wasm
rustup target add wasm32-unknown-unknown   
cargo install wasm-pack   
wasm-pack build --target web
```
Copy
Shell
Start the web server.
```
cd ../..
npm install
npm run dev
```
Copy
Shell
Browse to
the application
(opens in a new tab)
. This application page has two frames: one for Alice's user interface and the other for Bill's. The two frames do not communicate; they are only on the same page for convenience.
As Alice, click
Generate a Stealth Meta-Address
. This will display the new stealth address and the corresponding private keys. Copy the stealth meta-address to the clipboard.
As Bill, paste the new stealth meta-address and click
Generate an address
. This gives you the address to fund for Alice.
Copy the address and Bill's public key and paste them in the "Private key for address generated by Bill" area of Alice's user interface. Once those fields are filled in, you will see the private key to access assets at that address.
You can use
an online calculator
(opens in a new tab)
to ensure the private key corresponds to the address.
How the program works
The WASM component
The source code that compiles into WASM is written in
Rust
(opens in a new tab)
. You can see it in
`src/rust-wasm/src/lib.rs`
(opens in a new tab)
. This code is primarily an interface between the JavaScript code and
the
`eth-stealth-addresses`
library
(opens in a new tab)
.
`Cargo.toml`
`Cargo.toml`
(opens in a new tab)
in Rust is analogous to
`package.json`
(opens in a new tab)
in JavaScript. It contains package information, dependency declarations, etc.
```
[package]
name = "rust-wasm"
version = "0.1.0"
edition = "2024"

[dependencies]
eth-stealth-addresses = "0.1.0"
hex = "0.4.3"
wasm-bindgen = "0.2.104"
getrandom = { version = "0.2", features = ["js"] }
```
Copy
Show all
(
10
)
The
`getrandom`
(opens in a new tab)
package needs to generate random values. That cannot be done by pure algorithmic means; it requires access to a physical process as a source of entropy. This definition specifies that we'll get that entropy by asking the browser we're running in.
```
console_error_panic_hook = "0.1.7"
```
Copy
This library
(opens in a new tab)
gives us more meaningful error messages when the WASM code panics and cannot continue.
```
[lib]
crate-type = ["cdylib", "rlib"]
```
Copy
The output type required to produce WASM code.
`lib.rs`
This is the actual Rust code.
```
use wasm_bindgen::prelude::*;
```
Copy
Rust
The definitions to create a WASM package out of Rust. They are documented
here
(opens in a new tab)
.
```
use eth_stealth_addresses::{
    generate_stealth_meta_address,
    generate_stealth_address,
    compute_stealth_key
};
```
Copy
Rust
The functions we need from
the
`eth-stealth-addresses`
library
(opens in a new tab)
.
```
use hex::{decode,encode};
```
Copy
Rust
Rust typically uses byte
arrays
(opens in a new tab)
(
`[u8; <size>]`
) for values. But in JavaScript, we typically use hexadecimal strings.
The
`hex`
library
(opens in a new tab)
translates for us from one representation to the other.
```
#[wasm_bindgen]
```
Copy
Rust
Generate WASM bindings to be able to call this function from JavaScript.
```
pub fn wasm_generate_stealth_meta_address() -> String {
```
Copy
Rust
The easiest way to return an object with multiple fields is to return a JSON string.
```
    let (address, spend_private_key, view_private_key) = 
        generate_stealth_meta_address();
```
Copy
Rust
The
`generate_stealth_meta_address`
(opens in a new tab)
returns three fields:
The meta-address (
K
pub
and
V
pub
)
The viewing private key (
V
priv
)
The spending private key (
K
priv
)
The
tuple
(opens in a new tab)
syntax lets us separate those values again.
```
    format!("{{\"address\":\"{}\",\"view_private_key\":\"{}\",\"spend_private_key\":\"{}\"}}",
        encode(address),
        encode(view_private_key),
        encode(spend_private_key)
    )
}
```
Copy
Rust
Use the
`format!`
(opens in a new tab)
macro to generate the JSON-encoded string. Use
`hex::encode`
(opens in a new tab)
to change the arrays to hex strings.
```
fn str_to_array<const N: usize>(s: &str) -> Option<[u8; N]> {
```
Copy
Rust
This function turns a hex string (provided by JavaScript) into a byte array. We use it to parse values provided by the JavaScript code. This function is complicated because of how Rust handles arrays and vectors.
The
`<const N: usize>`
expression is called a
generic
(opens in a new tab)
.
`N`
is a parameter that controls the length of the returned array. The function is actually called
`str_to_array::<n>`
, where
`n`
is the array length.
The return value is
`Option<[u8; N]>`
, which means the returned array is
optional
(opens in a new tab)
. This is a typical pattern in Rust for functions that may fail.
For example, if we call
`str_to_array::10("bad060a7")`
, the function is supposed to return a ten-value array, but the input is only four bytes. The function needs to fail, and it does so by returning
`None`
. The return value for
`str_to_array::4("bad060a7")`
would be
`Some<[0xba, 0xd0, 0x60, 0xa7]>`
.
```
    // decode returns Result<Vec<u8>, _>
    let vec = decode(s).ok()?;
```
Copy
Rust
The
`hex::decode`
(opens in a new tab)
function return a
`Result<Vec<u8>, FromHexError>`
. The
`Result`
(opens in a new tab)
type can contain either a successfult result (
`Ok(value)`
) or an error (
`Err(error)`
).
The
`.ok()`
method turns the
`Result`
into an
`Option`
, whose value is either the
`Ok()`
value if successful or
`None`
if not. Finally, the
question mark operator
(opens in a new tab)
aborts the current functions and returns a
`None`
if the
`Option`
is empty. Otherwise, it unwraps the value and returns that (in this case, to assign a value to
`vec`
).
This looks like a strangely convoluted method to handle errors, but
`Result`
and
`Option`
ensure that all errors are handled, one way or another.
```
    if vec.len() != N { return None; }
```
Copy
Rust
If the number of bytes is incorrect, that's a failure, and we return
`None`
.
```
    // try_into consumes vec and attempts to make [u8; N]
    let array: [u8; N] = vec.try_into().ok()?;
```
Copy
Rust
Rust has two array types.
Arrays
(opens in a new tab)
have a fixed size.
Vectors
(opens in a new tab)
can grow and shrink.
`hex::decode`
returns a vector, but the
`eth_stealth_addresses`
library wants to receive arrays.
`.try_into()`
(opens in a new tab)
converts a value into another type, for example, a vector into an array.
```
    Some(array)
}
```
Copy
Rust
Rust does not require you to use the
`return`
(opens in a new tab)
keyword when returning a value at the end of a function.
```
#[wasm_bindgen]
pub fn wasm_generate_stealth_address(stealth_address: &str) -> Option<String> {
```
Copy
Rust
This function receives a public meta-address, which includes both
V
pub
and
K
pub
. It returns the stealth address, the public key to publish (
R
pub
), and a one-byte scan value that speeds up the identification of which published addresses may belong to Alice.
The scan value is part of the shared secret (
S = GR
priv
V
priv
). This value is available to Alice, and checking it is much faster than checking whether
f(K
pub
+G*hash(S))
equals the published address.
```
    let (address, r_pub, scan) = 
        generate_stealth_address(&str_to_array::<66>(stealth_address)?);
```
Copy
Rust
We use the library's
`generate_stealth_address`
(opens in a new tab)
.
```
    format!("{{\"address\":\"{}\",\"rPub\":\"{}\",\"scan\":\"{}\"}}",
        encode(address),
        encode(r_pub),
        encode(&[scan])
    ).into()
}
```
Copy
Rust
Prepare the JSON-encoded output string.
```
#[wasm_bindgen]
pub fn wasm_compute_stealth_key(
    address: &str, 
    bill_pub_key: &str, 
    view_private_key: &str,
    spend_private_key: &str    
) -> Option<String> {
    .
    .
    .
}
```
Copy
Rust
Show all
(
11
)
This function uses the library's
`compute_stealth_key`
(opens in a new tab)
to calculate the private key to withdraw from the address (
R
priv
). This calculation requires these values:
The address (
Address=f(P
pub
)
)
The public key generated by Bill (
R
pub
)
The view private key (
V
priv
)
The spend private key (
K
priv
)
```
#[wasm_bindgen(start)]
```
Copy
Rust
`#[wasm_bindgen(start)]`
(opens in a new tab)
specifies that the function is executed when the WASM code is initialized.
```
pub fn main() {
    console_error_panic_hook::set_once();
}
```
Copy
Rust
This code specifies that panic output be sent to the JavaScript console. To see it in action, use the application and give Bill an invalid meta-address (just change one hexadecimal digit). You will see this error in the JavaScript console:
```
rust_wasm.js:236 panicked at /home/ori/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/subtle-2.6.1/src/lib.rs:701:9:
assertion `left == right` failed
  left: 0
 right: 1
```
Copy
Followed by a stack trace. Then give Bill the valid meta-address, and give Alice either an invalid address or an invalid public key. You will see this error:
```
rust_wasm.js:236 panicked at /home/ori/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/eth-stealth-addresses-0.1.0/src/lib.rs:78:9:
keys do not generate stealth address
```
Copy
Again, followed by a stack trace.
The User interface
The user interface is written using
React
(opens in a new tab)
and served by
Vite
(opens in a new tab)
. You can learn about them using
this tutorial
. There is no need for
WAGMI
(opens in a new tab)
here because we do not interact directly with a blockchain or a wallet.
The only non-obvious part of the user interface is WASM connectivity. Here is how it works.
`vite.config.js`
This fine contains
the Vite configuration
(opens in a new tab)
.
```
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import wasm from "vite-plugin-wasm";

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), wasm()],
})
```
Copy
JS
We need two Vite plugins:
react
(opens in a new tab)
and
wasm
(opens in a new tab)
.
`App.jsx`
This file is the main component of the application. It is a container that includes two components:
`Alice`
and
`Bill`
, the user interfaces for those users. The relevant part for WASM is the initialization code.
```
import init from './rust-wasm/pkg/rust_wasm.js'
```
Copy
JSX
When we use
`wasm-pack`
(opens in a new tab)
, it creates two files we use here: a wasm file with the actual code (here,
`src/rust-wasm/pkg/rust_wasm_bg.wasm`
) and a JavaScript file with the definitions to use it (here,
`src/rust-wasm/pkg/rust_wasm.js`
). The default export of that JavaScript file is code that needs to run to initiate WASM.
```
function App() {
    .
    .
    .
  useEffect(() => {
    const loadWasm = async () => {
      try {
        await init();
        setWasmReady(true)
      } catch (err) {
        console.error('Error loading wasm:', err)
        alert("Wasm error: " + err)
      }
    }

    loadWasm()
    }, []
  )
```
Copy
JSX
Show all
(
18
)
The
`useEffect`
hook
(opens in a new tab)
lets you specify a function that gets executed when state variables change. Here, the list of state variables is empty (
`[]`
), so this function is executed only once when the page loads.
The effect function has to return immediately. To use asynchronous code, such as the WASM
`init`
(which has to load the
`.wasm`
file and therefore takes time) we define an internal
`async`
(opens in a new tab)
function and run it without an
`await`
.
`Bill.jsx`
This is the user interface for Bill. It has a single action, creating an address based on the stealth meta-address provided by Alice.
```
import { wasm_generate_stealth_address } from './rust-wasm/pkg/rust_wasm.js'
```
Copy
JSX
In addition to the default export, the JavaScript code generated by
`wasm-pack`
exports a function for every function in the WASM code.
```
            <button onClick={() => {
              setPublicAddress(JSON.parse(wasm_generate_stealth_address(stealthMetaAddress)))
            }}>
```
Copy
JSX
To call WASM functions, we just call the function exported by the JavaScript file created by
`wasm-pack`
.
`Alice.jsx`
The code in
`Alice.jsx`
is analogous, except that Alice has two actions:
Generate a meta-address
Get the private key for an address published by Bill
Conclusion
Stealth addresses are not panacea; they have to be
used correctly
. But when used correctly, they can enable privacy on a public blockchain.
See here for more of my work
(opens in a new tab)
.