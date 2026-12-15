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

"""Deterministic 3-stage RNG seed lineage derivation for AP Novo campaigns."""

from __future__ import annotations

from dataclasses import dataclass

from jaximus_prime.manifest import CampaignManifest


@dataclass(frozen=True)
class DesignSeedSchedule:
    """Seed allocation for a single design job in a manifest."""

    design_name: str
    output_prefix: str
    generation_seeds: tuple[int, ...]
    resequence_enabled: bool
    resequence_num_sequences: int
    resequence_temperature: float | None


@dataclass(frozen=True)
class SeedLineage:
    """Complete deterministic RNG seed schedule across generation, resequence, and folding."""

    designs: tuple[DesignSeedSchedule, ...]
    folding_seeds: tuple[int, ...]
    folding_states: tuple[str, ...]

    def all_generation_seeds(self) -> tuple[int, ...]:
        """Flatten all per-design diffusion generation seeds in deterministic order."""
        return tuple(seed for d in self.designs for seed in d.generation_seeds)


def derive_campaign_seed_lineage(manifest: CampaignManifest) -> SeedLineage:
    """Derive and validate deterministic RNG seeds across all pipeline stages."""
    reseq_enabled = bool(manifest.resequence and manifest.resequence.enabled)
    reseq_count = manifest.resequence.num_sequences if (manifest.resequence and reseq_enabled) else 0
    reseq_temp = manifest.resequence.temperature if (manifest.resequence and reseq_enabled) else None

    schedules: list[DesignSeedSchedule] = []
    for design in manifest.designs:
        seed_start = manifest.effective_seed_start(design)
        count = manifest.effective_num_designs(design)
        gen_seeds = tuple(seed_start + offset for offset in range(count))
        prefix = design.output_prefix or design.name
        schedules.append(
            DesignSeedSchedule(
                design_name=design.name,
                output_prefix=prefix,
                generation_seeds=gen_seeds,
                resequence_enabled=reseq_enabled,
                resequence_num_sequences=reseq_count,
                resequence_temperature=reseq_temp,
            )
        )

    raw_folding_seeds: list[int] = []
    state_names: list[str] = []
    if manifest.folding is not None:
        raw_folding_seeds = list(manifest.folding.seeds)
        state_names = [state.name for state in manifest.folding.states]

    if any(seed < 0 for seed in raw_folding_seeds):
        raise ValueError(f"Folding RNG seeds must be non-negative: {raw_folding_seeds}")
    if len(set(raw_folding_seeds)) != len(raw_folding_seeds):
        raise ValueError(f"Duplicate folding RNG seeds detected: {raw_folding_seeds}")

    return SeedLineage(
        designs=tuple(schedules),
        folding_seeds=tuple(sorted(raw_folding_seeds)),
        folding_states=tuple(state_names),
    )
