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

"""Typed Pydantic v2 schema and validators for AP Novo campaign manifests."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

VALID_EVALUATION_SUITES = frozenset(
    {
        "kemp_eliminase",
        "serine_esterase",
        "dehp_esterase",
        "carbene_transfer",
        "nitrene_transfer",
    }
)

_MOTIF_ATOM_GROUP_RE = re.compile(r"^[A-Za-z0-9]+\d+:[A-Za-z0-9']+(?:,[A-Za-z0-9']+)*$")


class SettingsSpec(BaseModel):
    """Run-level settings matching AP Novo manifest structure."""

    model_dir: str | None = None
    output_dir: str | None = None


class DefaultsSpec(BaseModel):
    """Default generation parameters inherited by individual design jobs."""

    input_file: str | None = None
    is_author_naming: bool | None = None
    num_designs: int | None = Field(default=None, ge=1)
    seed_start: int | None = Field(default=None, ge=0)
    num_sampling_steps: int | None = Field(default=None, ge=1)


class DesignSpec(BaseModel):
    """Individual design task configuration."""

    name: str = Field(..., min_length=1)
    output_prefix: str | None = None
    description: str | None = None
    input_file: str | None = None
    motif_str: str = Field(..., min_length=1)
    motif_atoms: str | None = None
    seq_length: str | None = None
    unindexed_motif_residues: str | None = None
    reseq_residues: str | None = None
    is_author_naming: bool | None = None
    num_designs: int | None = Field(default=None, ge=1)
    seed_start: int | None = Field(default=None, ge=0)
    num_sampling_steps: int | None = Field(default=None, ge=1)
    partial_diffusion_input_file: str | None = None
    partial_diffusion_num_steps: int | None = Field(default=None, ge=1)

    @field_validator("motif_str")
    @classmethod
    def validate_motif_str(cls, value: str) -> str:
        """Ensure motif_str contains non-empty chain segments delimited by '/'."""
        chains = [part.strip() for part in value.split("/")]
        if not chains or any(not part for part in chains):
            raise ValueError(
                f"motif_str must contain non-empty chain segments delimited by '/': {value!r}"
            )
        return value

    @field_validator("motif_atoms")
    @classmethod
    def validate_motif_atoms(cls, value: str | None) -> str | None:
        """Validate space-separated 'ChainRes:Atom1,Atom2' groups."""
        if value is None:
            return None
        groups = value.split()
        if not groups:
            raise ValueError("motif_atoms cannot be an empty string if provided.")
        for group in groups:
            if not _MOTIF_ATOM_GROUP_RE.match(group):
                raise ValueError(
                    f"Invalid motif_atoms group {group!r}; expected 'ChainRes:Atom1,Atom2'."
                )
        return value

    @model_validator(mode="after")
    def validate_partial_diffusion_pair(self) -> DesignSpec:
        """Verify partial diffusion input file and step count are paired."""
        has_file = self.partial_diffusion_input_file is not None
        has_steps = self.partial_diffusion_num_steps is not None
        if has_file != has_steps:
            raise ValueError(
                "partial_diffusion_input_file and partial_diffusion_num_steps must be set together."
            )
        return self


class ResequenceSpec(BaseModel):
    """LigandMPNN sequence redesign configuration."""

    enabled: bool = True
    temperature: float = Field(default=0.1, gt=0.0)
    num_sequences: int = Field(default=1, ge=1)
    use_side_chain_context: bool = True


class LigandSpec(BaseModel):
    """Small-molecule ligand specification for AlphaFold 3 folding states."""

    id: str = Field(..., min_length=1)
    ccd_code: str = Field(..., min_length=1)
    smiles: str | None = None
    name: str | None = None


class CovalentBondSpec(BaseModel):
    """Inter-chain or residue-ligand covalent bond tuple."""

    atom_1: tuple[str, int, str]
    atom_2: tuple[str, int, str]


class FoldingStateSpec(BaseModel):
    """Target conformational or catalytic state (apo monomer or holo/covalent complex)."""

    name: str = Field(..., min_length=1)
    ligands: list[LigandSpec] = Field(default_factory=list)
    covalent_bonds: list[CovalentBondSpec] = Field(default_factory=list)

    @property
    def is_apo(self) -> bool:
        """Return True when the state represents an unliganded apo monomer."""
        return len(self.ligands) == 0 and len(self.covalent_bonds) == 0


class FoldingSpec(BaseModel):
    """AlphaFold 3 multi-state folding configuration."""

    inputs: list[Literal["generated", "resequenced"]] = Field(
        default_factory=lambda: ["generated"]
    )
    seeds: list[int] = Field(default_factory=lambda: [230])
    states: list[FoldingStateSpec] = Field(default_factory=list)


class EvaluationSpec(BaseModel):
    """Post-folding evaluation suite selection."""

    suite: str = Field(..., min_length=1)
    reference_cif: str | None = None

    @field_validator("suite")
    @classmethod
    def validate_suite(cls, value: str) -> str:
        """Restrict suite to recognized AP Novo evaluation suites."""
        if value not in VALID_EVALUATION_SUITES:
            allowed = ", ".join(sorted(VALID_EVALUATION_SUITES))
            raise ValueError(f"Unsupported evaluation suite {value!r}; expected one of: {allowed}")
        return value


class CampaignManifest(BaseModel):
    """Top-level AlphaProtein Novo JSON manifest contract."""

    settings: SettingsSpec | None = None
    defaults: DefaultsSpec = Field(default_factory=DefaultsSpec)
    designs: list[DesignSpec] = Field(..., min_length=1)
    resequence: ResequenceSpec | None = None
    folding: FoldingSpec | None = None
    evaluation: EvaluationSpec | None = None

    def has_apo_state(self) -> bool:
        """Return True if at least one folding state is an unliganded apo monomer."""
        if self.folding is None:
            return False
        return any(state.is_apo for state in self.folding.states)

    def ligand_complex_states(self) -> list[FoldingStateSpec]:
        """Return all non-apo folding states (ligand complexes or covalent intermediates)."""
        if self.folding is None:
            return []
        return [state for state in self.folding.states if not state.is_apo]

    def effective_num_designs(self, design: DesignSpec) -> int:
        """Resolve per-design count with defaults fallback."""
        if design.num_designs is not None:
            return design.num_designs
        if self.defaults.num_designs is not None:
            return self.defaults.num_designs
        return 1

    def effective_seed_start(self, design: DesignSpec) -> int:
        """Resolve per-design seed_start with defaults fallback."""
        if design.seed_start is not None:
            return design.seed_start
        if self.defaults.seed_start is not None:
            return self.defaults.seed_start
        return 0


def load_manifest(path: str | Path) -> CampaignManifest:
    """Load and validate an AP Novo JSON campaign manifest from disk."""
    manifest_path = Path(path)
    raw = json.loads(manifest_path.read_text(encoding="utf-8"))
    return CampaignManifest.model_validate(raw)
