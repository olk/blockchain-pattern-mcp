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

# Tests for QualityMetrics schema
# Validates: FR-17, IC-10
# Test scenarios: SCEN-3

import pytest
from pydantic import ValidationError

from src.schemas.quality import QualityMetrics


class TestQualityMetrics:
    """Test suite for QualityMetrics Pydantic model.

    Validates requirements:
    - FR-17: BlockchainPipeline uses QualityMetrics
    - IC-10: 8 required properties with values in range 0-10

    Test scenarios:
    - SCEN-3: QualityMetrics validates 8 required properties
    """

    # SCEN-3: QualityMetrics validates 8 required properties
    def test_quality_metrics_8_required_properties(self):
        """SCEN-3: QualityMetrics validates 8 required properties.

        Verifies IC-10: QualityMetrics has all 8 required properties.
        Creates QualityMetrics with all 8 required properties.
        """
        # IC-10: 8 required properties - security, cost_efficiency, scalability,
        # decentralization, composability, liquidity, simplicity, privacy
        qm = QualityMetrics(
            security=8.5,
            cost_efficiency=8.0,
            scalability=7.5,
            decentralization=9.0,
            composability=7.0,
            liquidity=6.5,
            simplicity=6.0,
            privacy=7.0
        )

        assert qm.security == 8.5
        assert qm.cost_efficiency == 8.0
        assert qm.scalability == 7.5
        assert qm.decentralization == 9.0
        assert qm.composability == 7.0
        assert qm.liquidity == 6.5
        assert qm.simplicity == 6.0
        assert qm.privacy == 7.0

    def test_quality_metrics_missing_required_property_raises_error(self):
        """SCEN-3: Missing required property should raise ValidationError.

        Verifies IC-10: All 8 required properties are mandatory.
        """
        with pytest.raises(ValidationError) as exc_info:
            QualityMetrics(
                security=8.0,
                # Missing the other 7 properties
            )

        errors = exc_info.value.errors()
        assert len(errors) == 7  # 7 missing required fields

    # IC-10: Values in range 0-10
    def test_values_at_minimum_boundary(self):
        """IC-10: Values can be 0.0 (minimum boundary).

        Verifies all 8 required properties accept minimum boundary value.
        """
        qm = QualityMetrics(
            security=0.0,
            cost_efficiency=0.0,
            scalability=0.0,
            decentralization=0.0,
            composability=0.0,
            liquidity=0.0,
            simplicity=0.0,
            privacy=0.0
        )

        assert qm.security == 0.0
        assert qm.cost_efficiency == 0.0
        assert qm.scalability == 0.0
        assert qm.decentralization == 0.0
        assert qm.composability == 0.0
        assert qm.liquidity == 0.0
        assert qm.simplicity == 0.0
        assert qm.privacy == 0.0

    def test_values_at_maximum_boundary(self):
        """IC-10: Values can be 10.0 (maximum boundary).

        Verifies all 8 required properties accept maximum boundary value.
        """
        qm = QualityMetrics(
            security=10.0,
            cost_efficiency=10.0,
            scalability=10.0,
            decentralization=10.0,
            composability=10.0,
            liquidity=10.0,
            simplicity=10.0,
            privacy=10.0
        )

        assert qm.security == 10.0
        assert qm.cost_efficiency == 10.0
        assert qm.scalability == 10.0
        assert qm.decentralization == 10.0
        assert qm.composability == 10.0
        assert qm.liquidity == 10.0
        assert qm.simplicity == 10.0
        assert qm.privacy == 10.0

    def test_value_below_range_raises_error(self):
        """IC-10: Values below 0.0 should raise ValidationError.

        Verifies ge=0.0 constraint is enforced.
        """
        with pytest.raises(ValidationError) as exc_info:
            QualityMetrics(
                security=-0.1,
                cost_efficiency=5.0,
                scalability=5.0,
                decentralization=5.0,
                composability=5.0,
                liquidity=5.0,
                simplicity=5.0,
                privacy=5.0
            )

        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]['loc'] == ('security',)

    def test_value_above_range_raises_error(self):
        """IC-10: Values above 10.0 should raise ValidationError.

        Verifies le=10.0 constraint is enforced.
        """
        with pytest.raises(ValidationError) as exc_info:
            QualityMetrics(
                security=10.1,
                cost_efficiency=5.0,
                scalability=5.0,
                decentralization=5.0,
                composability=5.0,
                liquidity=5.0,
                simplicity=5.0,
                privacy=5.0
            )

        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]['loc'] == ('security',)

    # privacy is a first-class dimension (replaces the removed testability default)
    def test_privacy_at_minimum_boundary(self):
        """privacy can be 0.0 (minimum boundary)."""
        qm = QualityMetrics(
            security=5.0,
            cost_efficiency=5.0,
            scalability=5.0,
            decentralization=5.0,
            composability=5.0,
            liquidity=5.0,
            simplicity=5.0,
            privacy=0.0
        )

        assert qm.privacy == 0.0

    def test_privacy_at_maximum_boundary(self):
        """privacy can be 10.0 (maximum boundary)."""
        qm = QualityMetrics(
            security=5.0,
            cost_efficiency=5.0,
            scalability=5.0,
            decentralization=5.0,
            composability=5.0,
            liquidity=5.0,
            simplicity=5.0,
            privacy=10.0
        )

        assert qm.privacy == 10.0

    def test_privacy_below_range_raises_error(self):
        """privacy below 0.0 should raise ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            QualityMetrics(
                security=5.0,
                cost_efficiency=5.0,
                scalability=5.0,
                decentralization=5.0,
                composability=5.0,
                liquidity=5.0,
                simplicity=5.0,
                privacy=-0.1
            )

        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]['loc'] == ('privacy',)

    def test_privacy_above_range_raises_error(self):
        """privacy above 10.0 should raise ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            QualityMetrics(
                security=5.0,
                cost_efficiency=5.0,
                scalability=5.0,
                decentralization=5.0,
                composability=5.0,
                liquidity=5.0,
                simplicity=5.0,
                privacy=10.1
            )

        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]['loc'] == ('privacy',)
