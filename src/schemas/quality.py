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

# QualityMetrics Pydantic Model
# FR-17: BlockchainPipeline uses QualityMetrics for quality assessment
# IC-10: QualityMetrics type SHALL have exactly 8 properties with values in range 0-10
# ENT-1: QualityMetrics - Quality assessment metrics for blockchain evaluation

from pydantic import BaseModel, Field


class QualityMetrics(BaseModel):
    """Quality assessment metrics for blockchain evaluation.

    This model represents quality attributes used to score designs based on
    their alignment with user priorities. Used by BlockchainPipeline for
    quality-weighted scoring.

    Attributes: one score (0-10) per quality_attributes key in
    docs/pattern-schema.json: security, cost_efficiency, scalability,
    decentralization, composability, liquidity, simplicity, privacy.
    """

    # IC-10: 8 required properties with values in range 0-10
    # Each property uses Field constraints for validation: ge=0.0, le=10.0
    security: float = Field(
        ...,
        description="System security",
        ge=0.0,
        le=10.0
    )
    cost_efficiency: float = Field(
        ...,
        description="Cost efficiency (gas, proving, infra)",
        ge=0.0,
        le=10.0
    )
    scalability: float = Field(
        ...,
        description="System scalability",
        ge=0.0,
        le=10.0
    )
    decentralization: float = Field(
        ...,
        description="Decentralization / trust minimization",
        ge=0.0,
        le=10.0
    )
    composability: float = Field(
        ...,
        description="Composability with other protocols",
        ge=0.0,
        le=10.0
    )
    liquidity: float = Field(
        ...,
        description="Liquidity depth and capital efficiency",
        ge=0.0,
        le=10.0
    )
    simplicity: float = Field(
        ...,
        description="Implementation and audit simplicity",
        ge=0.0,
        le=10.0
    )
    privacy: float = Field(
        ...,
        description="Privacy guarantees",
        ge=0.0,
        le=10.0
    )
