---
title: Censorship-Resistant Sealed-Bid Auctions on Blockchains
id: censorship-resistant-sealed-bid-auctions-on-blockchains
tags:
- reveal
created: '2026-10-24T11:11:36.292769Z'
source: https://eprint.iacr.org/2025/2127
source_domain: eprint.iacr.org
fetched_at: '2026-10-24T11:11:36.291833Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Censorship-Resistant Sealed-Bid Auctions on Blockchains
What a lovely hat
Is it made out of
tin foil
?
Paper 2025/2127
Censorship-Resistant Sealed-Bid Auctions on Blockchains
Orestis Alpos
, Common Prefix
Lioba Heimbach
, Category Labs
Kartik Nayak
, Duke University
Sarisht Wadhwa
, Duke University
Abstract
Traditional commit-and-reveal mechanisms have been used to realize sealed-bid on-chain auctions. However, these leak timing information, impose inefficient participation costs -- the inclusion fee to be paid for adding the transaction on-chain -- and also require multiple slots to execute the auction. Recent research investigates single-slot auctions; however, it requires a high threshold of honest parties.

We present a protocol that addresses these issues. Our design combines timestamp-based certificates with censorship resistance through inclusion lists. The resulting protocol satisfies four properties, the first being a strong hiding property which consists of Value Indistinguishability, Existential Obfuscation and User Obfuscation. This not only ensures that the adversary cannot differentiate between two value of bids (as the previously defined Hiding property does in Pranav et al. [MCP]), but also that the very existence of a bid and the identity of the bidder remain obfuscated. The second property is Short-Term Censorship Resistance, ensuring that, if the underlying blockchain outputs a block, then the auction would contain bids from all honest users. The third is a new property we introduce, Auction Participation Efficiency (APE), that measures how closely on-chain outcomes resemble classical auctions in terms of costs for participating users. And the fourth property is No Free Bid Withdrawal, which disallows committed bids from being withdrawn in case the bidder changes its mind.

Together, these properties yield a fair, private, and economically robust auction primitive that can be integrated into any blockchain to support secure and efficient auction execution.
Metadata
Available format(s)
PDF
Category
Cryptographic protocols
Publication info
Preprint.
Keywords
Blockchains
Auctions
Censorship Resistance
Contact author(s)
oralpos
@
gmail com
liobaheimbach cs
@
gmail com
kartik
@
cs duke edu
sarisht wadhwa
@
duke edu
History
2025-11-21: approved
2025-11-21: received
See all versions
Short URL
https://ia.cr/2025/2127
License
CC BY
BibTeX
Copy to clipboard
```
@misc{cryptoeprint:2025/2127,
      author = {Orestis Alpos and Lioba Heimbach and Kartik Nayak and Sarisht Wadhwa},
      title = {Censorship-Resistant Sealed-Bid Auctions on Blockchains},
      howpublished = {Cryptology {ePrint} Archive, Paper 2025/2127},
      year = {2025},
      url = {https://eprint.iacr.org/2025/2127}
}
```
Note: In order to protect the privacy of readers, eprint.iacr.org
    does not use cookies or embedded third party content.