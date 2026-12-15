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

"""Typed parsers for AP Novo Stage 3 confidence JSONs and Stage 4 evaluation reports."""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field


class ConfidenceMetrics(BaseModel):
    """Schema for <prefix>_<state>_confidences_seed<N>.json emitted by Stage 3."""

    seed: int | None = None
    plddt: float | None = None
    ptm: float | None = None
    iptm: float | None = None
    ranking_confidence: float | None = None
    chain_pair_pde_mean: list[list[float]] | float | None = None
    per_atom_plddt: list[float] = Field(default_factory=list)


class DesignEvaluation(BaseModel):
    """Schema for <prefix>_evaluation.json emitted by Stage 4."""

    design_id: str | None = None
    metrics: dict[str, float | int | str | bool | None] = Field(default_factory=dict)


@dataclass(frozen=True)
class ApoHoloDeltaSummary:
    """Compact summary comparing apo monomer foldability vs. ligand-complex geometry."""

    design_id: str
    apo_rmsd: float | None
    apo_tm_score: float | None
    complex_rmsd: float | None
    complex_tm_score: float | None
    motif_allatom_rmsd: float | None
    pocket_bb_aligned_ligand_rmsd: float | None

    @property
    def apo_complex_rmsd_delta(self) -> float | None:
        """Return complex minus apo C-alpha RMSD (Å) when both states are present."""
        if self.apo_rmsd is None or self.complex_rmsd is None:
            return None
        return self.complex_rmsd - self.apo_rmsd


def load_confidence_metrics(path: str | Path) -> ConfidenceMetrics:
    """Load an AlphaFold 3 confidence JSON file."""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return ConfidenceMetrics.model_validate(payload)


def load_design_evaluation(path: str | Path) -> DesignEvaluation:
    """Load a Stage 4 per-design evaluation JSON file."""
    p = Path(path)
    payload = json.loads(p.read_text(encoding="utf-8"))
    if "design_id" not in payload:
        payload["design_id"] = p.stem.removesuffix("_evaluation")
    return DesignEvaluation.model_validate(payload)


def load_evaluation_summary_csv(path: str | Path) -> list[dict[str, str]]:
    """Load Stage 4 evaluation_summary.csv into a list of row dictionaries."""
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _first_float(metrics: dict[str, Any], candidate_keys: tuple[str, ...]) -> float | None:
    """Return the first numeric metric matching any candidate key."""
    for key in candidate_keys:
        val = metrics.get(key)
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            return float(val)
    return None


def compute_apo_holo_summary(evaluation: DesignEvaluation) -> ApoHoloDeltaSummary:
    """Extract canonical apo monomer vs. complex pocket metrics from an evaluation payload."""
    m = evaluation.metrics
    return ApoHoloDeltaSummary(
        design_id=evaluation.design_id or "unknown",
        apo_rmsd=_first_float(m, ("monomer/rmsd", "monomer_rmsd", "apo_rmsd", "rmsd")),
        apo_tm_score=_first_float(m, ("monomer/tm_score", "monomer_tm_score", "tm_score")),
        complex_rmsd=_first_float(m, ("complex/rmsd", "complex_rmsd")),
        complex_tm_score=_first_float(m, ("complex/tm_score", "complex_tm_score")),
        motif_allatom_rmsd=_first_float(
            m,
            (
                "complex/motif_allatom_rmsd",
                "monomer/motif_allatom_rmsd",
                "motif_allatom_rmsd",
            ),
        ),
        pocket_bb_aligned_ligand_rmsd=_first_float(
            m,
            (
                "complex/mean_pocket_bb_aligned_ligand_rmsd",
                "mean_pocket_bb_aligned_ligand_rmsd",
            ),
        ),
    )
