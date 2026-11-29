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
Unit tests for schema enumerations: PatternCategory, BlockchainDomain, BlockchainStyle.

Validates: FR-19 (PatternCategory), FR-31 (BlockchainDomain), FR-32 (BlockchainStyle)
"""

from src.schemas.enums import BlockchainDomain, BlockchainStyle, PatternCategory, PatternLayer


class TestPatternCategory:
    """
    Test suite for PatternCategory enum.

    Validates: FR-19, IC-12, AC-19
    Scenario: SCEN-5 - PatternCategory has exactly 16 values
    """

    def test_has_exactly_16_values(self):
        """Verify PatternCategory enum contains exactly 16 values."""
        actual_values = len(PatternCategory)
        assert actual_values == 16, f"Expected 16 values, got {actual_values}"

    def test_all_categories_present(self):
        """Verify all required categories are present."""
        expected_categories = {
            "account-abstraction",
            "bridge",
            "defi-primitive",
            "defi-trading",
            "developer-tooling",
            "governance",
            "identity",
            "l2-scaling",
            "lifecycle",
            "mev",
            "nft",
            "oracle",
            "privacy",
            "security",
            "storage",
            "token-standard",
        }
        actual_categories = {item.value for item in PatternCategory}
        assert actual_categories == expected_categories

    def test_is_str_enum(self):
        """Verify PatternCategory is a str Enum for JSON serialization compatibility."""
        for item in PatternCategory:
            assert isinstance(item.value, str), f"{item.name} value is not a string"

    def test_enum_member_accessible(self):
        """Verify enum members are accessible by name."""
        assert PatternCategory.BRIDGE.value == "bridge"
        assert PatternCategory.DEFI_PRIMITIVE.value == "defi-primitive"
        assert PatternCategory.DEFI_TRADING.value == "defi-trading"
        assert PatternCategory.L2_SCALING.value == "l2-scaling"
        assert PatternCategory.GOVERNANCE.value == "governance"
        assert PatternCategory.ORACLE.value == "oracle"
        assert PatternCategory.NFT.value == "nft"
        assert PatternCategory.MEV.value == "mev"
        assert PatternCategory.PRIVACY.value == "privacy"
        assert PatternCategory.SECURITY.value == "security"


class TestBlockchainStyle:
    """
    Test suite for BlockchainStyle enum.

    BlockchainStyle contains canonical blockchain approach names used as
    Pattern.name and BlockchainDesign.overview.style values.
    Values match Pattern.name from pattern/*.json files exactly.
    Distinct from BlockchainDomain which describes the problem space.
    """

    def test_has_109_values(self):
        """Verify BlockchainStyle enum contains exactly 109 values (matching pattern JSON files)."""
        actual_values = len(BlockchainStyle)
        assert actual_values == 109, f"Expected 109 values, got {actual_values}"

    def test_pattern_names_from_json_files(self):
        """Verify BlockchainStyle values match Pattern.name from all 109 JSON files."""
        import glob, json

        expected = set()
        for path in glob.glob("pattern/*.json"):
            with open(path) as f:
                expected.add(json.load(f)["name"])
        actual_styles = {item.value for item in BlockchainStyle}
        assert actual_styles == expected, (
            f"Mismatch: BlockchainStyle={actual_styles}, JSON names={expected}, "
            f"only in Style: {expected - actual_styles}, only in enum: {actual_styles - expected}"
        )

    def test_is_str_enum(self):
        """Verify BlockchainStyle is a str Enum for JSON serialization compatibility."""
        for item in BlockchainStyle:
            assert isinstance(item.value, str), f"{item.name} value is not a string"

    def test_key_pattern_names_accessible(self):
        """Verify key BlockchainStyle members are accessible by name."""
        assert BlockchainStyle.ZK_ROLLUP.value == "zk-rollup"
        assert BlockchainStyle.STATE_CHANNEL.value == "state-channel"
        assert BlockchainStyle.OPTIMISTIC_ROLLUP.value == "optimistic-rollup"
        assert BlockchainStyle.ERC4337.value == "erc4337"
        assert BlockchainStyle.FLASH_LOAN.value == "flash-loan"
        assert BlockchainStyle.CONSTANT_PRODUCT_AMM.value == "constant-product-amm"
        assert BlockchainStyle.EIP4844_BLOB.value == "eip4844-blob"


class TestBlockchainDomain:
    """
    Test suite for BlockchainDomain enum.

    BlockchainDomain is the 24-value union of the PatternCategory and
    PatternLayer value sets, used for category/layer filtering.
    Source corpus for DomainVectorIndex (FAISS) and DomainBM25Index.
    Distinct from BlockchainStyle which describes the blockchain pattern name.
    """

    def test_has_24_values(self):
        """Verify BlockchainDomain enum contains exactly 24 values."""
        actual_values = len(BlockchainDomain)
        assert actual_values == 24, f"Expected 24 values, got {actual_values}"

    def test_all_key_domains_present(self):
        """Verify all key blockchain domains are present."""
        key_domains = {
            "bridge",
            "defi-primitive",
            "defi-trading",
            "l2-scaling",
            "governance",
            "oracle",
            "consensus",
            "execution",
            "wallet",
            "mev",
        }
        actual_domains = {item.value for item in BlockchainDomain}
        for domain in key_domains:
            assert domain in actual_domains, f"Expected domain '{domain}' not found in BlockchainDomain"

    def test_is_str_enum(self):
        """Verify BlockchainDomain is a str Enum for JSON serialization compatibility."""
        for item in BlockchainDomain:
            assert isinstance(item.value, str), f"{item.name} value is not a string"

    def test_domain_values_are_lowercase(self):
        """Verify all BlockchainDomain values are lowercase strings."""
        for item in BlockchainDomain:
            assert item.value == item.value.lower(), f"BlockchainDomain value '{item.value}' should be lowercase"

    def test_sample_domains_match_pattern_files(self):
        """Verify BlockchainDomain values match the category/layer slugs used in pattern JSON files."""
        expected_from_patterns = {
            "bridge",
            "l2-scaling",
            "governance",
            "oracle",
            "consensus",
            "execution",
            "scaling-l2",
            "data-availability",
            "wallet",
            "mev",
        }
        actual_domains = {item.value for item in BlockchainDomain}
        for domain in expected_from_patterns:
            assert domain in actual_domains, f"Pattern file domain '{domain}' not in BlockchainDomain enum"


class TestPatternLayer:
    """
    Test suite for PatternLayer enum.

    PatternLayer contains the 20 chain-stack layer slugs attested in
    docs/pattern-schema.json, used for Pattern.layer and category/layer
    filtering alongside PatternCategory.
    """

    def test_has_20_values(self):
        """Verify PatternLayer enum contains exactly 20 values."""
        actual_values = len(PatternLayer)
        assert actual_values == 20, f"Expected 20 values, got {actual_values}"

    def test_all_layers_present(self):
        """Verify all required layers are present."""
        expected_layers = {
            "bridge",
            "consensus",
            "data-availability",
            "defi-primitive",
            "defi-trading",
            "execution",
            "governance",
            "identity",
            "mempool",
            "mev",
            "networking",
            "nft",
            "oracle",
            "privacy",
            "scaling-l2",
            "security",
            "storage",
            "token-standard",
            "tooling",
            "wallet",
        }
        actual_layers = {item.value for item in PatternLayer}
        assert actual_layers == expected_layers

    def test_is_str_enum(self):
        """Verify PatternLayer is a str Enum for JSON serialization compatibility."""
        for item in PatternLayer:
            assert isinstance(item.value, str), f"{item.name} value is not a string"

    def test_domain_is_union_of_category_and_layer(self):
        """Verify BlockchainDomain equals the union of category + layer value sets."""
        expected = {item.value for item in PatternCategory} | {item.value for item in PatternLayer}
        actual = {item.value for item in BlockchainDomain}
        assert actual == expected
