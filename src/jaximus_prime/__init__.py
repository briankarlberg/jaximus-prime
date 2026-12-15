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

"""Control-plane data layer for jaximus-prime."""

from jaximus_prime.artifacts import StageLayout, find_unignored_restricted_files, sha256_file
from jaximus_prime.evaluation import (
    ApoHoloDeltaSummary,
    ConfidenceMetrics,
    DesignEvaluation,
    compute_apo_holo_summary,
    load_confidence_metrics,
    load_design_evaluation,
    load_evaluation_summary_csv,
)
from jaximus_prime.manifest import (
    CampaignManifest,
    CovalentBondSpec,
    DefaultsSpec,
    DesignSpec,
    EvaluationSpec,
    FoldingSpec,
    FoldingStateSpec,
    LigandSpec,
    ResequenceSpec,
    SettingsSpec,
    load_manifest,
)
from jaximus_prime.seeds import SeedLineage, derive_campaign_seed_lineage

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "ApoHoloDeltaSummary",
    "CampaignManifest",
    "ConfidenceMetrics",
    "CovalentBondSpec",
    "DefaultsSpec",
    "DesignEvaluation",
    "DesignSpec",
    "EvaluationSpec",
    "FoldingSpec",
    "FoldingStateSpec",
    "LigandSpec",
    "ResequenceSpec",
    "SeedLineage",
    "SettingsSpec",
    "StageLayout",
    "compute_apo_holo_summary",
    "derive_campaign_seed_lineage",
    "find_unignored_restricted_files",
    "load_confidence_metrics",
    "load_design_evaluation",
    "load_evaluation_summary_csv",
    "load_manifest",
    "sha256_file",
]
