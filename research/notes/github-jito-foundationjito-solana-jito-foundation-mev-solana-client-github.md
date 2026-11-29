---
title: 'GitHub - jito-foundation/jito-solana: Jito Foundation MEV Solana Client ·
  GitHub'
id: github-jito-foundationjito-solana-jito-foundation-mev-solana-client-github
tags:
- eigenlayer
created: '2026-10-24T10:45:41.899262Z'
source: https://github.com/jito-foundation/jito-solana
source_domain: github.com
fetched_at: '2026-10-24T10:45:41.897939Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

GitHub - jito-foundation/jito-solana: Jito Foundation MEV Solana Client · GitHub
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
master
Branches
Tags
Go to file
Code
Open more actions menu
Latest commit
History
34,644 Commits
34,644 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.buildkite
.buildkite
.cargo
.cargo
.config
.config
.github
.github
account-decoder-client-types
account-decoder-client-types
account-decoder
account-decoder
accounts-cluster-bench
accounts-cluster-bench
accounts-db
accounts-db
bam-banking-bench
bam-banking-bench
bam-local-cluster
bam-local-cluster
banking-stage-ingress-types
banking-stage-ingress-types
banks-client
banks-client
banks-interface
banks-interface
banks-server
banks-server
bloom
bloom
bls-cert-verify
bls-cert-verify
bls-sigverify
bls-sigverify
bucket_map
bucket_map
builtins-default-costs
builtins-default-costs
builtins
builtins
bundle
bundle
ci
ci
clap-utils
clap-utils
clap-v3-utils
clap-v3-utils
cli-config
cli-config
cli-output
cli-output
cli
cli
client-test
client-test
client
client
compute-budget-instruction
compute-budget-instruction
compute-budget
compute-budget
conformance
conformance
connection-cache
connection-cache
core
core
cost-model
cost-model
cpu-utils
cpu-utils
dev-bins
dev-bins
dev
dev
docs
docs
download-utils
download-utils
entry
entry
faucet-cli
faucet-cli
faucet
faucet
feature-set
feature-set
fee
fee
fs
fs
genesis-utils
genesis-utils
genesis
genesis
geyser-plugin-host
geyser-plugin-host
geyser-plugin-manager
geyser-plugin-manager
gossip-cli
gossip-cli
gossip
gossip
install
install
io-uring
io-uring
jemalloc
jemalloc
jito-protos
jito-protos
jito-tip-router-snapshot-service
jito-tip-router-snapshot-service
keygen
keygen
lattice-hash
lattice-hash
leader-schedule
leader-schedule
ledger-tool
ledger-tool
ledger
ledger
local-cluster
local-cluster
logger
logger
math-utils
math-utils
measure
measure
merkle-tree
merkle-tree
metrics
metrics
multinode-demo
multinode-demo
net-utils
net-utils
net
net
notifier
notifier
perf
perf
poh-bench
poh-bench
poh
poh
precompiles
precompiles
program-binaries
program-binaries
program-runtime
program-runtime
program-test
program-test
programs
programs
pubsub-client
pubsub-client
quic-client
quic-client
random
random
rayon-threadlimit
rayon-threadlimit
rbpf-cli
rbpf-cli
remote-wallet
remote-wallet
reserved-account-keys
reserved-account-keys
rpc-client-api
rpc-client-api
rpc-client-nonce-utils
rpc-client-nonce-utils
rpc-client-types
rpc-client-types
rpc-client
rpc-client
rpc-test
rpc-test
rpc
rpc
runtime-transaction
runtime-transaction
runtime
runtime
scheduling-utils
scheduling-utils
scripts
scripts
sdk
sdk
send-transaction-service
send-transaction-service
snapshots
snapshots
View all files
Repository files navigation
About
This repository contains Jito's fork of the Solana validator.
We recommend checking out our
Gitbook
for
more detailed instructions on building and running Jito-Solana.
1. Install rustc, cargo and rustfmt.
```
$ curl https://sh.rustup.rs -sSf | sh
$ source $HOME/.cargo/env
$ rustup component add rustfmt
```
The
`rust-toolchain.toml`
file pins a specific rust version and ensures that
cargo commands run with that version. Note that cargo will automatically install
the correct version if it is not already installed.
On Linux systems you may need to install libssl-dev, pkg-config, zlib1g-dev, protobuf etc.
On Ubuntu:
```
$ sudo apt-get update
$ sudo apt-get install libssl-dev libudev-dev pkg-config zlib1g-dev llvm clang cmake make libprotobuf-dev protobuf-compiler libclang-dev
```
On Fedora:
```
$ sudo dnf install openssl-devel systemd-devel pkg-config zlib-devel llvm clang cmake make protobuf-devel protobuf-compiler perl-core clang-devel
```
2. Download the source code.
```
$ git clone https://github.com/jito-foundation/jito-solana.git
$ cd jito-solana
```
3. Build.
```
$ ./cargo build
```
Note
Note that this builds a debug version that is
not suitable for running a testnet or mainnet validator
. Please read
the install guide
for instructions to build a release version for test and production uses.
4. Grant capabilities for XDP (Linux-only).
XDP transmit is enabled on Linux by default and requires extra capabilities. After building, grant them to the validator binary:
```
$ sudo setcap 'cap_net_admin,cap_net_raw+eip' <path-to-agave-validator-binary>
```
For XDP zero-copy mode (
`--xdp-zero-copy`
), additional capabilities are needed:
```
$ sudo setcap 'cap_net_admin,cap_net_raw,cap_bpf,cap_perfmon+eip' <path-to-agave-validator-binary>
```
Testing
Run the test suite:
```
$ ./cargo nextest run --profile ci  --cargo-profile ci --config-file .config/nextest.toml
```
Starting a local testnet
Start your own testnet locally, instructions are in the
online docs
.
Accessing the remote development cluster
`devnet`
- stable public cluster for development accessible via
devnet.solana.com. Runs 24/7. Learn more about the
public clusters
Benchmarking
First, install the nightly build of rustc.
`cargo bench`
requires the use of the
unstable features only available in the nightly build.
```
$ rustup install nightly
```
Run the benchmarks:
```
$ cargo +nightly bench
```
Release Process
The release process for this project is described
here
.
Code coverage
To generate code coverage statistics:
```
$ scripts/coverage.sh
$ open target/cov/lcov-local/index.html
```
Why coverage? While most see coverage as a code quality metric, we see it primarily as a developer
productivity metric. When a developer makes a change to the codebase, presumably it's a
solution
to
some problem. Our unit-test suite is how we encode the set of
problems
the codebase solves. Running
the test suite should indicate that your change didn't
infringe
on anyone else's solutions. Adding a
test
protects
your solution from future changes. Say you don't understand why a line of code exists,
try deleting it and running the unit-tests. The nearest test failure should tell you what problem
was solved by that code. If no test fails, go ahead and submit a Pull Request that asks, "what
problem is solved by this code?" On the other hand, if a test does fail and you can think of a
better way to solve the same problem, a Pull Request with your solution would most certainly be
welcome! Likewise, if rewriting a test can better communicate what code it's protecting, please
send us that patch!
About
Jito Foundation MEV Solana Client
Topics
mev
solana
validator
Resources
Readme
Apache-2.0 license
Contributing
Contributing
Security policy
Security policy
Activity
Custom properties
Stars
762
stars
Watchers
16
watching
Forks
424
forks
Report repository
Releases
Packages
Used by
Contributors
Languages
You can’t perform that action at this time.