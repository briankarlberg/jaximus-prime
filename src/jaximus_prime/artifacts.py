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

"""Artifact provenance, stage layout inspection, and repository compliance guards."""

from __future__ import annotations

import hashlib
import subprocess
from dataclasses import dataclass
from pathlib import Path

RESTRICTED_SUFFIXES = (
    ".bin",
    ".zst",
    ".ckpt",
    ".safetensors",
    ".pt",
    ".pth",
    ".npz",
    ".pkl",
    ".h5",
    ".onnx",
    ".msgpack",
)

RESTRICTED_DIRS = frozenset({"models", "weights", "checkpoints", "model_params", "upstream", "runs"})


def sha256_file(path: str | Path, chunk_size: int = 1024 * 1024) -> str:
    """Compute the hexadecimal SHA-256 digest of a file."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


@dataclass(frozen=True)
class StageLayout:
    """Structured view of AP Novo campaign output directories."""

    root: Path

    @property
    def pipeline_index(self) -> Path:
        return self.root / "pipeline_index.json"

    @property
    def generation_dir(self) -> Path:
        return self.root / "01_generation"

    @property
    def resequence_dir(self) -> Path:
        return self.root / "02_resequence"

    @property
    def folded_dir(self) -> Path:
        return self.root / "03_folded"

    @property
    def eval_dir(self) -> Path:
        return self.root / "04_eval"

    def completed_stages(self) -> tuple[str, ...]:
        """Return stage directory names that currently exist on disk."""
        stages = (
            ("01_generation", self.generation_dir),
            ("02_resequence", self.resequence_dir),
            ("03_folded", self.folded_dir),
            ("04_eval", self.eval_dir),
        )
        return tuple(name for name, path in stages if path.is_dir())


def _is_restricted_relpath(rel_path: Path) -> bool:
    """Return True if a relative repository path violates governance exclusions."""
    if any(part in RESTRICTED_DIRS for part in rel_path.parts):
        return True
    if rel_path.name.endswith(".bin.zst") or rel_path.suffix.lower() in RESTRICTED_SUFFIXES:
        return True
    return False


def find_unignored_restricted_files(repo_root: str | Path) -> list[Path]:
    """Return any tracked or unignored untracked files matching restricted governance rules."""
    root = Path(repo_root)
    proc = subprocess.run(
        ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
        text=True,
        check=True,
    )
    violations: list[Path] = []
    for line in proc.stdout.splitlines():
        if not line.strip():
            continue
        rel = Path(line.strip())
        if _is_restricted_relpath(rel):
            violations.append(rel)
    return violations
