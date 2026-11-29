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
Unit tests for PatternLoader class.

Test Case IDs: UT-10
Validates Requirements: FR-99, FR-183, FR-186, FR-189, FR-193, FR-197

Test Scenarios:
- SCEN-12: PatternLoader loads all *.json files
- SCEN-13: filter_by_domain normalizes domain

Acceptance Criteria:
- AC-183: PatternLoader class exists, accepts optional patterns_dir parameter
- AC-186: load_all method loads all JSON files
- AC-189: filter_by_domain method accepts domain string, returns filtered list
- AC-197: select_top_patterns method accepts domain and top_k, returns top-K candidates

Note: PatternLoader.score_by_quality was removed in the two-stage pipeline
refactor (issue #6, dead code). The new two-stage scoring lives in
BlockchainPipeline._score_patterns, which uses RequirementWeights (0-1)
and 6 quality attributes.
"""

import json
import tempfile
from pathlib import Path

import pytest

# Import the PatternLoader class
from src.patterns.loader import (
    PatternLoader,
    _normalize_domain_slug,
    _validate_pattern,
)


class TestPatternLoaderInit:
    """AC-183: Verify PatternLoader class exists, accepts optional patterns_dir parameter"""

    def test_pattern_loader_class_exists(self):
        """Verify PatternLoader class can be instantiated"""
        # FR-183: PatternLoader class exists
        loader = PatternLoader()
        assert loader is not None
        assert isinstance(loader, PatternLoader)

    def test_pattern_loader_accepts_custom_patterns_dir(self):
        """Verify PatternLoader accepts optional patterns_dir parameter"""
        # AC-183: accepts optional patterns_dir parameter
        with tempfile.TemporaryDirectory() as tmpdir:
            loader = PatternLoader(patterns_dir=tmpdir)
            assert loader._patterns_dir == Path(tmpdir)

    def test_pattern_loader_default_patterns_dir(self):
        """Verify PatternLoader uses default path when no patterns_dir provided"""
        loader = PatternLoader()
        expected = Path(__file__).parent.parent.parent / "pattern"
        assert loader._patterns_dir == expected


class TestLoadAll:
    """AC-186: Verify load_all method exists, loads all JSON files"""

    def test_load_all_returns_list(self):
        """Verify load_all returns a list of patterns"""
        loader = PatternLoader()
        patterns = loader.load_all()
        assert isinstance(patterns, list)

    def test_load_all_loads_blockchain_json_files(self):
        """SCEN-12: PatternLoader loads all *.json files"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test pattern files matching *.json pattern
            test_pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "messaging",
                "suitable_domains": ["test-domain"],
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(test_pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)
            patterns = loader.load_all()

            assert len(patterns) == 1
            assert patterns[0]["name"] == "test-pattern"

    def test_load_all_lazy_loading(self):
        """Verify lazy loading - patterns loaded only on first call"""
        with tempfile.TemporaryDirectory() as tmpdir:
            loader = PatternLoader(patterns_dir=tmpdir)

            # Before load_all, cache should be empty
            assert loader._loaded is False
            assert loader._patterns_cache == []

            # Create a pattern file
            test_pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "messaging",
                "suitable_domains": ["test-domain"],
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }
            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(test_pattern, f)

            # Call load_all
            patterns = loader.load_all()

            # After load_all, cache should be populated and flag set
            assert loader._loaded is True
            assert len(loader._patterns_cache) == 1

            # Second call should return cached data
            patterns2 = loader.load_all()
            assert patterns2 == patterns

    def test_load_all_empty_directory(self):
        """Verify load_all handles empty directory"""
        with tempfile.TemporaryDirectory() as tmpdir:
            loader = PatternLoader(patterns_dir=tmpdir)
            patterns = loader.load_all()
            assert patterns == []

    def test_load_all_nonexistent_directory(self):
        """Verify load_all handles nonexistent directory gracefully"""
        loader = PatternLoader(patterns_dir="/nonexistent/path")
        patterns = loader.load_all()
        assert patterns == []


class TestFilterByDomain:
    """AC-189: Verify filter_by_domain method accepts domain string, returns filtered list"""

    def test_filter_by_domain_returns_list(self):
        """Verify filter_by_domain returns a list"""
        with tempfile.TemporaryDirectory() as tmpdir:
            loader = PatternLoader(patterns_dir=tmpdir)
            result = loader.filter_by_domain("test-domain")
            assert isinstance(result, list)

    def test_filter_by_domain_normalizes_domain(self):
        """SCEN-13: filter_by_domain normalizes domain (IC-31: lowercase + hyphens)"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create pattern with hyphenated category
            test_pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "bridge",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(test_pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            # Test domain normalization: "Bridge" -> "bridge" matches category
            # IC-31: Domain normalization SHALL convert to lowercase and replace spaces with hyphens
            result = loader.filter_by_domain("Bridge")

            assert len(result) == 1
            assert result[0]["name"] == "test-pattern"

    def test_filter_by_domain_lowercase_conversion(self):
        """IC-31: Domain normalization converts to lowercase"""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "data-availability",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "oracle",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(test_pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            # Test lowercase: "DATA-AVAILABILITY" matches layer (lowercased)
            result = loader.filter_by_domain("DATA-AVAILABILITY")

            assert len(result) == 1

    def test_filter_by_domain_spaces_to_hyphens(self):
        """IC-31: Domain normalization replaces spaces with hyphens"""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "account-abstraction",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(test_pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            # Test spaces to hyphens: "account abstraction" -> "account-abstraction" matches category
            result = loader.filter_by_domain("account abstraction")

            assert len(result) == 1

    def test_filter_by_domain_no_match(self):
        """Verify filter_by_domain returns empty list when no patterns match"""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "bridge",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(test_pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            result = loader.filter_by_domain("monolith")

            assert len(result) == 0

    def test_filter_by_domain_matches_category_or_layer(self):
        """Verify filter_by_domain includes patterns whose category OR layer matches"""
        with tempfile.TemporaryDirectory() as tmpdir:
            suitable_pattern = {
                "name": "suitable-pattern",
                "context": "suitable context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
            "category": "bridge",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }
            unsuitable_pattern = {
                "name": "unsuitable-pattern",
                "context": "unsuitable context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
            "category": "oracle",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            for p in [suitable_pattern, unsuitable_pattern]:
                pf = Path(tmpdir) / f"{p['name']}.json"
                with open(pf, 'w') as f:
                    json.dump(p, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            # "bridge" matches suitable-pattern's category only
            result = loader.filter_by_domain("bridge")
            names = [p["name"] for p in result]

            assert "suitable-pattern" in names
            assert "unsuitable-pattern" not in names

            # "oracle" matches unsuitable-pattern's category only
            result2 = loader.filter_by_domain("oracle")
            names2 = [p["name"] for p in result2]
            assert "unsuitable-pattern" in names2
            assert "suitable-pattern" not in names2

            # "execution" matches both patterns' layer
            result3 = loader.filter_by_domain("execution")
            assert {p["name"] for p in result3} == {"suitable-pattern", "unsuitable-pattern"}

    def test_filter_by_domain_alias_normalized(self):
        """Verify query aliases resolve before category/layer matching"""
        with tempfile.TemporaryDirectory() as tmpdir:
            pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "defi-primitive",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            # "defi-primitive" matches the category directly
            result = loader.filter_by_domain("defi-primitive")
            assert len(result) == 1
            assert result[0]["name"] == "test-pattern"

            # "defi" is an alias for "defi-primitive" (DOMAIN_ALIASES)
            result2 = loader.filter_by_domain("defi")
            assert len(result2) == 1
            assert result2[0]["name"] == "test-pattern"


class TestIntegration:
    """Integration tests for full PatternLoader workflow"""

    def test_full_workflow_load_filter_score(self):
        """Test complete workflow: load -> filter -> score"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test patterns matching real structure
            patterns = [
                {
                    "name": "optimistic-bridge",
                    "context": "Optimistic bridge pattern",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                    "category": "bridge",
                    "quality_attributes": {
                        "security": 8,
                        "cost_efficiency": 7,
                        "scalability": 8,
                        "decentralization": 6,
                        "composability": 7,
                        "liquidity": 5,
                        "simplicity": 5,
                        "privacy": 6,
                    }
                },
                {
                    "name": "light-client-bridge",
                    "context": "Light client bridge pattern",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                    "category": "bridge",
                    "quality_attributes": {
                        "security": 8,
                        "cost_efficiency": 7,
                        "scalability": 9,
                        "decentralization": 7,
                        "composability": 6,
                        "liquidity": 5,
                        "simplicity": 5,
                        "privacy": 6,
                    }
                },
                {
                    "name": "state-channel",
                    "context": "State channel pattern",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                    "category": "l2-scaling",
                    "quality_attributes": {
                        "security": 6,
                        "cost_efficiency": 5,
                        "scalability": 7,
                        "decentralization": 5,
                        "composability": 4,
                        "liquidity": 5,
                        "simplicity": 5,
                        "privacy": 6,
                    }
                }
            ]

            for i, pattern in enumerate(patterns):
                pattern_file = Path(tmpdir) / f"pattern{i}.json"
                with open(pattern_file, 'w') as f:
                    json.dump(pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            # Step 1: Load all
            all_patterns = loader.load_all()
            assert len(all_patterns) == 3

            # Step 2: Filter by domain ("bridge" matches category of 2 patterns)
            filtered = loader.filter_by_domain("bridge")
            assert len(filtered) == 2

            # (Step 3 removed: PatternLoader.score_by_quality is gone —
            # see header note. Requirements-aware scoring now lives in
            # BlockchainPipeline._score_patterns.)

    def test_domain_normalization_integration(self):
        """Test domain normalization works in full workflow"""
        with tempfile.TemporaryDirectory() as tmpdir:
            pattern = {
                "name": "test-pattern",
                "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
                "category": "defi-primitive",
                "quality_attributes": {
                    "security": 8,
                    "cost_efficiency": 7,
                    "scalability": 9,
                    "decentralization": 6,
                    "composability": 7,
                    "liquidity": 5,
                    "simplicity": 5,
                    "privacy": 6
}
            }

            pattern_file = Path(tmpdir) / "test-pattern.json"
            with open(pattern_file, 'w') as f:
                json.dump(pattern, f)

            loader = PatternLoader(patterns_dir=tmpdir)

            # Test various domain input formats
            # Should all normalize to "defi-primitive" (category match)
            result1 = loader.filter_by_domain("defi primitive")
            result2 = loader.filter_by_domain("DeFi Primitive")
            result3 = loader.filter_by_domain("DEFI-PRIMITIVE")

            assert len(result1) == 1
            assert len(result2) == 1
            assert len(result3) == 1
            assert result1[0]["name"] == result2[0]["name"] == result3[0]["name"]


class TestRealCatalogueParity:
    """Tier-4 gate: PatternJSONReader path must load the real catalogue
    exactly as the former hand-rolled glob+open loop did."""

    @pytest.mark.skipif(
        not Path("pattern").is_dir(),
        reason="pattern catalogue not present",
    )
    def test_loads_every_catalogue_pattern(self) -> None:
        raw_names: set[str] = set()
        for pattern_file in Path("pattern").glob("*.json"):
            data = json.loads(pattern_file.read_text(encoding="utf-8"))
            if _validate_pattern(data):
                raw_names.add(data["name"])

        loader = PatternLoader()
        loaded = loader.load_all()
        loaded_names = {p["name"] for p in loaded}

        assert raw_names, "catalogue produced no valid patterns"
        assert loaded_names == raw_names

    def test_alias_domain_filtering(self, tmp_path) -> None:
        pattern = {
            "name": "alias-check",
            "context": "test context",

                "aliases": ["test-alias"],
                "layer": "execution",
                "mechanism": "test mechanism",
                "invariants": ["test invariant"],
                "participants": [{"role": "Test Role", "responsibility": "test duty"}],
                "benefits": ["test benefit"],
                "tradeoffs": ["test tradeoff"],
                "known_attacks": ["test attack"],
                "mitigations": ["test mitigation"],
                "audit_checklist": ["test audit item"],
                "related_patterns": [],
                "design_principles": ["test principle"],
                "best_practices": ["test practice"],
                "ecosystem": ["test ecosystem"],
                "references": ["test reference"],
                "version": "1.0.0",
            "category": "defi-primitive",
            "quality_attributes": {
                "security": 8,
                "cost_efficiency": 8,
                "scalability": 8,
                "decentralization": 8,
                "composability": 8,
                "liquidity": 5,
                "simplicity": 5,
                "privacy": 8,
            },
        }
        with open(Path(tmp_path) / "alias-check.json", "w") as f:
            json.dump(pattern, f)

        loader = PatternLoader(patterns_dir=tmp_path)
        aliased = loader.filter_by_domain("defi")
        canonical = loader.filter_by_domain("defi-primitive")
        assert [p["name"] for p in aliased] == [p["name"] for p in canonical]
        assert [p["name"] for p in aliased] == ["alias-check"]


class TestNormalizeDomainSlugEdges:
    """Deterministic L1 oracle for `_normalize_domain_slug` regex-branch behavior.

    The L2 Hypothesis properties LD-1/LD-2 (tests/verification/test_loader_properties.py)
    cover this function probabilistically under the gate's `mutmut` profile (random
    seeding, max_examples=50). Edge-hyphen / whitespace-collapse behavior is only
    caught when the random draw produces an input that yields leading/trailing
    hyphens after the two `re.sub` collapses — an observed ~65% per-LD-2-invocation
    survival probability. The gate's NEW-SURVIVOR verdict on `x__normalize_domain_slug
    __mutmut_13` (`.strip("-")` → `.strip(None)`) is the empirical consequence.

    This class pins the canonical form with deterministic assertions so the whole
    function's mutants are killed stably, run-to-run, stabilizing the ratchet.
    """

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("  Data --Storage  ", "data-storage"),  # whitespace + lowercase + interleaved hyphens
            ("-data-storage-", "data-storage"),  # explicit edge hyphens (strip target)
            ("---", ""),  # all-hyphen collapse
            ("Data  Storage", "data-storage"),  # internal whitespace + lowercase
            ("DATA-STORAGE", "data-storage"),  # pure lowercase
        ],
    )
    def test_edge_and_whitespace_normalization(self, raw: str, expected: str) -> None:
        assert _normalize_domain_slug(raw) == expected

    @pytest.mark.parametrize(
        "canonical",
        [
            "data-storage",
            "real-time",
            "high-performance",
            "web-services",
        ],
    )
    def test_idempotent_on_canonical_inputs(self, canonical: str) -> None:
        # LD-1 deterministic mirror; covers any mutant that breaks the fixed-point.
        assert _normalize_domain_slug(canonical) == canonical
        assert _normalize_domain_slug(_normalize_domain_slug(canonical)) == canonical
