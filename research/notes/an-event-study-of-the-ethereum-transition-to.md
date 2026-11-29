---
title: An Event Study of the Ethereum Transition to
id: an-event-study-of-the-ethereum-transition-to
tags:
- green-blockchain
created: '2026-10-24T10:22:23.874689Z'
source: https://arxiv.org/abs/2210.13655
source_domain: arxiv.org
fetched_at: '2026-10-24T10:22:23.873792Z'
fetch_provider: builtin
status: draft
type: note
tier: institutional
content_type: paper
deprecated: false
raw_file: raw/an-event-study-of-the-ethereum-transition-to.pdf
doi: arXiv:2210.13655
---

An Event Study of the Ethereum Transition to
Proof-of-Stake
Elie Kapengut1 and Bruce Mizrach2
1Rutgers University, New Brunswick, NJ USA
2Department of Economics, Rutgers University, New Brunswick, NJ USA
First Draft: October 13, 2022
Revised: February 25, 2023
Abstract
On September 15, 2022, the Ethereum network adopted a proof-of-stake (PoS) consen-
sus mechanism. We study the impact on the network and competing platforms in a
two month event window around the Beacon chain merge. We ﬁnd that the transition
to PoS has reduced energy consumption by 99.98%. Miners have not transformed into
validators, and total block reward income (in USD) has fallen by 97%, though transac-
tion fees (in ETH) for Ether have increased nearly 10%. The Herﬁndahl index for the
top 10 is 1,009; the network is 19% less concentrated after the merge. Ethereum supply
growth has been deﬂationary since the merge. The time between consecutive blocks is
now steady at 12 seconds and transactions per day are up 7.0%. On Polygon, Matic
fees rose but token fees fell. Polygon also slows, processing 3.3% fewer transactions per
day. Solana’s fees fall by $0.0003, and transactions per day are down 48%. Stablecoin
transfer volumes fall on Ethereum and Polygon, but rise on Solana.
Keywords: Ethereum; proof-of-stake; merge; cryptocurrency.
JEL Codes: G12; G23.
∗Correspondence: Department of Economics, Rutgers University, 75 Hamilton Street, New Brunswick,
NJ 08901 USA. email: mizrach@econ.rutgers.edu, (908) 913-0253 (voice) and (425) 795-9942 (fax).
arXiv:2210.13655v2  [q-fin.TR]  28 Feb 2023


---

1
Introduction
The Ethereum blockchain began operation on July 30, 2015. For more than seven years,
the chain was secured by a proof-of-work (PoW) protocol. This entailed large clusters of
specialized computers, known as mining networks, competing with one another to ﬁnd a
random number called the nonce. The ﬁrst miner to show that the hash of the nonce was
below the network’s diﬃculty level would be allowed to add the new block to the chain. The
miner would receive a block reward and collect gas fees for the transactions included in the
block. As the network diﬃculty increased, the energy resources consumed by the miners
grew ever larger.
Figure 1: Electricity Consumption of the Ethereum Network
Note:
The data are collected by Digiconomist, https://digiconomist.net/ethereum-energy-con
sumption
On August 13, 2022, the electricity consumption of the network, using the methodology
of de Vries (2018), reached a peak, annualized at 93.975 Terra Watt Hours per year.1 For
context, this exceeds the usage by the Phillipines.2
Vitalik Buterin, founder of the network, had advocated for a transition to proof-of-stake
(PoS) as early as 2016.3
This validation method requires stakers to verify new transac-
tions. Instead of searching randomly for the nonce, stakers place their Ethereum holdings
into a smart contract as collateral. If stakers fail to fulﬁll their validation responsibilities–
accidentally or maliciously–they can be punished by losing their staked coins. Stakers for
1An alternative, more conservative methodology is used by Krause and Tolaymat (2018).
2https://en.wikipedia.org/wiki/List of countries by electricity consumption
3https://medium.com/@VitalikButerin/a-proof-of-stake-design-philosophy-506585978d51
1


---

any given block are chosen via a pseudo-random algorithm known as RANDAO.4 Edgington
(2022) provides a more comprehensive discussion about RANDAO, and Park et al. (2020)
contains details on Ethereum’s implementation of PoS.
Since PoS forgoes the energy-intensive problem solving characteristic of proof-of-work,
the Ethereum transition to PoS has cut the electricity usage of the network to 0.015 Terra
Watts, a 99.98% decrease, as seen in Figure 1.
Figure 2: Ethereum Blockchain Pre and Post Merge
Note:
Nonce and diﬃculty, which were critical to proof-of-work, are now empty since they
are not part of proof-of-stake. The miner column is now populated by the fee recipient–the
validator. The data are from the Ethereum Mainnet which we obtain from Kaggle.
The last block mined under PoW5 was 15537393 by F2 Pool Old at 6:42:42 AM GMT on
September 15, 2022. It included only one ERC-721 (NFT) transaction. The ﬁrst PoS block6
15537394 was a normal sized block7 with 80 transactions, but it included a 45 Ether (ETH)
priority fee (tip) We will drop the transition day, September 15, in most of our analysis,
analyzing one month event windows around that date.
2
Data and Methods
This paper will examine the composition of the validator pool, block fees and rewards, and
the network speed, on the Ethereum network. Our data sources are the Ethereum blockchain
which we obtain from Kaggle.8 Data from the pre-merge Beacon Chain is from Bitquery.9
We will also compare Ethereum to Polygon and Solana on fees, speed and transfer volumes.
The Polygon data are from Quicknode,10 and the Solana data are from its’ command line
interface.11
4https://www.randao.org/whitepaper/Randao v0.85 en.pdf
5https://etherscan.io/block/15537393
6The block was in slot 4700013, epoch 146875. A slot is a time period of 12 seconds in which a validator
can propose a block. There are 32 slots in one epoch.
7https://etherscan.io/block/15537394
8https://www.kaggle.com/datasets/bigquery/ethereum-blockchain
9https://explorer.bitquery.io/eth2
10https://www.quicknode.com/core-api
11https://docs.solana.com/cli
2


---

3
Validators
Prior to the merge, blocks were added by the miners. For the period August 14 to September
14, 2022, we computed the number of blocks and associated transactions that each miner
completed. The top 10 miners, by blocks completed, are in Table 1. The Herﬁndahl index
for the top ten is 1,245. Ethermine has the largest market share at 28.6%.
Table 1: Most Active Miners Leading into the Merge
Miner address
Blocks formed
No. Trans.
Miner names
0xea674fdde714fd979de3edf0f56aa9716b898ec8
56,960
11,437,974
Ethermine
0x829bd824b016326a401d083b33d092293333a830
29,304
5,231,405
F2Pool
0x1ad91ee08f21be3de0ba2ba6918e714da6b45836
20,436
2,967,793
Hiveon
0x00192fb10df37c9fb26829eb2cc623cd1bf599e8
14,452
2,253,984
2Miners
0x7f101fe45e6649a6fb8f3f8b43ed03d353f2b90c
9,859
1,397,143
Flexpool
0x2daa35962a6d43eb54c48367b33d0b379c930e5e
7,004
1,086,420
Poolin 2
0x52bc44d5378309ee2abf1539bf71de1b7d7be3b5
5,419
1,035,186
Nanopool
0x3ecef08d0e2dad803847e052249bb4f8bﬀ2d5bb
4,432
816,551
Mining Pool Hub
0xb7e390864a90b7b923c9f9310c6f98aafe43f707
4,390
777,536
Unknown1
0xcd458d7f11023556cc9058f729831a038cb8df9c
3,803
628,777
Poolin 4
Note:
The totals are for Ethereum network blocks for the month preceding the merge, August 14 to
September 14, 2022.
Blocks are now secured by validators, participants in the Ethereum 2.0 consensus algo-
rithm who have placed at least 32 ETH into the deposit contract12 shown in Figure 3. A
committee of at least 128 validators, selected by RANDAO, are chosen to add a block for
any given slot. One participant, called the block proposer, forms the block, a process that
entails selecting and verifying a set of transactions has no failures or errors. The block then
needs to be conﬁrmed by the remaining validators, called attesters, who check and give their
vote of conﬁdence to the block. Finality is achieved at the checkpoint block, the ﬁrst block
in the next epoch, with support from 2/3 of the staked ETH.13
The randomness of selection means that validators must have an active system nearly
24/7; they can have some or all of their stake burned 14 and be removed (slashed) from the
set of validators, for failing to complete an assigned task. As of November 1, 2022, 217
validators have been slashed,15 24 since the merge.
12https://etherscan.io/address/0x00000000219ab540356cBB839Cbe05303d7705Fa
13https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/finality
14A term used to describe ETH that is cut loose from the network and is thus unacessible to any user.
15https://beaconcha.in/validators/slashings
3


---

Figure 3: Eth 2.0 Deposit Contract
Note:
The ﬁgure provides information about the Ethereum 2.0 Deposit Contract, created by
the Beacon Contract Creator on October 14, 2020. The image is from Etherscan.
Figure 4: Cumulative Stake in the Ether Deposit Contract
Note:
The data are from Bitquery which samples the Beacon Chain. Deposits to the Beacon
Chain staking contract began in November 2020. Heading into the merge the total supply in the
deposit contract exceeded 13.2 million Ether, and the number of validators was over 400,000.
In order to incentivize ETH holders to stake in the network, validators are compensated
in two ways. The block proposer claims the gas fees, net of burning. Validators also receive
rewards for attesting to and ﬁnalizing blocks.16 This reward is a function of the total network
stake, with the return inversely proportional to the square root of the number of validators.
Pintail (2021) provides estimates of the returns to staking Ethereum on the Beacon Chain
which draws on the Ethereum 2.0 annotated speciﬁcation of Edgington (2022). With 401,084
16https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/
4


---

validators on the merge day, this model estimates a return of 1.49 ETH over the year, an
annualized yield of 4.64%. If the number of validators were to double, the return would fall
to 1.05 ETH or just 3.28%.
We computed the number of blocks and transactions that each validator proposed from
September 16 to October 16, 2022. The top 10 validators by blocks completed can be seen in
Table 2. The Herﬁndahl index for the top 10 is 1,009; the network is 19% less concentrated
after the merge.
Table 2: Most Active Block Proposers Since the Merge
Fee receiver address
Blocks vldtd.
No. Trans.
Validator name
0xdafea492d9c6733ae3d56b7ed1adb60692c98bc5
45,688
8,809,237
Flashbots
0x388c818ca8b9251b393131c08a736a67ccb19297
36,753
5,536,598
Lido Execution Layer
0x4675c7e5baafbﬀbca748158becba61ef3b0a263
32,827
4,265,292
Coinbase
0xf2f5c73fa04406b1995e397b55c24ab1f3ea726c
10,891
2,176,154
bloXroute: Max Proﬁt
0xebec795c9c8bbd61ﬀc14a6662944748f299cacf
10,540
1,383,861
Contract1
0xe688b84b23f322a994a53dbf8e15fa82cdb71127
9,197
1,221,402
Address1
0x690b9a9e9aa1c9db991c7721a92d351db4fac990
7,903
1,694,011
builder0x69
0x199d5ed7f45f4ee35960cf22eade2076e95b253f
5,045
1,057,766
bloXroute: Regulated
0x6d2e03b7eﬀeae98bd302a9f836d0d6ab0002766
4,793
587,538
Address2
0xb646d87963da1fb9d192ddba775f24f33e857128
3,577
766,706
MEV Builder
Note:
The totals are for one month after the merge, September 16 to October 16, 2022.
Moreover, there is no overlap between the pre-merge miners and the post-merge valida-
tors. Miners’ comparative advantage is their computing power, but this does not give a
meaningful leg-up for PoS validation. Some miners have migrated to other networks that
are still using PoW. In fact, the reward for mining an Ethereum Classic or RVN blocks,
which still use PoW, dropped roughly 84% and 97%, respectively, within a 24-hour period
around the merge.17
The dominant validators are Flashbots, a research collective designed to mitigate the
problem of maximum extractable value (MEV), a measure of the proﬁt a network participant
can make through “their ability to arbitrarily include, exclude, or re-order transactions from
the blocks they produce.”18 In other words, since there is no formal regulation around the
order of transactions in a block, or which transactions are included in a block, validators could
choose to prioritize certain types of transactions, giving those parties systemic advantages
when trading. In the proof of stake regime, Flashbots has released MEV-Boost, an open-
source algorithm which sells blockspace to an open market of builders. On September 15,
2022, 17 epochs after the merge, MEV-Boost was activated.
BioXroute19 and MEV Builder utilize MEV-Boost.20 The four Flashbots addresses have
validated 46.6% of the blocks in the month since the merge.
17https://www.coindesk.com/business/2022/09/15/ethereum-miners-are-quickly-dying-less-than-24-ho
urs-after-the-merge/
18https://www.ﬂashbots.net/
19https://docs.bloxroute.com/apis/mev-solution/mev-relay-for-validators
20builder 0x69 utilizes two relays, Flashbots and Relayooor, https://medium.com/@builder0x69
5


---

While it may not be computationally intensive, validating requires a large capital commit-
ment, a great deal of technical knowledge, and a round-the-clock connection to the network.
There are, however, on- and oﬀ-chain methods for retail investors, who would otherwise be
locked out due to these stringent demands, to become validators. Validation pools, such as
Lido, have been a popular on-chain method of staking–in fact, as seen in Table 2, Lido is the
dominant staking pool in the market. Users pool their resources into Lido by purchasing its
staking token, stETH.21 Lido then invests the pooled assets into the staking contract, and
distributes the rewards amongst the investors.
Figure 5: Supply in the Lido Staking Token
Note:
The plot is the cumulative supply change in the Lido staking token from August 14 to
October 16, 2022.
There are also oﬀ-chain solutions for retail staking, namely through centralized exchanges.
As seen on Table 2, Coinbase is the second largest staker in part due to a service that
mirrors Lido’s on-chain pooling; Coinbase users can oﬀer any amount of ETH to be pooled
and staked in the deposit contract. Other centralized exchanges, like Binance, oﬀer similar
services; Kraken oﬀered such a service for the duration of this sample, but have since shut
down user stalking pools. Since daily issuance of new ETH to the validators is a function of
the total amount of ETH staked, tracking the dominant validators may be important insofar
as understanding the growth in ETH supply.
Validators can’t withdraw ETH from the staking contract until the Shanghai upgrade.
At the time of the Merge, it was anticipated that the upgrade would take six to eighteen
months, and it is now on pace for the lower end of that range, March 2023.22
21The hash on the Ethereum Mainnet is 0xae7ab96520de3a18e5e111b5eaab095312d7fe84.
22https://www.bloomberg.com/news/articles/2023-01-27/crypto-s-hottest-trade-risks-spurring-another-
leverage-bubble#xj4y7vzkg
6


---

4
Block Income and Creation Speed
Historically, income for miners has come from two sources: block rewards for completing a
new block on the chain and transaction fees from on-chain transfers. Since August 2021,
after the EIP-1559 upgrade,23 base fees from transfers have been burned. A miner’s block
income, prior to the merge, consisted of these three parts shown in (1):
Block Income = Block Reward + Transaction Fees - Burnt Gas
(1)
Block reward is the number of new ETH minted and given to the party responsible for
successfully adding a block to the chain; transaction fees, include the gas, both base and
priority fees, from the transactions in the block; burnt gas for each transaction is the base
fee in ETH set by the network protocol.
Since the St. Petersburg upgrade in 2019, miners received two ETH for each block they
completed.
However, the transition to PoS removed this reward altogether.
Miner and
validators’ total block income before and after the event is plotted in Figure 6.
Figure 6: Total Block Income in Ether
Note:
The data are from the Ethereum Mainnet which we obtain from Kaggle. The sample
period is August 14 to October 16, 2022.
Table 3 decomposes the decline in block income. There is a slight, statistically insigniﬁ-
cant rise in transaction fees for transfers, but it is largely oﬀset by a higher burn rate. The
loss of a block completion bonus is the main drag on block income. Validators’ total block
income is now only 3% of what miners used to earn.
23https://notes.ethereum.org/@vbuterin/eip-1559-faq
7


---

Table 3: Daily Block Income Before and After the Merge
Measure
Pre-
Post-
t-stat
p-val
Block Tx Fees (Ether)
1,675
1,889
1.41
0.1643
Block Burn Fees (Ether)
1,207
1,413
1.41
0.1648
Total Block Income (Ether)
12,462
479
-300.95
0.0000
Total Block Income (USD)
$20,732,030
$638,820
-61.52
0.0000
Note:
The totals are for the month prior to the merge, August 14 to Septem-
ber 14, 2022 and for the month after, September 16, to October 16, 2022.
The removal of the block completion reward has also greatly slowed the minting of new
ETH. Since the St. Petersburg Upgrade,24 two new ETH were minted as a reward for each
completed block; this served as the main driver of ETH supply expansion. Combined with a
smaller issuance for ommer blocks25 and validators on the Beacon Chain,26 there was about
5.5 million new ETH minted annually.27
Since the merge, the two ETH per transaction
reward on the execution layer (PoW) are no longer being produced. There is now roughly
1,600 new ETH minted each day, which is distributed to the validators in the network. The
burn rate can, in principal, exceed the issuance rate, resulting in blocks that deﬂate total
ETH supply. Finally, ETH continues to be staked, removing it from the circulating supply.
24The updates went live at block 7,280,000 on February 28, 2019: https://cointelegraph.com/news/ether
eums-constantinople-st-petersburg-upgrades-have-been-activated
25https://ethereum.org/en/glossary/ommer
26https://ethereum.org/en/upgrades/beacon-chain/
27https://ethereum.org/en/upgrades/merge/issuance/
8


---

Figure 7: Ethereum Supply
Note:
The sample is from August 14 to October 16, 2022. The data are from Coinmetrics.
These factors explain why, as we show in Figure 7, that ethereum supply has been
deﬂationary since the merge.
4.1
Transaction fees: Ether transactions
As Donmez and Karaivanov (2022) note, miners generally received only the base fee of 21,000
units of gas for ETH transfers between two wallets. The dollar price of the transaction
can vary quite widely because: (1) the ETH price of a unit of gas deviates with network
congestion and (2) the dollar price of ETH, until recently, was increasing steadily.
9


---

Figure 8: Median Fees for Ether Transactions
Note:
The sample is July 1, 2018 to September 14, 2022
The median fee in Figure 8 peaked at over $28 on May 11, 2021. Following a temporary
dip, prices remained over $10 through November 2021, but have fallen since. Going into the
merge, the median price was $0.502.
As seen in Table 4, gas price and gas used for ETH transactions have seen statistically
signiﬁcant increases since the merge. That said, given the strong decline in ETH/USD during
the event window, there has actually been a slight decrease in the dollar cost of fees, but
this change is not statistically signiﬁcant.
Table 4:
Ether Transaction Fees Before and After the
Merge
Measure
Pre-
Post-
t-stat
p-val
Gas Price (Gwei)
17.3279
22.6959
2.76
0.0070
Gas Used ·104
6.8570
7.3321
3.85
0.0002
Fees in Ether ·10−3
1.1719
1.2872
3.60
0.0005
Fees in USD
$1.9453
$1.7031
-1.62
0.0906
Note:
The averages are for the month prior to the merge,
August 14 to September 14, 2022 and for the month after,
September 16 to October 16, 2022.
10


---

4.2
Transaction fees: Ethereum tokens
By construction, ERC-20 tokens live in smart contracts, which introduce more complexity to
parse. Thus, fees have typically been higher for token transfers. As seen in Figure 9, token
fees peaked at over $61 on November 9, 2021 and medians were still above $20 through May
2021.
Figure 9: Median Fees for Ether Token Transactions
Note:
The sample is July 1, 2018 to September 14, 2022
We analyze the impact of the merge on ERC-20 transactions in Table 5.
Table 5: ERC-20 Token Transaction Fees Pre- and Post-
Merge
Measure
Pre-
Post-
t-stat
p-val
Gas Price (Gwei)
18.8273
18.3042
-0.35
0.7246
Gas Used ·105
1.1104
1.1443
1.86
0.0670
Fees in Ether ·10−3
1.9458
1.9706
0.14
0.8868
Fees in USD
$3.2387
$2.6106
-2.56
0.0131
Note:
The averages are for the month prior to the merge,
August 14 to September 14, 2022 and for the month after,
September 16 to October 16, 2022.
Gas prices are down, gas used on token transactions is up, resulting in a small increase
11


---

in fees in Ether terms. The decline in ETH/USD leads to the only statistically signiﬁcant
change, a decline in the dollar cost of transfer fees of $0.62.
4.3
Block creation speed
Prior to the merge, blocks were added when a miner group “won the race” to ﬁnd the nonce.
As a result, block creation speed would vary. Except on the rare occasions that a block
is skipped, validators produce a new block every twelve seconds. Given this faster speed,
transactions per day are up by 75,000 on average.
Table 6: Daily Average Transactions Before and After the
Merge
Measure
Pre-
Post-
t-stat
p-val
Transactions per day
1,073,508
1,148,750
5.29
0.0
Note:
The averages are for the month prior to the merge, Au-
gust 14 to September 14, 2022 and for the month after, September
16 to October 16, 2022.
Figure 10: Transactions per Day
Note:
The sample is August 14 to October 16, 2022.
In fact, as seen in Figure 11, there were only 32.5 blocks per day, on average, that were
not created exactly 12 seconds after the preceding block.
All these blocks were created
24 seconds afterwards. This consistency occurs by design: blocks are now added by chosen
12


---

validators into speciﬁc slots, each 12 seconds apart. The only reason why slots are “skipped,”
is due to a failed block creation.
Figure 11: Skipped Blocks per Day
Note:
The sample is September 16 to October 16, 2022.
Increased and more stable block formation speed could allow for more on-chain activity.
In theory, there seems to be nothing preventing an even faster rate. That said, there may be
an optimal balance between block creation speed and the number of transactions per block,
although lower latency networks, such as Solana, provide much higher transaction volumes.
5
Polygon
Polygon is a layer 2 scaling solution on the Ethereum network. While it exists alongside the
original chain, it creates a separate chain that is faster, maintaining higher transactions per
second, and lowers fees per transaction.
We analyze both Matic transactions, the utility token on Polygon, and all other tokens
in Table 7.
13


---

Table 7: Transaction Fees on Polygon Before and After
the Merge
Measure
Pre-
Post-
t-stat
p-val
Matic Fees in USD
$0.0232
$0.0242
0.28
0.78
Token Fees in USD
$0.1333
$0.1244
-0.39
0.70
Note:
The averages are for Polygon transactions in the
month before the merge, August 14 to September 14, 2022,
and the month after, September 16 to October 16, 2022. The
Polygon data are from Quicknode, https://www.quicknode.
com/core-api.
The merge’s cross network impact lowers Polygon’s Matic fees and raises token fees on
the Mainnet. Neither change is statistically signiﬁcant.
We will next analyze the network speed around the merge, as measured in Table 8.
Table 8: Network Speed Measures for Polygon
Measure
Pre-
Post-
t-stat
p-val
Transactions per day
2,821,632
2,729,498
-1.49
0.14
Note:
The averages are for Polygon transactions in the month
before the merge, August 14 to September 14, 2022, and the month
after, September 16 to October 16, 2022.
The number of transactions per day fell by about 98,000 (3%), but this change is not
statistically signiﬁcant.
6
Solana
Solana is a open source, permissionless blockchain that relies on proof-of-history.28 It has
substantially lower fees than either the Mainnet or Polygon. In Table 9, we report a small
reduction in fees, signiﬁcant at the 1% level.
Table 9: Token Transaction Fees on Solana Before and
After the Merge
Measure
Pre-
Post-
t-stat
p-val
Token Fees in USD
$0.0011
$0.0008
-3.32
0.001
Note:
The averages are for token transactions on Solana
in the month before the merge, August 14 to September 14,
2022, and the month after, September 16 to October 16, 2022.
28https://docs.solana.com/introduction
14


---

As for speed, Table 10 shows that the network, prior to the merge, processes almost 40
times as many transactions as Ethereum and 15 times as many as Polygon.
Table 10: Solana Network Speed
Measure
Pre-
Post-
t-stat
p-val
Transactions per day
42,400,730
22,127,360
-6.89
0.000
Note:
The averages are for 25,000 slot slices from each epoch in
the month before and after the merge. We gather the data from the
Solana command line interface, https://docs.solana.com/cli
Solana slows by 48% after the merge. This appears to be related to issues to network
outages on Solana.29 Despite this, Solana remains 19 times faster than Ethereum and eight
times faster than Polygon.
7
Transfer Volumes
We analyze transfer volume on Ethereum, Polygon, and Solana in two major stablecoins,
USD Coin and Tether. We choose these tokens because they are issued natively on the three
platforms,30 are traded actively, and have a stable value. Ethereum dominates the other
two platforms prior to the merge with 89% of the transfer volume in USDC and 76% of the
volume in USDT.
Table 11: USDC Transfer Volume
USD Coin ADV bn.
Pre
Post
t-stat
p-val
Ethereum
13.81
11.02
-1.75
0.09
Polygon
0.63
0.47
-1.88
0.07
Solana
1.00
1.53
1.65
0.12
Note:
The averages are for one month samples before
and after the merge.
Solana’s USDC volume rises more than 500 million per day, and it regains market share
after the merge, rising from 6% to 11%.
29Coin Telegraph, August 13, 2022, https://cointelegraph.com/news/ominous-solana-technicals-hint-at
-sol-price-crashing-35-by-september
30USD Coin: https://www.circle.com/en/usdc-multichain/; Tether: https://tether.to/en/transparency/
15


---

Table 12: USDT Transfer Volume
Tether ADV bn.
Pre
Post
t-stat
p-val
Ethereum
2.97
2.75
-0.97
0.34
Polygon
0.16
0.14
-1.21
0.23
Solana
0.80
1.08
1.52
0.14
Note:
The averages are for one month samples
before and after the merge.
Solana’s USDT volume average is again the only to rise after the merge. The transfer
volume increase of 280 million per day raises its’ market share to 27% after the merge.
8
Conclusion
The main social beneﬁt from the merge has been the massive decrease in the amount of
energy used by the network; continuation of proof-of-work was likely unsustainable.
Surprisingly though, transaction fees in Ether for both Ether-only and ERC-20 transac-
tions have risen since the merge. We summarize our ﬁndings in Table 13. Declining prices
for the utility tokens lower network fees in USD, except for Matic transactions on Polygon.
Table 13: Fees in USD on Ethereum, Polygon and
Solana
Pre-
Post-
Ether Transactions
$1.9453
$1.7031
Ethereum Tokens
$3.2387
$2.6106
Polygon Matic Transactions
$0.0232
$0.0242
Polygon Tokens
$0.1333
$0.1244
Solana Tokens
$0.0011
$0.0008
Note:
The averages are for one month samples be-
fore and after the merge.
As summarized in Table 14, the speed of activity rose slightly on Ethereum and fell
slightly on Polygon. Solana has slowed by almost 50% which may be attributable to major
network outages on September 30 and October 1, 2022.31
31https://status.solana.com/uptime?page=2
16


---

Table 14:
Speed on Ethereum, Polygon and
Solana
Transactions per day
Pre-
Post-
Ethereum
1,073,508
1,148,750
Polygon
2,821,632
2,729,498
Solana
42,400,730
22,127,360
Note:
The event window is the same as in Table
13.
The transition from proof-of-work to proof-of-stake has also reshaped the entire Ethereum
landscape. The composition of block creators has entirely changed; there is not one miner
from the PoW regime that is now proposing or attesting to blocks as a validator under the
PoS regime. While gas transaction fees for network participants have grown since the merge,
so has the amount of ETH burned. Block rewards were many times larger than the daily
variable sum, distributed to the validators. Because of the loss of block rewards, increased
burn rates, and more staked Ether, the total circulating supply is now deﬂationary.
There are many open questions remaining. What will be the long run return to staking?
Two ongoing factors are: when will validators ﬁnally be able to withdraw stalked ETH;32
216 validators have already been slashed for improper actions as validators;33 how attractive
will this investment be in the long run?
Will decentralized staking systems like Lido dominate centralized exchanges like Coin-
base? Will Ethereum gas fees eventually fall given the reduction in energy needed to secure
the network? Will other proof-of-work networks look to transition to proof-of-stake or other
less energy intensive models of block formation? Finally, will sharding, which eﬀectively
makes individual nodes into their separate blockchains,34 enable Ethereum to achieve laten-
cies and fees similar to Solana?
Lastly, major policy questions are still unresolved in the digital asset space. Speciﬁcally,
Chairman Gensler of the SEC has suggested that staking may qualify certain blockchains as
securities, as per the Howey Test,35 though Ethereum is currently classiﬁed as a commodity
by the Commodity Futures Trading Commission (CFTC).36 Kraken has recently discontinued
its Staking-As-A-Service program as part of a $30 million settlement with the SEC.37 Gensler
has made it clear38 that centralized exchanges are not “qualiﬁed custodians,” so this action
32https://www.bloomberg.com/news/articles/2022-09-14/-illiquidity-risk-is-a-side-eﬀect-of-ethereum-c
rypto-upgrade
33https://www.blocknative.com/blog/an-ethereum-stakers-guide-to-slashing-other-penalties
34https://ethereum.org/en/upgrades/sharding/. It is projected to arrive sometime in 2023.
35Paul Kiernan and Vicky Ge Huang, Ether’s New ‘Staking’ Model Could Draw SEC Attention. Wall
Street Journal, September 16, 2022.
36The CFTC asserts this in their ﬁling again Sam Bankman-Fried: ”A digital asset is anything that can be
stored and transmitted electronically and has associated ownership or use rights. Digital assets ... function
as mediums of exchange, units of account, and/or stores of value. Certain digital assets are “commodities,”
including...ether (ETH)... as deﬁned under Section 1a(9) of the Act, 7 U.S.C. § 1a(9).
37https://www.sec.gov/news/press-release/2023-25
38https://www.sec.gov/news/statement/gensler-statement-custody-021523
17


---

against Kraken could potentially be applied more broadly. If the custodial rules were also
applied to on-chain assets like Lido, nearly 50% of staked Ether could be impacted.
18


---

References
de Vries, A. (2018). Bitcoin’s Growing Energy Problem. Joule, 2, 801–805.
Donmez, A., & Karaivanov, A. (2022). Transaction Fee Economics in the Ethereum Blockchain.
Economic Inquiry, 60, 265–92.
Edgington, B. (2022). Upgrading Ethereum. https://eth2book.info/altair/
Krause, M. J., & Tolaymat, T. (2018). Quantiﬁcation of Energy and Carbon Costs for Mining
Cryptocurrencies. Nature Sustainability, 1, 711–718.
Park, D., Zhang, Y., & Rosu, G. (2020). End-to-End Formal Veriﬁcation of Ethereum 2.0
Deposit Smart Contract (S. Lahiri & C. Wang, Eds.). Springer.
Pintail. (2021). Beacon Chain Validator Rewards. https://pintail.xyz/posts/beacon-chain-
validator-rewards/
19
