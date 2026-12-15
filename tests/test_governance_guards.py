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

"""Governance compliance tests: AGENTS.md size, CC0 fixture, and gitignore guards."""

import subprocess
from pathlib import Path

from jaximus_prime.artifacts import find_unignored_restricted_files, sha256_file

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_agents_md_size_within_budget() -> None:
    agents_bytes = (REPO_ROOT / "AGENTS.md").stat().st_size
    assert 2048 <= agents_bytes <= 8192, f"AGENTS.md size {agents_bytes} outside 2-8 KB budget"


def test_license_notice_and_cc0_fixture_exist() -> None:
    assert (REPO_ROOT / "LICENSE").is_file()
    assert (REPO_ROOT / "NOTICE").is_file()
    fixture = REPO_ROOT / "tests/fixtures/cc0_wwpdb_1xzm_catalytic_triad.cif"
    assert fixture.is_file()
    assert len(sha256_file(fixture)) == 64


def test_gitignore_blocks_restricted_paths() -> None:
    restricted_samples = [
        "models/apnovo_generator/generator.bin.zst",
        "models/af3_la/af3_leaving_atom.bin.zst",
        "upstream/alphaprotein-novo",
        "runs/kemp_bvt/01_generation/sample.cif",
    ]
    for rel in restricted_samples:
        proc = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "check-ignore", "-q", rel],
            check=False,
        )
        assert proc.returncode == 0, f".gitignore must ignore {rel}"


def test_no_unignored_restricted_files_in_repo() -> None:
    assert find_unignored_restricted_files(REPO_ROOT) == []


def test_contributing_template_and_removed_risk_files() -> None:
    assert (REPO_ROOT / "CONTRIBUTING.md").is_file()
    assert (REPO_ROOT / ".github/pull_request_template.md").is_file()
    assert not (REPO_ROOT / "scripts/download_weights.sh").exists()
    assert not (REPO_ROOT / "archive").exists()
