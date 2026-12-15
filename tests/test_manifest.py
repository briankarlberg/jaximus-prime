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

"""Tests for AP Novo campaign manifest validation."""

from pathlib import Path

import pytest
from pydantic import ValidationError

from jaximus_prime.manifest import CampaignManifest, load_manifest

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_kemp_bvt_manifest_validates() -> None:
    manifest = load_manifest(REPO_ROOT / "configs/manifests/kemp_bvt_manifest.json")
    assert manifest.evaluation is not None
    assert manifest.evaluation.suite == "kemp_eliminase"
    assert manifest.has_apo_state() is True
    complex_states = manifest.ligand_complex_states()
    assert len(complex_states) == 1
    assert complex_states[0].name == "complex"
    assert complex_states[0].ligands[0].ccd_code == "6NT"


def test_upstream_kemp_manifest_if_present() -> None:
    upstream_manifest = REPO_ROOT / "upstream/alphaprotein-novo/examples/kemp_eliminase/kemp_manifest.json"
    if not upstream_manifest.exists():
        pytest.skip("upstream/alphaprotein-novo not cloned yet")
    manifest = load_manifest(upstream_manifest)
    assert manifest.has_apo_state() is True
    assert len(manifest.ligand_complex_states()) == 1


def test_rejects_invalid_evaluation_suite() -> None:
    with pytest.raises(ValidationError, match="Unsupported evaluation suite"):
        CampaignManifest.model_validate(
            {
                "designs": [{"name": "bad_suite", "motif_str": "A1,10-20/B1"}],
                "evaluation": {"suite": "unsupported_reaction"},
            }
        )


def test_rejects_malformed_motif_atoms_and_partial_diffusion() -> None:
    with pytest.raises(ValidationError, match="Invalid motif_atoms group"):
        CampaignManifest.model_validate(
            {
                "designs": [
                    {
                        "name": "bad_atoms",
                        "motif_str": "A1,10-20/B1",
                        "motif_atoms": "A1-NE2",
                    }
                ]
            }
        )

    with pytest.raises(ValidationError, match="partial_diffusion_input_file"):
        CampaignManifest.model_validate(
            {
                "designs": [
                    {
                        "name": "unpaired_partial",
                        "motif_str": "A1,10-20/B1",
                        "partial_diffusion_input_file": "parent.cif",
                    }
                ]
            }
        )
