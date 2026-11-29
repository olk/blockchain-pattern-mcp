---
title: 'OpenZeppelin''s MerkleProof Utility: A Deep Dive - Blog | Juliette Chevalier'
id: openzeppelins-merkleproof-utility-a-deep-dive-blog-juliette-chevalier
tags:
- merkle
created: '2026-10-24T10:36:15.509333Z'
source: https://www.juliet.tech/blog/merkleproof-deep-dive
source_domain: www.juliet.tech
fetched_at: '2026-10-24T10:36:15.508369Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

OpenZeppelin's MerkleProof Utility: A Deep Dive - Blog | Juliette Chevalier
OpenZeppelin's MerkleProof utility is a powerful tool for efficiently verifying that a piece of data belongs to a predefined set without storing the entire set on-chain. This is particularly useful for allowlists, airdrops, or any scenario where you need to verify membership without incurring excessive gas costs.
How MerkleProof Works
The MerkleProof utility implements functions to verify that a leaf node is part of a Merkle tree by checking its inclusion proof.
Here's the core MerkleProof implementation from OpenZeppelin:
‍
`` library MerkleProof {    /**     * @dev Returns true if a `leaf` can be proved to be a part of a Merkle tree     * defined by `root`. For this, a `proof` must be provided, containing     * sibling hashes on the branch from the leaf to the root of the tree. Each     * pair of leaves and each pair of pre-images are assumed to be sorted.     */    function verify(        bytes32[] memory proof,        bytes32 root,        bytes32 leaf    ) internal pure returns (bool) {        return processProof(proof, leaf) == root;    }    /**     * @dev Returns the rebuilt hash obtained by traversing a Merkle tree up     * from `leaf` using `proof`. A `proof` is valid if and only if the rebuilt     * hash matches the root of the tree. When processing the proof, the pairs     * of leafs & nodes are assumed to be sorted.     */    function processProof(bytes32[] memory proof, bytes32 leaf) internal pure returns (bytes32) {        bytes32 computedHash = leaf;        for (uint256 i = 0; i < proof.length; i++) {            bytes32 proofElement = proof[i];            if (computedHash <= proofElement) {                // Hash(current computed hash + current element of the proof)                computedHash = keccak256(abi.encodePacked(computedHash, proofElement));            } else {                // Hash(current element of the proof + current computed hash)                computedHash = keccak256(abi.encodePacked(proofElement, computedHash));            }        }        return computedHash;    }} ``
Creating an NFT Allowlist with MerkleProof
Let's implement an NFT allowlist using Merkle trees in a step-by-step process:
Step 1: Generate the Merkle Tree Off-chain
First, you'll need to generate the Merkle tree off-chain.
Here's how you'd do it using JavaScript with the
`keccak256`
and
`merkletreejs`
libraries:
`` const { MerkleTree } = require('merkletreejs');const keccak256 = require('keccak256');const { ethers } = require('ethers');// Sample allowlist of addressesconst allowlist = [  '0x1234567890123456789012345678901234567890',  '0xabcdefabcdefabcdefabcdefabcdefabcdefabcd',  '0x9876543210987654321098765432109876543210',  // Add more addresses as needed];// Hash each address to get the leaf nodesconst leaves = allowlist.map(address =>   // We hash address + position to prevent "second preimage attacks"  keccak256(ethers.utils.solidityPack(['address'], [address])));// Create the Merkle treeconst merkleTree = new MerkleTree(leaves, keccak256, { sortPairs: true });// Get the Merkle root - this is what you'll store in your smart contractconst merkleRoot = merkleTree.getHexRoot();console.log('Merkle Root:', merkleRoot);// For each address, generate its proof// Store these proofs in a database or distribute them to usersallowlist.forEach((address) => {  const leaf = keccak256(ethers.utils.solidityPack(['address'], [address]));  const proof = merkleTree.getHexProof(leaf);  console.log(`Address: ${address}, Proof: ${JSON.stringify(proof)}`);}); ``
Step 2: Implement the Allowlist in Your NFT Contract
Now, let's create the NFT contract in Solidity with the Merkle-based allowlist:
`// SPDX-License-Identifier: MITpragma solidity ^0.8.9;import "@openzeppelin/contracts/token/ERC721/ERC721.sol";import "@openzeppelin/contracts/access/Ownable.sol";import "@openzeppelin/contracts/utils/cryptography/MerkleProof.sol";contract AllowlistNFT is ERC721, Ownable {    // Merkle root of the allowlist    bytes32 public merkleRoot;        // Price for allowlist mint    uint256 public allowlistPrice = 0.05 ether;        // Price for public mint    uint256 public publicPrice = 0.08 ether;        // Track which addresses have already claimed their allowlist mint    mapping(address => bool) public allowlistClaimed;        // Total supply cap    uint256 public immutable MAX_SUPPLY = 10000;        // Current token ID (starts at 0)    uint256 private _currentTokenId;        // Sale state    enum SaleState { Inactive, Allowlist, Public }    SaleState public saleState = SaleState.Inactive;        constructor(bytes32 _merkleRoot) ERC721("AllowlistNFT", "ALNFT") Ownable(msg.sender) {        merkleRoot = _merkleRoot;    }        // Update the merkle root (in case you need to update the allowlist)    function setMerkleRoot(bytes32 _merkleRoot) external onlyOwner {        merkleRoot = _merkleRoot;    }        // Set the sale state    function setSaleState(SaleState _saleState) external onlyOwner {        saleState = _saleState;    }        // Allowlist mint function    function allowlistMint(bytes32[] calldata merkleProof) external payable {        // Check if allowlist sale is active        require(saleState == SaleState.Allowlist, "Allowlist sale not active");                // Check if this address has already claimed        require(!allowlistClaimed[msg.sender], "Allowlist mint already claimed");                // Verify the merkle proof        bytes32 leaf = keccak256(abi.encodePacked(msg.sender));        require(MerkleProof.verify(merkleProof, merkleRoot, leaf), "Invalid proof");                // Check payment        require(msg.value >= allowlistPrice, "Insufficient payment");                // Mark as claimed        allowlistClaimed[msg.sender] = true;                // Mint the NFT        _safeMint(msg.sender, _currentTokenId);        _currentTokenId++;    }        // Public mint function    function publicMint() external payable {        // Check if public sale is active        require(saleState == SaleState.Public, "Public sale not active");                // Check payment        require(msg.value >= publicPrice, "Insufficient payment");                // Check max supply        require(_currentTokenId < MAX_SUPPLY, "Max supply reached");                // Mint the NFT        _safeMint(msg.sender, _currentTokenId);        _currentTokenId++;    }        // Withdraw contract balance    function withdraw() external onlyOwner {        (bool success, ) = owner().call{value: address(this).balance}("");        require(success, "Withdrawal failed");    }}`
Step 3: Deploy and Use the Contract
Deploy the contract with the Merkle root generated in Step 1
Distribute the Merkle proofs to the allowlisted addresses
When users want to mint, they call
`allowlistMint`
with their proof
Step 4: Front-end Integration
Here's how users would interact with this contract from a front-end:
‍
`// Front-end code to mint using the allowlistasync function allowlistMint(merkleProof) {  // Connect to the contract  const contract = new ethers.Contract(contractAddress, contractABI, signer);    // Call the allowlistMint function with the provided proof  const tx = await contract.allowlistMint(merkleProof, {    value: ethers.utils.parseEther("0.05")  });    // Wait for transaction confirmation  await tx.wait();  console.log("Successfully minted from allowlist!");}// When the mint button is clicked:mintButton.addEventListener('click', async () => {  // The user's proof would typically be fetched from your API or database  // based on their connected wallet address  const userProof = await fetchMerkleProofForUser(userAddress);    if (userProof) {    await allowlistMint(userProof);  } else {    alert("Your address is not on the allowlist or proof couldn't be retrieved.");  }});`
‍
Advanced Use Cases
1. Multi-tier Allowlist
You can create different tiers with different prices or allocation amounts:
`// Store the leaf data with additional informationfunction allowlistMint(bytes32[] calldata merkleProof, uint8 tier, uint256 maxMintAmount) external payable {    // Create the leaf with address, tier, and maxMintAmount    bytes32 leaf = keccak256(abi.encodePacked(msg.sender, tier, maxMintAmount));        require(MerkleProof.verify(merkleProof, merkleRoot, leaf), "Invalid proof");        // Implement tier-specific logic    if (tier == 1) {        require(msg.value >= tier1Price * maxMintAmount, "Insufficient payment");    } else if (tier == 2) {        require(msg.value >= tier2Price * maxMintAmount, "Insufficient payment");    }        // Continue with minting logic}`
‍
2. Allowlist with Different Mint Limits
Encode the maximum allowed mint count for each address:
‍
`// Track per-address mint countsmapping(address => uint256) public mintCount;function allowlistMint(bytes32[] calldata merkleProof, uint256 maxAllowedMints, uint256 quantity) external payable {    // Verify the address is on the allowlist with the specified max amount    bytes32 leaf = keccak256(abi.encodePacked(msg.sender, maxAllowedMints));    require(MerkleProof.verify(merkleProof, merkleRoot, leaf), "Invalid proof");        // Check if the user has remaining mints    require(mintCount[msg.sender] + quantity <= maxAllowedMints, "Exceeds allowlist allocation");        // Update the mint count    mintCount[msg.sender] += quantity;        // Mint logic}`
‍
Benefits of Using MerkleProof for Allowlists
Gas Efficiency
: Store just one Merkle root hash on-chain instead of thousands of addresses
Flexibility
: Easily update the allowlist by changing the Merkle root
Security
: Cryptographically secure verification of allowlist membership
Privacy
: The full list doesn't need to be public (though it's not hidden either)
Extensibility
: Can include additional data like tier information or allocation amounts
Potential Challenges
Off-chain Infrastructure
: You need to generate and store the Merkle proofs
User Experience
: Users need to provide their proof when minting
Complexity
: More complex than a simple address → bool mapping
By using OpenZeppelin's MerkleProof utility, you can create gas-efficient allowlists that scale to thousands or even millions of addresses without prohibitive on-chain storage costs.
More Articles
From ABI to API: Smart Contract Interactions for JS Engineers
Deep dive into the differences between ABIs and APIs, tailored to JavaScript devs
3.30.25
<blockchain />
How to upgrade a smart contract?
OpenZeppelin's Proxy Patterns: A Comprehensive Guide
3.19.25
<blockchain />
My Writing Checklist
Inspired by David Perell's Write of Passage, here's a checklist to make sure our writing pops!
12.3.24
<personal />
The Crypto DevRel Trap
Why More Developers in Your Ecosystem Doesn't Translate Into More Adoption
11.27.24
<developer-relations />
Best reads and jams from my 30s
Best books and music I heard during my 30s
11.12.24
<internet />
How To Fix the Global Migration System
the global migration is broken - strategically kept confusing, expensive, lengthy, inaccessible, and complex for most of the world. I have decided I’m going to fix it.
8.11.24
<software />
The End of Tokens
Tokens have baggage. We're better off calling them digital objects.
8.11.24
<blockchain />
How to make an NFT collection: A Primer
The NFT industry surpassed $41 billion in market size in 2021, with $10-20 million being transacted every week. Here’s everything you need to know when building an NFT collection.
8.11.24
<blockchain />
Blockchain 101
Blockchain, cryptocurrencies, smart contracts, NFTs, and DAOs, we dive into every key concepts in blockchain.
8.11.24
<blockchain />
Ode to Code
A flirty love letter to software engineering
8.11.24
<software />
My 12 favorite problems
Picking my poison
8.11.24
<personal />
How to Hire a Software Engineer (if you’re not technical)
Depending on your budget, product stage, and specific requirements, you may want to go with a freelancer, a dev shop, or hire in-house. Let's dig into each.
8.11.24
<software />
Utopia, they said
The pandemic hits. What comes ahead is my brain’s utopia of the future - a research-based visualization of where we could end up if we play our cards smartly.
8.11.24
<personal />
The Education Race
How can we provide personalized education at scale, that adapts to the fast-changing state of the world, and still entertains up-to-date, engaging insights to their students?
8.11.24
<education />
The rise of cyber cities
Cyber cities are rising and we’re residents to a few, whether we are aware of it or not. Here's how we take advantage of it.
8.11.24
<internet />
What exactly do Software Engineers do?
The truth behind the magicians powering the internet
8.11.24
<software />
10 Steps to Writing Clean code
Writing clean code is like writing poetry that is easily understood, clearly written, and concise.
8.11.24
<software />
Learning to code
His animation was picked up by Adult Swim after a “chuck it” kind of email – now Paul tells all about the production process.
3.27.24
<personal />
From government to startups: what could go wrong?
Anyone can learn to code as much as anyone can learn to solve problems with the right tools. It's not math or science that solves a bug, it's research, persistence, and a lot of trial and error.
3.27.24
<personal />
Git merge, git rebase, and crawling out of the git hole
I've crawled enough times out of the git hole so you don't have to. Here's how it works.
3.27.24
<software />
Best Firefox Plugins for Devs
Engineering my Firefox browser with plugins.
3.27.24
<software />