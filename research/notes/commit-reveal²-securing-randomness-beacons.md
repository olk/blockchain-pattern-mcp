---
title: 'Commit-Reveal²: Securing Randomness Beacons'
id: commit-reveal²-securing-randomness-beacons
tags:
- reveal
created: '2026-10-24T11:11:32.263773Z'
source: https://arxiv.org/abs/2504.03936
source_domain: arxiv.org
fetched_at: '2026-10-24T11:11:32.262818Z'
fetch_provider: builtin
status: draft
type: note
tier: institutional
content_type: paper
deprecated: false
raw_file: raw/commit-reveal²-securing-randomness-beacons.pdf
doi: arXiv:2504.03936
---

1
Commit-Reveal²: Securing Randomness Beacons
with Randomized Reveal Order in Smart Contracts
Suhyeon Lee, Euisin Gee, Najmeh Soroush, Muhammed Ali Bingol and Kaibin Huang
Abstract—Simple commit–reveal beacons are vulnerable to
last-revealer strategies, and existing descriptions often leave
accountability and recovery mechanisms unspecified for practical
deployments. We present Commit–Reveal2, a layered design for
blockchain deployments that cryptographically randomizes the
final reveal order, together with a concrete accountability and
fallback mechanism that we implement as smart-contract logic.
The protocol is architected as a hybrid system, where routine
coordination runs off chain for efficiency and the blockchain
acts as the trust anchor for commitments and the final arbiter
for disputes. Our implementation covers leader coordination, on-
chain verification, slashing for non-cooperation, and an explicit
on-chain recovery path that maintains progress when off-chain
coordination fails. We formally define two security goals for
distributed randomness beacons, unpredictability and bit-wise
bias resistance, and we show that Commit–Reveal2 meets these
notions under standard hash assumptions in the random-oracle
model. In measurements with small to moderate operator sets, the
hybrid design reduces on-chain gas by more than 80% compared
to a fully on-chain baseline. We release a publicly verifiable
prototype and evaluation artifacts to support replication and
adoption in blockchain applications.
Index Terms—Blockchain, Distributed Randomness, Commit-
Reveal, Smart Contract, Accountability
I. INTRODUCTION
Secure randomness generation plays a critical role in
blockchain systems. Randomness is essential for validator
selection in Proof-of-Stake (PoS) blockchains, cryptographic
protocols like Zero-Knowledge Proofs (ZKP), and determin-
ing fair execution orders in decentralized finance (DeFi).
To systematically provide secure and unbiased randomness,
Distributed Randomness Beacons (DRBs) have been proposed
as foundational components in blockchain systems. A DRB
is a mechanism that generates randomness in a decentralized
manner, ensuring that no single participant can control or
predict the output. By leveraging multiple participants and
cryptographic techniques, DRBs aim to deliver randomness
that is both unpredictable and tamper-resistant, which is crucial
for maintaining the integrity of various blockchain applica-
tions.
However, securely generating randomness in a distributed
environment is highly challenging. Randomness generation
mechanisms must simultaneously satisfy safety, which ensures
resistance to manipulation, and liveness, which guarantees
availability when requested. Achieving both properties per-
fectly is impractical; instead, the degree to which each property
Suhyeon Lee, Euisin Gee, Najmeh Soroush, and Muhammed Ali Bingol
are with Tokamak Network (email: {suhyeon, justin, nil, muhammed} [at]
tokamak.network).
is satisfied critically impacts the security and efficiency of
blockchain systems.
Among these mechanisms, the Commit-Reveal mechanism
is widely adopted due to its structural simplicity and ease of
implementation. While it provides strong safety guarantees, it
suffers from a critical weakness in liveness: if any participant
fails to reveal their secret, randomness generation halts. The
Last Revealer Attack exacerbates this issue, as the last par-
ticipant can strategically decide whether to reveal in order to
generate a random number or not. This attack becomes partic-
ularly concerning when the sequence or outcome determined
by the randomness directly impacts financial incentives, giving
attackers strong economic motivation.
To address these issues, this paper introduces the Commit-
Reveal² mechanism, an efficient and secure Distributed Ran-
domness Beacon that can be directly implemented via smart
contracts. Commit-Reveal² minimizes opportunities for last re-
vealer attacks by randomizing the reveal order of secret values.
Specifically, the mechanism layers two Commit-Reveal pro-
cesses: the first phase generates randomness used to determine
the reveal order in the second phase. This approach reduces
the attacker’s ability to manipulate the order while maintaining
the same level of security with lower security deposits. Ad-
ditionally, we introduce an overlapped-commitment structure
and optimize communication costs by offloading key reveal
processes to off-chain networks. Our primary contributions
are:
• Layered
Commit–Reveal2. We design a two-layer
commit–reveal that cryptographically randomizes the fi-
nal reveal order. Under standard hash assumptions, this
makes it computationally hard for an adversary to ensure
a last-revealer position ex ante, thereby weakening the
core leverage of the attack.
• Gas-Efficient Hybrid Implementation. We architect the
protocol as a hybrid on-chain/off-chain system: routine
steps occur off chain for efficiency, while the chain
serves as a trust anchor for commitments and as the
arbiter for disputes. In our measurements for small to
moderate operator sets, this reduces gas usage by over
80% compared to a fully on-chain baseline.
• Accountability and Fallback. We implement an on-
chain framework that adjudicates participant withholding
and leader failure, and offers refunds to consumers during
pauses, preserving auditability and aiming for conditional
liveness.
• Formal Security Framework. We formalize unpre-
dictability and bit-wise bias-resistance for DRBs and
show that Commit–Reveal2 satisfies these notions under
arXiv:2504.03936v2  [cs.CR]  17 Sep 2025


---

2
the random-oracle model.
• Public, Verifiable Prototype. We release a complete pro-
totype of Commit–Reveal2 and its accountability logic,
together with the code and datasets used in our evaluation,
to facilitate replication and adoption.
The remainder of this paper is structured to unfold our
design. Section II surveys related work. Section III defines our
security model. Section IV details the core Commit-Reveal2
protocol. Section V elaborates on the accountability and fall-
back mechanisms for the practical use of off-chain network.
Section VI and Section VII present the security analysis and
implementation, respectively. Section VIII analyzes the overall
cost of the proposed protocol and the practicality of griefing
attacks. Section IX discusses extensions, and Section X con-
cludes the paper.
II. RELATED WORKS
DRB are crucial primitives in a wide range of blockchain
applications, including validator selection in Proof-of-Stake
(PoS)
protocols,
cryptographic
schemes
such
as
Zero-
Knowledge Protocols (ZKPs), and decentralized finance
(DeFi). Despite extensive research, existing solutions often in-
volve trade-offs among unbiasability, liveness, cost-efficiency,
and scalability.
Commit-Reveal and VDF-Based Schemes. One class of
DRBs relies on commit-reveal protocols, where participants
first commit to a secret and only reveal it after other com-
mitments are sealed. Simple implementations, such as RAN-
DAO [1], provide conceptual clarity and low complexity, but
suffer from poor liveness or manipulation [2], notably the
last revealer attack where the final participant strategically
withholds their secret. To mitigate such issues and ensure un-
predictability over time, Verifiable Delay Functions (VDFs) [3]
have been integrated with commit-reveal structures, allowing
the beacon to recover from incomplete reveals and maintain
fairness. Protocols like Bicorn [4], which incorporate VDFs to
prevent adversarial grinding, illustrate the potential of combin-
ing commit-reveal approaches with cryptographic delay prim-
itives. Such hybrid solutions leverage the enforced temporal
structure of VDFs to improve both safety and liveness without
excessively relying on costly on-chain incentives.
VRF and Threshold Cryptography-Based Schemes. An-
other family of DRB solutions employs Verifiable Random
Functions (VRFs) and threshold cryptographic techniques to
achieve unbiasable, non-interactive randomness. VRF-based
constructions, as utilized in Algorand [5] and Ouroboros [6],
enable any party to produce a publicly verifiable random
output, ensuring integrity and scalability. Threshold-based
schemes like RandHound [7] and HydRand [8] rely on Pub-
licly Verifiable Secret Sharing (PVSS) to distribute trust and
ensure robustness against colluding adversaries. By spreading
control over multiple participants, these protocols achieve high
fault tolerance and transparency, although they may still face
communication overhead and incentive alignment issues.
Despite these diverse approaches, research on DRB as
smart contracts is limited. Even though efficient DRB de-
signs and implementation in smart contract levels [4], [9]–
[11] are proposed, there is a lack of code disclosure, and
economic structure analysis for rational use in DApp using
smart contracts. Also, these works are all related to DRBs
using VDF, which is not considered to be in a practical
level considering the gas cost and ASIC chips provision. Our
proposed mechanism, Commit-Reveal2, aims to address these
limitations by combining a layered commit-reveal process with
randomized reveal ordering.
III. SECURITY MODEL
This section states the threat model for our distributed
randomness beacon and fixes the assumptions under which
the protocol is analyzed.
A. System Overview and Assumptions
We consider a layered Commit–Reveal2 design that operates
off chain in the common case and shifts to an on-chain fallback
when coordination fails, with a designated leader coordinating
routine steps. Parties include operators (one of whom is the
leader), consumers who request randomness, and the on-chain
contract that enforces verification and penalties. Adversaries
may control any subset of operators, including the leader,
and can withhold messages off chain, submit late within on-
chain windows, or attempt to post inconsistent data; all such
behavior is adjudicated by the fallback logic on chain.
We assume standard cryptographic and communication
primitives. Hash functions are modeled in the random-oracle
style in our proofs, commitments and messages are authenti-
cated using EIP-712 signatures and verified by the contract,
and off-chain channels between the leader and operators are
authenticated. At least one operator can be honest in a round,
and deposits with slashing provide accountability when faults
are detected. Consumers should be protected by a refund
option while service is paused. These assumptions reflect
how the hybrid protocol anchors security on chain while
minimizing routine on-chain work.
B. Security Goals and Definitions
With the setting fixed, we now evaluate security along two
axes: unpredictability of future outputs, and bias-resistance,
formalized as bit-wise unpredictability.
Let λ ∈N be the security parameter. A probabilistic
polynomial-time (PPT) adversary A observes the public tran-
script and past beacon outputs Ω1, . . . , Ωτ−1, and may main-
tain arbitrary state stτ−1. Unless otherwise noted, probabilities
are taken over the randomness of the beacon and of the
adversary. We adopt the standard formulations in [12], [13].
Definition 1 (Unpredictability). A DRB is unpredictable if for
every PPT A,
Aunpred
DRB,A
def
= Pr
"
(j, Ω′
j) ←A(Ω1, . . . , Ωτ−1, stτ−1);
j ≥τ ∧Ω′
j = Ωj
#
≤negl(λ).
Intuitively, bias-resistance requires that no efficient adver-
sary can predict any designated bit of the next output with
probability non-negligibly better than 1/2. Let Ωτ ∈{0, 1}b
denote the beacon output in round τ with bit-length b, and let
[b] ≜{1, . . . , b}.


---

3
Definition 2 (Bias-Resistance (Bit-wise Unpredictability)). A
DRB is bias-resistant if for every PPT family {Ak}k∈[b], for
every round τ ≥1 and every position k ∈[b],
Abias
DRB,Ak = Pr
h
Ω′
τ[k] ←Ak(Ω1, . . . , Ωτ−1, stτ−1)
∧Ω′
τ[k] = Ωτ[k]
i
≤1
2 + negl(λ).
Definition 2 articulates bit-wise next-bit unpredictability
conditioned on the public transcript, thereby ruling out any
PPT strategy that skews the distribution of individual out-
put bits by more than a negligible margin. In Definition 1,
allowing the adversary to target any future round j ≥τ
merely strengthens the quantification without changing its
essence; specializing to the immediate next round (j = τ) is
equivalent for our analysis. The proofs that follow instantiate
these notions under standard hash-function assumptions in the
random-oracle model.
IV. PROTOCOL DESCRIPTION
In this section, we provide a comprehensive overview of the
proposed Commit-Reveal2 protocol. We begin by describing
the baseline on-chain implementation, which executes all steps
directly on the blockchain. Next, we present an off-chain
leveraged hybrid protocol designed to minimize on-chain costs
by optimally shifting storage operations off-chain, requiring
only two transactions.
A. On-Chain Commit-Reveal2
Before participating, a node must meet a deposit require-
ment enforced by the on-chain contract, ensuring that eco-
nomic incentives are in place to deter malicious behavior. Once
a participant has deposited the necessary funds, the Commit-
Reveal2 sequence proceeds entirely on-chain:
1) Commit Phase:
• Each participant i locally generates a secret si from a
high-entropy source.
• Two layers of commitments are computed:
co,i = Hash(si),
cv,i = Hash(co,i).
• Each participant calls submit(cv,i) on-chain, thereby
storing the outer commitment for later verification.
2) Reveal-1 Phase:
• Participants disclose their first-layer commitment co,i
by calling submit(co,i).
• The smart contract checks Hash(co,i)
=
cv,i. A
successful match means the commitment is revealed
correctly.
• Once all {co,i} are revealed, the contract computes
Ωv = Hash(co,1 ∥co,2 ∥. . . ∥co,n).
• This intermediate value Ωv is used to calculate values
of di for all participating nodes
di = Hash(Ωv∥cv,i).
• Based on the sequence di, the order in which partic-
ipants will reveal their final secrets is decided. Nodes
are sorted in descending order of di, meaning a node
with a larger value of di must reveal its final secret
before nodes with smaller values of di.
3) Reveal-2 Phase:
• The full reveal order array is submitted; the contract
verifies that di−1 > di holds for each adjacent pair,
then saves it.
• Following the reveal order, each participant discloses
si.
• The contract confirms Hash(si) = co,i.
• The final randomness is then produced by hashing all
revealed secrets:
Ωo = Hash(s1 ∥s2 ∥. . . ∥sn).
By chaining two commit-reveal sequences, participants can-
not trivially position themselves last to manipulate the out-
come, thus reducing the risk of last-revealer attacks. The final
random value Ωo is stored on-chain, ready for consumption
by DApps or external services.
B. Off-Chain Leveraged (Hybrid) Commit-Reveal2
The hybrid model shifts most storage-related tasks off-
chain, reducing on-chain gas costs while preserving key se-
curity guaranties via cryptographic proofs.
We assume that all communication between the leader
node and participants occurs over a secure, authenticated
channel—a standard assumption commonly employed in
blockchain protocols that integrate on-chain and off-chain
communication, which is achievable with existing standard
internet protocols.
1) Preparation (Registration and Activation): While a de-
posit is required to participate in both on-chain and hybrid
protocols, the hybrid approach employs an off-chain registra-
tion and activation step with a leader node. This deposit and
registration need only be done once per participant, since the
same deposit can be reused in subsequent randomness rounds.
Specifically, each node checks the on-chain threshold and
provides the necessary deposit. It then submits its Ethereum
address, signed authentication, and network details (IP address,
port) to the leader node. After verifying the deposit and
signature, the leader node updates its local records to formally
recognize the node as active.
2) Off-Chain Commit and Reveal-1 Phases:
• Commit Off-Chain:
– Each node i locally generates si and calculates
(co,i, cv,i).
– Rather
than
individually
posting
{cv,i}
on-chain,
nodes
digitally
sign
(chainId, verContract, round, attemptId, cv,i)
under a domain-bound scheme (for example, EIP-712
typed
data
in
Ethereum).
Here,
round
denotes
the unique identifier of the randomness round, and
attemptId is a per-round counter that increments if
the round needs to be retried (e.g., due to a dispute or
timeout). The fields chainId and verContract


---

4
Commit
−→
Reveal-1
−→
Reveal-2
si ←Gen()
co,i ←H(si)
cv,i ←H(co,i)
submit(cv,i)
On-chain
submit(co,i)
Accept if cv,i = H(co,i)
Compute reveal order metric
Ωv = H(co,1∥. . . ∥co,n)
di = H(Ωv∥cv,i)
submit(si)
Accept if co,i = H(si)
and di−1 > di
Ωo = H(s1∥. . . ∥sn)
T1
T2
T3
Fig. 1. On-chain Protocol Description. H indicates a hash function.
Commit
−→
Reveal-1
−→
Reveal-2
si ←Gen(), co,i ←H(si)
cv,i ←H(co,i)
submit(cv,i, signi)
and accept if verified
Mv = M(cv,1, . . . , cv,n)
Off-chain
submit(co,i)
Accept if cv,i = H(co,i)
Compute reveal order metric
Ωv = H(co,1∥. . . ∥co,n)
di = H(Ωv∥cv,i)
submit(si)
Accept if co,i = H(si)
and di−1 > di
submit(Mv)
On-chain
submit(s1, sign1(cv,1), . . . )
Accept if verified and
Mv = M(H(H(s1)), . . . )
Ωo = H(s1∥. . . ∥sn)
T1
T2
T3
Fig. 2. Off-chain Leveraged Protocol Description. H indicates a hash function and M indicates a Merkle root derivation function.
bind
signatures
to
the
intended
blockchain
and
contract instance, preventing cross-chain or cross-
contract
replays.
The
tuple
(cv,i, signi)
is
then
transferred to the leader node.
– The leader node builds a Merkle tree (or an equiv-
alent structure) over {cv,i} and submits the resulting
MerkleRoot on-chain, thereby storing only minimal
data.
• Reveal-1 Off-Chain:
– Nodes reveal co,i off-chain to the leader node, which
verifies Hash(co,i) = cv,i.
– After confirming all {co,i}, the nodes compute
Ωv = Hash(co,1 ∥. . . ∥co,n),
di = Hash(Ωv∥cv,i).
3) Off-Chain Reveal-2 Phase:
• Secret Reveal: Participants disclose {si} off-chain in
the order derived from di. The leader node verifies
Hash(si) = co,i.
• Final
Submission
On-Chain:
After
collecting
all
valid
secrets
and
associated
signatures,
the
leader
node
sends
(si, co,i, cv,i, signi)
for
each
participant
to
the
smart
contract.
The
contract
verifies
each
signature
against
the
active
tuple
(chainId, verContract, round, attemptId),
ensuring domain separation across chains, contracts, and
rounds. It then validates each reveal and constructs
Ωo = Hash(s1 ∥s2 ∥. . . ∥sn),
storing the resulting random value on-chain once verifi-
cation is complete.
By offloading most commit and reveal processes to off-chain
channels, the hybrid approach significantly reduces on-chain
storage overhead while retaining cryptographic security guar-
anties. Essential data and final verification are still anchored
on-chain, ensuring trust and auditability. This balance between
off-chain coordination and on-chain confirmation offers a
cost-effective randomness solution. However, its robustness is
ultimately guaranteed by a comprehensive set of accountability
mechanisms, which we detail in the following section.
V. ACCOUNTABILITY AND FALLBACK MECHANISMS
While cryptographic primitives provide the foundation for
security, the robustness of a decentralized protocol in a real-
world setting is determined by its ability to handle non-


---

5
cooperative or faulty participants. The Commit-Reveal² proto-
col is designed with a core philosophy of accountability: while
it may not prevent all liveness failures, it ensures that any party
responsible for such a failure can be irrefutably identified and
penalized. This is achieved through a set of clearly defined
fallback mechanisms that transition from an efficient off-chain
process to a more deliberate, fully verifiable on-chain protocol
upon detection of a fault.
The complete flow of these accountability procedures is
illustrated in Fig. 3. The diagram depicts the protocol’s
primary operational path and the distinct exception-handling
branches triggered by either participant or leader failures. This
section details the specific failure scenarios and corresponding
resolution mechanisms shown in the flowchart, explaining
how each step enforces accountability and ensures protocol
integrity.
A. Participant Data Withholding
The first failure scenario, depicted in the upper branch of
Fig. 3, addresses a non-compliant participant who withholds
data during the off-chain coordination phase. To prevent
such behavior from stalling the protocol, the leader node is
empowered to initiate an on-chain dispute resolution process.
This escalation is triggered if a participant fails to broadcast
their required values (i.e., Cv, Co, or S) within the designated
submission windows. Depending on the phase of the failure,
the leader can invoke a specific smart contract function, such
as requestToSubmitCv() or requestToSubmits(),
to formally compel the malicious operator to submit their data
on-chain.
Once this on-chain fallback mechanism is activated, the
malicious participant must submit their data within the
onChainSubmissionPeriod. The submission is then
subjected to rigorous, multi-stage verification to confirm its
validity:
• Commitment Validity: The hash of the first-layer com-
mitment must match the second-layer commitment (Cv =
hash(Co)).
• Reveal Authenticity: The hash of the revealed secret
must match the first-layer commitment (Co = hash(S)).
• Merkle Proof Verification: The commitment must be
proven to be part of the original set committed in the
Merkle root.
• Signature Requirement: To prevent false accusations by
the leader, any value not already anchored on-chain must
be accompanied by a valid EIP-712 signature from the
respective operator.
If the participant successfully submits the required data and
passes all verifications, the protocol continues. However, fail-
ure to comply within the specified timeframe results in severe
and irreversible penalties. The non-compliant operator’s staked
deposit is immediately slashed, and the funds are redistributed
among all compliant operators and the leader node (as com-
pensation for gas costs). Concurrently, the operator is deacti-
vated from the participant set. This ensures that any deviation
is either corrected on-chain or results in the offender’s swift
and costly removal, allowing the protocol to maintain forward
progress with the reduced operator set. If the number of active
participants falls below the minimum threshold (e.g., two), the
protocol enters a halt state until more operators join.
B. Malicious or Failed Leader
The second critical failure scenario, shown in the lower
branch of Fig. 3, involves a malicious or failed leader. The
leader’s privileged position in aggregating off-chain data and
executing on-chain actions makes its reliability paramount.
The protocol holds the leader accountable for several time-
critical responsibilities:
1) Merkle Root Submission: Timely submission of the
aggregated Cv commitments’ Merkle root.
2) Dispute Initiation: Initiating on-chain disputes for non-
compliant participants.
3) Random Number Generation: Executing the final ran-
dom number generation and distribution.
Unlike participant failures detected by the leader, leader fail-
ures are detected by any participant through on-chain timeout
mechanisms. For instance, if the leader fails to submit the
Merkle root within the designated window, any participant can
invoke a function to trigger the failure condition. A particularly
insidious attack involves the leader submitting an incorrect
Merkle root. While the protocol cannot prevent this submission
upfront, it ensures eventual detection and punishment, as the
incorrect root will cause verification failures during the reveal
phase, ultimately leading to a timeout and slashing.
Upon a confirmed leader failure, the protocol imposes
immediate and severe penalties. The leader’s staked deposit
is slashed and redistributed equally among all compliant oper-
ators to compensate them for the disruption. Subsequently, the
protocol enters a HALTED state to prevent further operations
until service can be safely restored. The current recovery
model is contingent upon the original leader replenishing their
deposit and calling the resume() function. While this design
ensures the responsible party bears the cost of recovery, it is
tailored for a context with a single designated leader. A more
robust approach for a dynamic environment would involve
permanently excluding the failed leader and electing a new
one to enhance long-term system resilience. The potential
mechanisms and trade-offs for such an election process are
further explored in our discussion in Section IX.
C. Consumer Protection in a Halted State
While enforcing operator accountability is crucial, the pro-
tocol equally prioritizes protecting consumers who have paid
for randomness generation services. The HALTED state, a
necessary safeguard against a failed leader, directly impacts
these consumers. To address this, the protocol provides a
flexible refund mechanism that empowers consumers during
service disruptions.
When the protocol is in the HALTED state, a consumer with
a pending request faces a choice:
1) Wait for Resumption: Trust that the leader will recover
and call resume(), allowing their random number
request to be fulfilled as originally intended.


---

6
Normal Operation
Flow (offchain)
Back to Normal
Operation 
& Round Success
Leader Initiates On-
Chain Dispute
Participant Slashed &
Deactivated
Protocol Continues
with Reduced Set
Participants
Challenge Leader
On-Chain
Leader Slashed
ProtocOl State:
HALTED
Recovery: Leader
Calls Resume()
Recovery: New
Leader is Elected
Requester Action:
Claim Refund
Participants
Submit Data 
On-chain?
Leader Failure
Confirmed?
Trigger: Leader Inaction
Trigger: Participant Data Withhold
Yes:
Timeout
No:
Timeout
Random Number
Request
Yes: Participants Submit Data On-Chain
No: Leader Submits Data On-Chain
Fig. 3.
Fallback Mechanism Overview. The diagram illustrates the protocol’s response to participant or leader failures. The system operation is triggered
by a random number request. It outlines the transition from the normal off-chain operation to on-chain dispute resolution, culminating in either participant
slashing, a protocol halt, or successful recovery.
2) Claim Refund: Immediately reclaim their payment by
calling the refund() function if they cannot wait or
no longer trust the protocol’s ability to deliver.
To ensure secure and fair processing, the refund() function
is protected by several checks. It verifies that the request
belongs to the caller, that the round has not already been
processed, and that a refund has not already been issued
for that round. Once a refund is claimed, the request is
permanently canceled and will be skipped during protocol
resumption, preventing any possibility of double-spending.
This balanced ecosystem, which separates operator penalties
(slashed funds distributed to participants) from consumer
restitution (full refunds to consumers), ensures that consumers
retain full control over their funds and are never forced to bear
the financial consequences of operator failures.
VI. SECURITY ANALYSIS
In this section, we prove the security of the proposed
Commit−Reveal2 (CR2) based on the definitions in Section
III. Furthermore, we show that CR2 is resistant to replay
attacks.
Theorem 1. CR2 is unpredictable if the applied hash function
keccak behaves as a random oracle.
Since our design builds on the standard Commit-Reveal
paradigm, the unpredictability of CR2 is established by reduc-
tion to the security of Commit-Reveal. The following theorem
formalizes this result, with its proof provided in Appendix A.
Theorem 2. If the basic Commit-Reveal protocol is unpre-
dictable, then the Commit-Reveal2 protocol is also unpre-
dictable.
Proof. We assume for contradiction that there exists a PPT
adversary ACR2 who can break the unpredictability of the CR2
protocol with a non-negligible advantage ϵ. This means ACR2
can predict the final randomness Ωo = Hash(s1∥. . . ∥sn) with
probability Pr[ACR2 wins] = ϵ, where ϵ is non-negligible.
We will construct a simulator S that uses ACR2 to break
the unpredictability of the basic CR protocol, leading to a
contradiction. The simulator S plays a dual role: it acts as the
adversary against a challenger for the basic CR protocol (CCR)
and as the challenger for the CR2 adversary (ACR2).
Simulator Construction:
1) Commit Phase of the CR2 Game: The simulator S
begins its interaction with the CR2 adversary, ACR2.
• ACR2 chooses n −1 secrets, ri, and provides S with
the second-layer commitments: cvi = Hash(Hash(ri))
for i = 1, . . . , n −14.
• Simultaneously, the simulator S is running a basic CR
game with its challenger, (CCR). CCR provides S with a
commitment from an honest party, h = Hash(s), where
s is the honest secret.
• The simulator S uses this commitment to complete
the CR2 commit phase, providing its own commitment
to ACR2 for the honest party: cvh = Hash(h) =
Hash(Hash(s)).
2) Reveal-1 Phase of the CR2 Game: This phase is
simulated to allow ACR2 to proceed.
• ACR2 reveals the first-layer commitments to the simu-
lator: coi = Hash(ri) for i = 1, . . . , n −1.
• The simulator S reveals its first-layer commitment for
the honest party: coh = h.
• The simulator then computes the reveal order for the
CR2 game, which is a deterministic function of these
first-layer commitments.
3) Adversary’s Prediction and Final Reveal:
• The simulator’s goal is to predict the final output of
the basic CR game: R = Hash(r1∥. . . ∥rn−1∥s).
• ACR2 is trying to predict the final output of the CR2
game: Ωo = Hash(r1∥. . . ∥rn−1∥s).
• At the appropriate time, before the final secrets are
revealed, ACR2 outputs its prediction, R′, for Ωo.
• Since the final outputs of both protocols are defined
identically, S can simply forward ACR2’s prediction


---

7
R′ to its challenger, CCR, as its prediction for the basic
CR game’s output R.
Analysis: The simulator is successful in breaking the unpre-
dictability of the basic CR protocol if its prediction R′ matches
the actual output R. The information available to the simulator
allows it to perfectly simulate the CR2 game for ACR2. The
final outputs of both games are identical.
The probability that ACR2 correctly predicts the CR2 output
is ϵ, which is non-negligible by assumption. The probability
that S correctly predicts the basic CR output is therefore also
ϵ.
Thus, the simulator S breaks the unpredictability of the
basic Commit-Reveal protocol with a non-negligible advan-
tage. This contradicts our initial premise that the basic CR
protocol is unpredictable. Therefore, our initial assumption
that an adversary ACR2 exists must be false. The Commit-
Reveal2 protocol is unpredictable.
We now prove that the Commit-Reveal2 protocol is bias-
resistant if the cryptographic hash function Hash behaves as
a random oracle.
Theorem 3. The Commit-Reveal2 protocol is bias-resistant if
the applied hash function acts as a random oracle.
Proof. We assume for contradiction that a PPT adversary A
can break the bias-resistance of the Commit-Reveal2 protocol
with a non-negligible advantage. This means A can predict a
specific bit of the final randomness with a success probability
of greater than
1
2 + negl(λ). We will define a sequence of
games to show that no PPT adversary can achieve this.
We assume there are n total participants and the adversary
A controls t of them, while n −t participants are honest.
• Game0 (The Real Protocol)
– Protocol Execution: The Commit-Reveal2 protocol
runs as described. The adversary A controls t parties
and observes the on-chain commitments and off-chain
revelations of the honest parties.
– Adversary’s Task: Before the final reveal phase, the
adversary A chooses a bit position k and outputs a
prediction for the kth bit of the final randomness,
Ωo[k].
– Win Condition: The adversary wins if its prediction
for Ωo[k] is correct.
– Advantage: The adversary’s advantage in this game is
defined as Adv0 = Pr[A correctly predicts Ωo[k]]. For
bias-resistance, we assume Adv0 > 1/2 + negl(λ).
• Game1 (Ideal Hashing of Honest Secrets)
– Change: This game is identical to Game0, except that
the secrets sj of the n −t honest parties are replaced
with uniformly random, independent strings.
– Protocol Execution: The simulator runs the protocol,
providing the adversary with the commitments that
correspond to the randomly chosen honest secrets. The
simulator uses a random oracle to ”program” the hash
function, so the commitments and revelations for the
honest parties are consistent with the random secrets.
– Adversary’s Task & Win Condition: These are the
same as in Game0.
– Indistinguishability: The adversary’s view in Game0
and Game1 is computationally indistinguishable be-
cause the Hash function behaves as a random oracle.
An adversary cannot distinguish a hash of a high-
entropy secret from a hash of a uniformly random
string. Therefore, the advantage difference is negligi-
ble: Adv0 ≈Adv1.
• Game2 (Random Final Output)
– Change: This game is identical to Game1, except
for the final output. Instead of computing Ωo
=
Hash(s1∥. . . ∥sn), the simulator chooses a final output
R∗as a uniformly random string from {0, 1}m and
”programs” the random oracle to return R∗when
queried with the concatenated secrets s1∥. . . ∥sn.
– Adversary’s Task: The adversary’s goal is to predict
the kth bit of R∗.
– Win Condition: The adversary wins if its prediction
for R∗[k] is correct.
– Indistinguishability: The adversary’s view in Game1
and Game2 is also computationally indistinguishable.
If the hash function is a random oracle, its output is
indistinguishable from a truly random string. Thus, the
advantage difference between Game1 and Game2 is
negligible: Adv1 ≈Adv2.
The adversary’s advantage in Game2 is the probability of
guessing a single bit of a truly random string. This probability
is exactly 1/2, as each bit of a random string is equally likely
to be 0 or 1.
Since Adv0 ≈Adv1 and Adv1 ≈Adv2, it follows that
Adv0 ≈Adv2. This means the adversary’s advantage in
the real protocol (Game0) is negligibly close to 1/2. This
contradicts our initial assumption that Adv0 > 1/2 + negl(λ),
thereby proving that the Commit-Reveal2 protocol is bias-
resistant.
Theorem 4 (Replay Resistance). In the Commit–Reveal2
protocol (Section IV), each participant i binds its commitment
cv,i to a specific execution context by either:
• considering the fully on-chain path, each participant
submits cv,i individually; or
• considering the hybrid path, producing a digital signature
σi ←Signski(Mi) on the structured message
Mi = (chainId, verContract, round, attemptId, cv,i)
with cv,i anchored in the on-chain Merkle root of com-
mitments.
We have the following four assumptions:
A1 The signature scheme is existentially unforgeable under
chosen-message attack (EUF-CMA).
A2 The tuple (chainId, verContract, round, attemptId)
is encoded injectively inside Mi (domain separation).
A3 The Merkle hash function is collision- and second-
preimage resistant.
A4 The contract’s Seen map is persistent and respects ledger
finality.


---

8
Then for every PPT adversary A,
Pr[Areplay] ≤Aeuf-cma
Sig
(λ) + Acoll/2-pre
H
(λ) + negl(λ),
and hence the protocol is replay resistant.
Proof. A replay means the contract accepts data authorized for
context (chainId, verContract, round, attemptId) either
(i) in a different context (cross-context) or (ii) twice in the
same context (intra-context).
On-chain
path.
Acceptance
records
Seen[(addr, round, attemptId)]
←
true.
Cross-
context
replay
requires
acceptance
under
mismatched
(round′, attemptId′), which the contract rejects unless
state/finality fails (A4). Intra-context replay requires re-
acceptance of the same tuple, which Seen forbids. Thus
replay advantage is negligible.
Hybrid path. Acceptance requires (a) a valid signature σi
on Mi and (b) a valid Merkle inclusion of cv,i.
(i) Cross-context. Re-using (cv,i, σi) in a different context
amounts to verifying σi on M ′
i̸ = Mi. By A2, messages are
context-unique; success implies an EUF-CMA forgery (A1).
(ii)
Intra-context.
Reuse
within
the
same
(round, attemptId)
requires
a
second
acceptance
at
(i, round, attemptId), which Seen rejects (A4).
(iii) Commitment-set substitution. Accepting (cv,i, σi) under
a different Merkle root requires either a false inclusion proof
or changing the set without changing the root, contradicting
collision or second-preimage resistance of H (A3).
By union bound over (i)–(iii), the replay advantage is at
most
Aeuf-cma
Sig
(λ) + Acoll/2-pre
H
(λ) + negl(λ).
In the following sections, we proceed to validate the design
in practice: Section VII outlines the implementation, and
Section VIII measures the resulting gas and fallback overhead.
VII. IMPLEMENTATION
This section details the Commit-Reveal2 protocol imple-
mentation, contrasting fully on-chain and hybrid models.
It explains the chosen strategies and gas cost measure-
ment methods, while the appendix provides additional in-
formation on Merkle Root construction, EIP-712 typed data
hashing, and a link to the full source code can be ac-
cessed in the repository: https://github.com/tokamak-network/
Commit-Reveal2/tree/full-paper.
A. Merkle Root Construction
The Commit-Reveal2 protocol constructs a Merkle Root
as a complete binary tree to enable consistent and verifiable
computation. Each leaf corresponds to a participant’s cv values
and is sorted by the order of activated nodes to ensure
deterministic results. This organized structure allows the root
to be efficiently computed and used for validation in later
phases. The detailed implementation is provided in Appendix
C.
B. Signature Construction
The protocol uses EIP-712 [14] for signing and hashing
data under Ethereum’s cryptographic standards, employing a
domain separator and a defined message structure.
The domain separator encodes protocol details such as the
chainId and contract address to bind each signature to
the intended blockchain and contract. The message structure
includes round and trialNum as nonces, which together
provide uniqueness and protect against replay attacks. An EIP-
712-compliant hash merges these elements into a digest, which
is then signed with ECDSA to produce ((v, r, s)). Further
details on hash construction are provided in Appendix D.
C. Hybrid Commit-Reveal² Implementation
This subsection outlines the hybrid implementation of the
Commit-Reveal2 protocol. The hybrid approach minimizes
on-chain gas usage by delegating computationally intensive
operations to off-chain systems while maintaining integrity and
transparency through on-chain validation and random number
generation.
1) Commit Phase: In this phase, a participant submits a
Merkle Root representing their hashed commitments (cv,i) to
the smart contract. The Merkle Root is stored on-chain for later
validation. The contract ensures that only activated participants
can submit the Merkle Root, verified against their activation
order.
1
function generateRandomNumber(
2
bytes32[] calldata secrets,
3
uint8[] calldata vs,
4
bytes32[] calldata rs,
5
bytes32[] calldata ss
6
) external;
Code 1. Interface for the Generate Random Number Function
2) Reveal-2 Phase: During this phase, the secrets, along
with the related signatures are sent to the blockchain, where
the smart contract performs all necessary validations before
generating the random number. The interface for this phase is
provided in Code 1.
The implementation validates inputs and ensures fairness
through the following steps:
a) Commitment Verification.: Each co,i is computed by
hashing the secret, and each cv,i is derived by hashing the
corresponding co,i.
b) Merkle Root Validation.: The Merkle Root, submitted
in Phase 1, is reconstructed from the {cv,1, . . . , cv,n} and
compared with the stored Merkle Root. This ensures that the
revealed secrets correspond to the original commitments made
during the commitment phase.
c) Signature
Validation.:
Each
participant’s
secret
is
authenticated
using
EIP-712-compliant
signatures.
The
ecrecover
function
extracts
the
signer’s
public
key from their signature, validating that the recovered
address
is
an
activated
operator
address.
To
prevent
signature
malleability,
the
protocol
enforces
that
the
s-value
of
the
ECDSA
signature
remains
within
the
lower half of the SECP256k1 curve, using the constant


---

9
0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF5D576E73
57A4501DDFE92F46681B20A0
[15].
This
constraint
eliminates the risk of multiple valid signatures for a single
elliptic curve point.
d) Random Number Generation.: After all validations,
the revealed secrets are combined in the activation order
and hashed to compute the final random number. This ensures
fairness, unpredictability, and adherence to the protocol’s
cryptographic guarantees.
D. Fully On-Chain Commit-Reveal2 Implementation
The fully on-chain protocol operates in three distinct phases:
1) Commit Phase: Participants submit their cv,i to the smart
contract, which are stored on-chain along with their submis-
sion order. This order is later used to verify the sequence in
which participants reveal their secrets.
2) Reveal-1 Phase: Participants disclose their co,i, which
are verified against their corresponding cv,i. During this phase,
the contract pre-allocates state memory to store the co,i array
in the order of the original submissions. The first participant
incurs slightly higher gas costs due to this initialization.
3) Reveal-2 Phase: Participants reveal their si in a se-
quence determined by a hash-based random value. The first
revealer verifies and stores the reveal order, while the final
participant combines all verified secrets to compute the
random number.
VIII. COST ANALYSIS
This section quantifies the protocol’s gas costs. We first re-
port the normal-path measurements, then evaluate the overhead
of fallback (abnormal) paths under participant- and leader-
withholding. Finally, we assess the practicality and impact of
late-reveal griefing.
A. Experimental Environment
The
experiments
were
conducted
using
Foundry,
a
robust
testing
framework
for
Ethereum
development.
The configuration included enabling the optimizer with
optimization_runs
set
to
its
maximum
value
(4294967295,
equivalent
to
232 −1),
and
activating
the Intermediate Representation mode (via-ir). Tests were
executed on the Cancun EVM version with the 0.8.30
compiler, utilizing both Solidity and Yul. Gas usage was
measured
using
vm.lastCallGas().gasTotalUsed
from Foundry’s test cheats library, with the isolate flag
enabled to execute each top-level call in a separate EVM
context for precise gas accounting and state tracking.
Data availability. The measurements underlying the figures
and tables in this section are available in the public repository;
see Appendix B.
B. Normal path cost
To assess the gas efficiency of the Commit-Reveal2 imple-
mentation, a comparative analysis was performed between the
fully on-chain approach and the hybrid off-chain leveraged
model. We measured the total gas consumed for a single round
Fig. 4. Gas cost comparison between fully on-chain and hybrid models.
Fig. 5.
Abnormal-path (fallback enabled) gas usage by the number
of operators. The precise routes used in measurement for The baseline,
participant-withholding, and leader-withholding paths are listed in Appendix
E.
of the protocol to provide a clear comparison between the two
models.
Figure 4 highlights the dramatic gas cost differences be-
tween the two approaches. The fully on-chain implementation
starts at approximately 569,412 gas for two operators and ex-
ceeds 2,484,566 gas for ten operators, driven by the increasing
number of transactions and on-chain storage operations. In
contrast, the hybrid model reduces gas costs by over 80%,
starting at around 100,732 gas for two operators and scaling
to 175,569 gas for ten operators. This efficiency is achieved
by minimizing on-chain storage operations while maintaining
transparency and verifiability through cryptographic proofs.
Using recent Ethereum network data (June–August 2025,
post-Pectra upgrade, with average gas price of 2.85 Gwei and
average Ethereum price of 3,133 USD), the transaction fees
for the hybrid model can be expressed in dollars. For example,
for three operators, the total gas used is 110,065, resulting in a
fee of approximately 0.98 USD. The hybrid model’s efficient
gas consumption of only 110,065 units for three operators
highlights its cost-effectiveness, making it a practical solution
for scalable blockchain applications.


---

10
TABLE I
REPRESENTATIVE ABNORMAL-PATH COSTS (GAS). ∆IS THE INCREASE OVER THE BASELINE; RATIOS ARE SCENARIO/BASELINE.
n
Baseline
Participant
Withholding
Leader
Withholding
∆
(PW)
∆
(LW)
PW/
B
LW/
B
2
159,969
583,609
357,751
423,640
197,782
3.65×
2.24×
10
222,251
680,218
420,052
457,967
197,801
3.06×
1.89×
20
300,159
945,530
497,933
645,371
197,774
3.15×
1.66×
32
393,621
1,264,275
591,403
870,654
197,782
3.21×
1.50×
C. Abnormal Path Cost
When the protocol leaves its normal off-chain path and
enters the fallback mechanism, a fixed amount of verifica-
tion must be performed on chain even if no one ultimately
misbehaves. To make that overhead visible, we compare three
paths that capture the two principal failure classes introduced
in Section V: a baseline where everyone eventually cooperates
(with the fallback logic enabled), a case where a participant
(not a leader) withholds, and a case where the leader fails
once and then service resumes. Because each failure case
takes multiple concrete routes depending on timing and what
is already recorded on chain, our measurements use one
representative route per case. The exact call sequences used
are listed in Appendix E.
In the normal path cost comparison, the baseline does not
include fallback checks, whereas here they are enabled for all
three curves. The “baseline” used here is not the hybrid normal
path shown earlier in Figure 4. There, the Commit-Reveal2
hybrid flow was measured without fallback. Here, the fallback
machinery is enabled even when everyone cooperates: the
contract still initializes timers/flags and maintains minimal
state so it could invoke fallback if needed, and that fixed
bookkeeping costs gas each round. As a result, the baseline
rises from ≈175,569 to 222,251 gas at n=10 (+≈46.7k), and
from ≈100,732 to 159,969 at n=2 (+≈59.2k).
Figure 5 plots gas usage against the number of operators,
and Table I lists representative points. The Leader-withholding
(LW) curve closely follows the baseline with an almost con-
stant premium of about 198k gas across the measured range:
one failed attempt, a resume, and a second try add fixed work
but do not change how costs scale with the operator set.
By contrast, the Participant-Withholding (PW) curve grows
more quickly. When a participant forces the fallback, the
chain performs round-level validation once per operator: it
applies EIP-712 signature checks when a commitment has
not yet appeared on chain, verifies the globally agreed reveal
order that ensures deterministic finalization (including the
last-revealer reward), and confirms that the commitments as a
set are consistent with the previously committed Merkle root.
Because these steps are applied across the operator set, they
add an almost constant amount of gas per operator on top of
the baseline, which explains the near-linear slope observed in
the plot. The two-operator case shows an extra jump because
the set briefly dips below the minimum threshold and a short
recovery is required before progressing.
To summarize, our analysis shows that although the fallback
mechanism preserves correct randomness, it imposes addi-
tional costs and a bounded delay on other participants. Because
this shifts burden while preserving the protocol’s liveness and
correctness guarantees, we treat it as griefing and examine its
practicality and impact in the next subsection.
D. Practicality of Griefing Attack
A participant can deliberately stay silent off chain so that
the protocol must fall back to its on-chain procedure, and then
still submit within the allowed on-chain period. Because the
submission does arrive, this behavior does not trigger slashing.
Its impact is twofold: it shifts extra work to others (mainly
the leader, who must open the on-chain request and verify the
round on chain) and it slows the round by a bounded amount
determined by the protocol’s period parameters.
The measurements show that the leader’s on-chain request
scales almost perfectly linearly with the size of the operator
set. A least-squares fit over n ∈[3, 32] is
G(n) = 18,563 n + 108,808 gas,
(1)
with a coefficient of determination R2 > 0.99999. The slope
comes from work that is applied once to each operator in
the round: when a commitment has not appeared on chain it
must be accompanied by an EIP-712 signature and checked
against the activated operator address; the reveal order for the
round is validated to ensure deterministic finalization (and the
last-revealer reward); and the set of commitments is checked
against the previously committed Merkle root. The intercept
reflects fixed round overhead that is present regardless of n.
By contrast, the griefer issues a single on-chain submission.
In our implementation, once the protocol falls back on chain,
finalization—computing the random number and invoking the
consumer’s callback—runs together with the last secret sub-
mission in the fixed reveal order. If the griefer is that last sub-
mitter, this finalization work is attached to his transaction. The
finalization term itself grows only mildly with the operator set
(about 2.18k gas per operator; e.g., 125,661 at n=2, 130,021 at
n=4, 136,561 at n=7), whereas the leader’s on-chain request
remains the dominant component with ≈18.6k gas per operator
(Eq. 1). Table II lists representative values and shows how the
asymmetry widens as n increases.
Summing up, the behavior matches a classic griefing pat-
tern: no direct attacker gain, cost-shifting to others, and
bounded delay with the same final outcome. Accountability
and eventual liveness are preserved, and the responsible party
is identifiable on-chain. A simple extension could split the on-
chain request cost between the leader and the late submitter
(e.g., 50–50) without affecting asymptotic scaling. We leave
this refinement to future work.


---

11
TABLE II
LATE ON-CHAIN REVEAL (FALLBACK) CASE: LEADER VS. ATTACKER GAS
AT REPRESENTATIVE n.
n
Leader
request (gas)
Attacker
(one submit)
Leader/
Attacker ≥
3
164,517
46,821
3.51×
10
294,413
46,821
6.29×
20
480,081
46,821
10.25×
32
702,839
46,821
15.01×
IX. DISCUSSIONS
A. Enhanced Considerations for BLS Integration in Smart
Contracts
Our work demonstrates significant gas savings through off-
chain computations; however, as the number of participants
grows, the linear complexity of individual signature verifica-
tions can escalate costs. To address this, the Boneh-Lynn-
Shacham (BLS) signature scheme [16] offers a means to
aggregate and verify multiple signatures in a single operation.
Prior research suggests that BLS verification becomes cost-
effective when verifying at least 38 signatures [17]. While
this provides a useful guideline, practical adoption should
consider the specific scale and operational conditions of the
target protocol—such as typical participant counts, expected
verification frequencies, and on-chain resource constraints.
Additionally, the pairing-based computations required for BLS
incur non-negligible costs. Thus, before integrating BLS, de-
signers should weigh these overheads against the scalability
benefits and examine potential optimizations (e.g., efficient
libraries or hardware accelerations) that might mitigate the
computational load.
B. Applicability to the Commit-Reveal-Recover Scheme
While the Commit-Reveal mechanism can generate ran-
domness even under partial withholding, its liveness issues
remain structurally challenging. A well-known solution is
the Commit-Reveal-Recover scheme, which employs VDF-
based timed commitments to recover randomness as long
as a minimum threshold of honest participants exists. How-
ever, practical concerns—limited availability of VDF-specific
ASICs and potential parallelization attacks [10], [18] that
weaken VDF security—currently hinder its widespread use.
Despite these hurdles, our protocol’s straightforward hash-
based commitments can be replaced by timed commitments,
integrating seamlessly into a Commit-Reveal-Recover frame-
work. This integration would allow the protocol to maintain
robustness against withholding, mitigate delays, and deter last
revealer attacks.
C. Decentralized Leader Election for Enhanced Liveness
Upon a confirmed leader failure, the protocol slashes the
leader and enters a HALTED state. In the current recovery
model, progress depends on the original leader replenishing
the deposit and calling resume(), which creates a single
point of failure for liveness if the leader remains unresponsive.
To address this, we propose an in-protocol, low-overhead
mechanism that restores liveness without external governance
while preserving accountability and slashing as a future work.
The design remains compatible with existing Commit-Reveal2
verification paths (e.g., EIP-712 signatures and Merkle-based
checks) and uses a simple, deterministic selection rule.
After the system enters HALTED and a fixed election delay
elapses, any compliant operator may start an election round.
The remaining active operators execute a lightweight, on-chain
commit–reveal mini-round to derive election randomness Relec.
A new leader is then chosen as a deterministic function of Relec
and the candidate set (for example, arg mini Hash(Relec ∥
addri)); optionally, stake-weighted selection can be applied.
Finalization is performed by the elected leader in a single
transaction, and round identifiers/timestamps prevent duplicate
elections within the same recovery instance. Because this
procedure reuses the existing verification logic, both imple-
mentation effort and gas overhead remain modest.
If participation falls below a threshold, the election round
expires and may be retried with exponential backoff. The
mechanism coexists with consumer refunds in the HALTED
state and maintains the original accountability rules including
slashing. It introduces a one-off, on-demand cost and does not
change the asymptotic scaling of the normal or fallback paths.
A full parameter study (timeouts, thresholds, weighting) and
a detailed gas evaluation should be followed.
X. CONCLUSION
We introduced Commit–Reveal2, a layered commit–reveal
protocol that cryptographically randomizes the reveal order
and mitigates the strategic leverage of the last revealer. The
design is paired with an on-chain accountability framework
(slashing, dispute handling, and fallbacks) that targets real-
world deployments while preserving auditability. We for-
malized unpredictability and bias-resistance under standard
assumptions and released a hybrid implementation that keeps
verification on chain while offloading routine work off chain,
yielding more than 80% gas savings over a fully on-chain
baseline for small to moderate operator sets.
Empirically, the normal path maintains a low and stable gas
profile, and enabling fallbacks raises the baseline modestly
due to the bookkeeping required for accountability. Under
participant withholding, overhead grows roughly with the op-
erator set size. Occasional late on-chain submissions can shift
cost and add bounded delay without changing the outcome;
even in such cases, the protocol preserves accountability and
conditional liveness, and users are protected by a refund
mechanism while the system is paused.
Potential directions for future work include refining an in-
protocol leader replacement to reduce reliance on the original
leader for recovery, evaluating when on-chain aggregate BLS
verification becomes cost-effective at larger scales, and explor-
ing interoperability with variants that incorporate timed com-
mitments. These directions may improve conditional liveness
and cost efficiency without changing how the protocol scales
as the system grows.
ACKNOWLEDGEMENT
The authors would like to thank Aryan Soni from Tokamak
Netowrk for implementing the backend that interacted with


---

12
the smart contract and assisting with functional testing.
REFERENCES
[1] “Randao: A dao working as rng of ethereum,” March 2019, gitHub
Repository. [Online]. Available: https://github.com/randao/randao/
[2] K. Alpturer and S. M. Weinberg, “Optimal randao manipulation in
ethereum,” arXiv preprint arXiv:2409.19883, 2024.
[3] D. Boneh, J. Bonneau, B. B¨unz, and B. Fisch, “Verifiable delay
functions,” in Annual international cryptology conference.
Springer,
2018, pp. 757–788.
[4] K. Choi, A. Arun, N. Tyagi, and J. Bonneau, “Bicorn: An optimistically
efficient distributed randomness beacon,” in International Conference
on Financial Cryptography and Data Security.
Springer, 2023, pp.
235–251.
[5] Y. Gilad, R. Hemo, S. Micali, G. Vlachos, and N. Zeldovich, “Algorand:
Scaling byzantine agreements for cryptocurrencies,” in Proceedings of
the 26th Symposium on Operating Systems Principles, 2017, pp. 51–68.
[6] A. Kiayias, A. Russell, B. David, and R. Oliynykov, “Ouroboros: A
provably secure proof-of-stake blockchain protocol,” in Annual Interna-
tional Cryptology Conference.
Springer, 2017, pp. 357–388.
[7] E. Syta, P. Jovanovic, E. K. Kogias, N. Gailly, L. Gasser, I. Khoffi, M. J.
Fischer, and B. Ford, “Scalable bias-resistant distributed randomness,”
in 2017 IEEE Symposium on Security and Privacy (SP).
Ieee, 2017,
pp. 444–460.
[8] P. Schindler, A. Judmayer, N. Stifter, and E. Weippl, “Hydrand: Effi-
cient continuous distributed randomness,” in 2020 IEEE Symposium on
Security and Privacy (SP).
IEEE, 2020, pp. 73–89.
[9] V. Abidha, T. Barakbayeva, Z. Cai, and A. K. Goharshady, “Gas-efficient
decentralized random beacons,” in 2024 IEEE International Conference
on Blockchain and Cryptocurrency (ICBC).
IEEE, 2024, pp. 205–209.
[10] T. Barakbayeva, Z. Cai, and A. K. Goharshady, “Srng: An efficient
decentralized approach for secret random number generation,” in 2024
IEEE International Conference on Blockchain and Cryptocurrency
(ICBC).
IEEE, 2024, pp. 615–619.
[11] S. Lee, E. Gee, and J. Lee, “Implementation study of cost-effective
verification for pietrzak’s verifiable delay function in ethereum smart
contracts,” arXiv preprint arXiv:2405.06498, 2024.
[12] X. Meng, X. Sui, Z. Yang, K. Rong, W. Xu, S. Chen, Y. Yan, and
S. Duan, “Rondo: Scalable and reconfiguration-friendly randomness
beacon,” Cryptology ePrint Archive, 2024.
[13] M. Raikwar and D. Gligoroski, “Sok: Decentralized randomness beacon
protocols,” in Australasian Conference on Information Security and
Privacy.
Springer, 2022, pp. 420–446.
[14] R. Bloemen, L. Logvinov, and J. Evans, “Typed structured data hashing
and signing,” Ethereum Improvement Proposals, 2017, accessed:
2024-12-17. [Online]. Available: https://eips.ethereum.org/EIPS/eip-712
[15] V. Buterin, “Homestead hard-fork changes,” Ethereum Improvement
Proposals, 2015, accessed: 2024-12-17. [Online]. Available: https:
//eips.ethereum.org/EIPS/eip-2
[16] D. Boneh, B. Lynn, and H. Shacham, “Short signatures from the weil
pairing,” in International conference on the theory and application of
cryptology and information security.
Springer, 2001, pp. 514–532.
[17] C. Liang, “Bls signature implementation in solidity,” https://hackmd.io/
@liangcc/bls-solidity, 2022, accessed: 2024-06-17.
[18] G. Leurent, B. Mennink, K. Pietrzak, V. Rijmen, A. Biryukov, B. Bunz,
A. Canteaut, I. Dinur, Y. Dodis, O. Dunkelman et al., “Analysis of
minroot,” 2023.
APPENDIX
A. Unpredictability Proof for Commit-Reveal Protocol
Theorem 5. The Commit-Reveal protocol is unpredictable if
the cryptographic hash function behaves as a random oracle.
Proof. We prove unpredictability using the game-hopping
technique in the random oracle model. We assume, for con-
tradiction, that a probabilistic polynomial-time (PPT) adver-
sary A can predict the final randomness R of the Commit-
Reveal protocol with a non-negligible advantage. We define a
sequence of games, where the first game is the real protocol
and the last game is a purely random process. We will
show that no PPT adversary can distinguish between any two
adjacent games, which implies that the adversary’s initial non-
negligible advantage is wrong.
Let n be the number of parties, and we assume at least one
party is honest. The adversary A controls at most n−1 parties,
and one party, Ph, is honest.
• Game 0 (The Real Protocol)
– Commit Phase: For each party Pi, (i = 1, . . . , n−1),
the adversary A chooses a secret (random or not) ri
and computes ci = Hash(ri). For the honest party Ph,
a secret rh is chosen uniformly at random. The com-
mitment ch = Hash(rh) is computed. All commitments
are broadcast.
– Adversary’s Guess: Before the reveal phase, the ad-
versary A outputs a guess RA for the final randomness.
– Reveal
Phase:
All
parties
reveal
their
secrets.
The
final
randomness
is
computed
as
R
=
Hash(r1|| . . . ||rn−1||rh).
– Win Condition: The adversary wins if RA = R.
– Advantage: The adversary’s advantage in this game is
defined as Adv0 = Pr[RA = R].
• Game 1 (Random Honest Commitment)
– Change: This game is identical to Game0, except for
the honest party’s commitment. Instead of computing
ch = Hash(rh), the simulator chooses ch as a uni-
formly random string from {0, 1}m.
– Commit Phase: The adversary’s commitments ci are
computed as in Game0. For the honest party Ph, a
random rh is chosen, but the commitment ch is a
randomly chosen string.
– Reveal Phase: To maintain consistency, the simulator
uses a random oracle to ”program” the hash function.
When the hash oracle is queried with rh, it is made
to return the pre-chosen random commitment ch. The
verification step ch = Hash(rh) will pass.
– Adversary’s Guess & Win Condition: These are the
same as in Game0.
– Indistinguishability: The adversary’s view in Game0
and Game1 is computationally indistinguishable be-
cause Hash acts as a random oracle. The only dif-
ference is whether ch is a true hash of a random
value or just a random value itself. If an adversary
could distinguish between these two scenarios with
non-negligible probability, it would break the pseudo-
randomness property of the hash function. Therefore,
the advantage difference is negligible: Adv0 ≈Adv1.
• Game 2 (Random Final Output)
– Change: This game is identical to Game1, except for
the computation of the final randomness. Instead of
computing R = Hash(r1|| . . . ||rn−1||rh), the simu-
lator chooses R∗as a uniformly random string from
{0, 1}m.
– Commit and Reveal Phases: These are the same as
in Game1.
– Final
Output:
The
final
output
is
simply
R∗.
The simulator programs the random oracle to re-
turn R∗when queried with the concatenated secrets
r1|| . . . ||rn−1||rh, maintaining consistency.


---

13
– Adversary’s Guess & Win Condition: The adversary
guesses RA and wins if RA = R∗.
– Indistinguishability: The adversary’s view in Game1
and Game2 is also computationally indistinguishable
because the final output is either a hash of a random-
looking string (from Game1) or a truly random string
(from Game2). If an adversary could distinguish these,
it would again violate the random oracle model. There-
fore, the advantage difference is negligible: Adv1 ≈
Adv2.
The adversary’s advantage in Game2 is the probability of
guessing a random string R∗of length m. This probability is
2−m, which is negligible for a sufficiently large m.
Since Adv0 ≈Adv1 and Adv1 ≈Adv2, we have Adv0 ≈
Adv23. Therefore, the adversary’s advantage in the original
protocol (Game0) is negligible. This proves that the Commit-
Reveal protocol is unpredictable.
B. Code Repository
The complete source code for both the fully on-chain
and hybrid implementations of the Commit-Reveal2 protocol,
along with test scripts, utilities, and experimental configura-
tions, can be accessed in the repository: https://github.com/
tokamak-network/Commit-Reveal2/tree/full-paper.
The
gas
reports
and
consolidated
series
used
to
generate
the
manuscript’s figures and tables are included in the repository
(see the output/ folder).
C. Merkle Root Construction Code
The Merkle Root computation in the Commit-Reveal2 pro-
tocol ensures deterministic results by arranging the leaves
in the order of activated nodes. The following code snippet
demonstrates the createMerkleRoot function, which it-
eratively hashes the leaves to compute the Merkle Root:
1
function _createMerkleRoot(bytes32[] memory
leaves) internal pure returns (bytes32 r) {
2
assembly ("memory-safe") {
3
let leavesLenInBytes := shl(5, mload(
leaves))
4
let hashCountInBytes := sub(
leavesLenInBytes, 0x20) //
unchecked sub, check outside of
this function
5
let hashes := mload(0x40)
6
mstore(hashes, hashCountInBytes)
7
let hashDataPtr := add(hashes, 0x20)
8
let leafDataPtr := add(leaves, 0x20)
9
let leafPosInBytes
10
let hashPosInBytes
11
for { let i } lt(i, hashCountInBytes)
{ i := add(i, 0x20) } {
12
switch lt(leafPosInBytes,
leavesLenInBytes)
13
case 1 {
14
mstore(0x00, mload(add(
leafDataPtr,
leafPosInBytes)))
15
leafPosInBytes := add(
leafPosInBytes, 0x20)
16
}
17
default {
18
mstore(0x00, mload(add(
hashDataPtr,
hashPosInBytes)))
19
hashPosInBytes := add(
hashPosInBytes, 0x20)
20
}
21
switch lt(leafPosInBytes,
leavesLenInBytes)
22
case 1 {
23
mstore(0x20, mload(add(
leafDataPtr,
leafPosInBytes)))
24
leafPosInBytes := add(
leafPosInBytes, 0x20)
25
}
26
default {
27
mstore(0x20, mload(add(
hashDataPtr,
hashPosInBytes)))
28
hashPosInBytes := add(
hashPosInBytes, 0x20)
29
}
30
mstore(add(hashDataPtr, i),
keccak256(0x00, 0x40))
31
}
32
mstore(0x40, add(hashDataPtr,
hashCountInBytes)) // update the
free memory pointer
33
r := mload(add(hashDataPtr, sub(
hashCountInBytes, 0x20)))
34
}
35
}
Code 2. Merkle Root Construction
D. EIP-712 Typed Data Hash Construction Code
The following code illustrates the EIP-712 compliant hash
construction used for securely signing structured data in the
Commit-Reveal2 protocol:
1
bytes32 hashTypedDataV4 = keccak256(
2
abi.encodePacked(
3
hex"19_01",
4
keccak256(
5
abi.encode(
6
keccak256(
7
"EIP712Domain(string name,
string version,uint256
chainId,address
verifyingContract)"
8
),
9
keccak256(bytes("Commit Reveal2")
),
10
keccak256(bytes("1")),
11
block.chainid,
12
address(s_commitReveal2)
13
)
14
),
15
keccak256(
16
abi.encode(
17
keccak256(
18
"Message(uint256 round,
uint256 trialNum,bytes32
cv)"
19
),
20
Message({
21
round: round,
22
trialNum: trialNum,
23
cv: cv
24
})
25
)
26
)
27
)
28
);
Code 3. EIP-712 Typed Data Hash Construction


---

14
E. Measured Abnormal-Path Routes
a) Baseline
(fallback
enabled,
used
in
Fig.
5
/
Table I):
submitMerkleRoot()→generateRandom
Number().
b) Participant-withholding
route
(used):
submit
MerkleRoot() →requestToSubmitS()→failTo
SubmitS() →submitMerkleRoot()→generate
RandomNumber().
For
n=2
only:
submitMerkleRoot()→request
ToSubmitS() →failToSubmitS()→deposit
AndActivate() →resume()→submitMerkle
Root() →generateRandomNumber().
c) Leader-withholding route (used): submitMerkle
Root() →failToRequestSOrGenerateRandom
Number() →resume()→submitMerkleRoot()→
generateRandomNumber().
d) Variant
not
plotted
(treated
as
griefing
in
Section
VIII-D):
submitMerkleRoot()→request
ToSubmitS() →submitS().
