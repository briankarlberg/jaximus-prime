# Copyright 2026 Brian J Karlberg
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tests for deterministic 3-stage RNG seed lineage."""

from pathlib import Path

import pytest

from jaximus_prime.manifest import CampaignManifest, load_manifest
from jaximus_prime.seeds import derive_campaign_seed_lineage

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_derive_seed_lineage_from_kemp_bvt() -> None:
    manifest = load_manifest(REPO_ROOT / "configs/manifests/kemp_bvt_manifest.json")
    lineage = derive_campaign_seed_lineage(manifest)
    assert lineage.all_generation_seeds() == (42,)
    assert lineage.folding_seeds == (230,)
    assert lineage.folding_states == ("monomer", "complex")
    assert lineage.designs[0].resequence_enabled is True
    assert lineage.designs[0].resequence_num_sequences == 1


def test_rejects_negative_and_duplicate_folding_seeds() -> None:
    negative = CampaignManifest.model_validate(
        {
            "designs": [{"name": "d1", "motif_str": "A1,10-20/B1"}],
            "folding": {"seeds": [-1, 0], "states": []},
        }
    )
    with pytest.raises(ValueError, match="non-negative"):
        derive_campaign_seed_lineage(negative)

    duplicate = CampaignManifest.model_validate(
        {
            "designs": [{"name": "d1", "motif_str": "A1,10-20/B1"}],
            "folding": {"seeds": [5, 5], "states": []},
        }
    )
    with pytest.raises(ValueError, match="Duplicate"):
        derive_campaign_seed_lineage(duplicate)
