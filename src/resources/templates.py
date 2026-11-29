# Copyright (c) 2026 Oliver Kowalke
# SPDX-License-Identifier: MIT
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""
src/resources/templates.py - Blockchain template definitions.

Implements §9.4 of the implementation guide:
ModularBlockchainTemplate with four layers (execution, settlement,
data-availability, consensus).
"""

from pydantic import BaseModel, Field


class LayerDefinition(BaseModel):
    name: str
    description: str
    components: list[str]
    patterns: list[str]


class ModularBlockchainTemplate(BaseModel):
    name: str = "modular-blockchain"
    description: str = "Modular blockchain stack template (execution, settlement, DA, consensus)"
    layers: list[LayerDefinition] = Field(
        default_factory=lambda: [
            LayerDefinition(
                name="execution",
                description="Transaction execution and ordering",
                components=["smart-contract-runtime", "sequencer", "mempool"],
                patterns=["zk-rollup", "optimistic-rollup", "state-channel", "plasma", "validium"],
            ),
            LayerDefinition(
                name="settlement",
                description="Finality, verification, and cross-chain settlement",
                components=["fraud-verifier", "validity-verifier", "da-contract", "bridge-contract"],
                patterns=["optimistic-bridge", "light-client-bridge", "lock-mint-bridge", "burn-mint-bridge"],
            ),
            LayerDefinition(
                name="data-availability",
                description="Transaction data publication and retrievability",
                components=["da-layer", "blob-storage", "availability-oracle"],
                patterns=["eip4844-blob", "validium", "ipfs-storage", "arweave-permanent"],
            ),
            LayerDefinition(
                name="consensus",
                description="Validator set, staking, and fork choice",
                components=["validator-set", "staking-contract", "fork-choice"],
                patterns=["staking-rewards", "native-restaking-eigenlayer", "sidechain-validator"],
            ),
        ]
    )
    best_practices: list[str] = Field(
        default_factory=lambda: [
            "Settlement must verify execution claims before finalizing them",
            "Data availability must precede settlement — never finalize what cannot be reconstructed",
            "Keep trust assumptions explicit per layer (prover liveness, DA honesty, validator threshold)",
            "Prefer audited, battle-tested contracts at every layer boundary",
        ]
    )


RESOURCES: dict[str, BaseModel] = {
    "modular-blockchain-template": ModularBlockchainTemplate(),
}
