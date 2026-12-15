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

"""Weight-free tests for Stage 3/4 evaluation parsing and apo/holo aggregation."""

import json
from pathlib import Path

from jaximus_prime.artifacts import StageLayout
from jaximus_prime.evaluation import (
    compute_apo_holo_summary,
    load_confidence_metrics,
    load_design_evaluation,
    load_evaluation_summary_csv,
)


def test_evaluation_and_confidence_parsers(tmp_path: Path) -> None:
    eval_dir = tmp_path / "04_eval"
    folded_dir = tmp_path / "03_folded"
    eval_dir.mkdir()
    folded_dir.mkdir()

    eval_file = eval_dir / "kemp_bvt_0000_seq00_evaluation.json"
    eval_file.write_text(
        json.dumps(
            {
                "metrics": {
                    "monomer/rmsd": 0.92,
                    "monomer/tm_score": 0.91,
                    "complex/rmsd": 0.78,
                    "complex/tm_score": 0.94,
                    "complex/motif_allatom_rmsd": 0.65,
                    "complex/mean_pocket_bb_aligned_ligand_rmsd": 0.84,
                }
            }
        ),
        encoding="utf-8",
    )
    conf_file = folded_dir / "kemp_bvt_0000_seq00_complex_confidences_seed230.json"
    conf_file.write_text(
        json.dumps(
            {
                "seed": 230,
                "plddt": 91.4,
                "ptm": 0.89,
                "iptm": 0.86,
                "ranking_confidence": 0.88,
                "per_atom_plddt": [90.1, 92.5],
            }
        ),
        encoding="utf-8",
    )
    csv_file = eval_dir / "evaluation_summary.csv"
    csv_file.write_text("design_id,monomer/rmsd\nkemp_bvt_0000_seq00,0.92\n", encoding="utf-8")

    evaluation = load_design_evaluation(eval_file)
    summary = compute_apo_holo_summary(evaluation)
    assert summary.design_id == "kemp_bvt_0000_seq00"
    assert summary.apo_rmsd == 0.92
    assert summary.complex_rmsd == 0.78
    assert summary.apo_complex_rmsd_delta is not None
    assert round(summary.apo_complex_rmsd_delta, 4) == -0.14
    assert summary.pocket_bb_aligned_ligand_rmsd == 0.84

    conf = load_confidence_metrics(conf_file)
    assert conf.seed == 230
    assert conf.per_atom_plddt == [90.1, 92.5]

    rows = load_evaluation_summary_csv(csv_file)
    assert len(rows) == 1
    assert rows[0]["design_id"] == "kemp_bvt_0000_seq00"

    layout = StageLayout(tmp_path)
    assert layout.completed_stages() == ("03_folded", "04_eval")
