# jaximus-prime

**A governance-first control-plane data layer and research software engineering (RSE) harness for *de novo* enzyme design with AlphaProtein Novo, AlphaFold 3, JAX, Flax NNX, and Tokamax.**

`jaximus-prime` is a non-commercial personal engineering repository (Apache 2.0) focused on reproducible manifest validation, deterministic RNG seed lineage, provenance tracking, and multi-state (`apo` monomer vs. ligand/covalent complex) evaluation aggregation across local Apple Silicon and cloud **Google Compute Engine (GCE)** tiers.

---

## Core Architecture (Milestone 1)

- **Control-Plane Data Layer (`src/jaximus_prime/`):**
  - `manifest.py` — Typed Pydantic v2 validation for AP Novo `.json` campaign manifests, catalytic motifs, covalent bonds, and evaluation suites.
  - `seeds.py` — Deterministic 3-stage RNG seed lineage (`defaults.seed_start`, `resequence`, `folding.seeds`).
  - `artifacts.py` — SHA-256 provenance hashing, stage-directory inspection (`01_generation` → `04_eval`), and automated restricted-file compliance guards.
  - `evaluation.py` — Typed parsers for `_evaluation.json`, `_confidences_seed<N>.json`, and `evaluation_summary.csv`, computing `apo` vs. `complex` structural deltas.
- **Framework Stack:**
  - **Primary Compute:** **JAX (`0.10.2`)** with `jax-mps` (Apple Silicon) / CUDA 12 (GCE), **Flax NNX (`flax.nnx`)** for all new `jaximus-prime` neural/graph extensions (replacing deprecated `dm-haiku` in new code), and **Tokamax (`0.0.12`)** fused kernels with pure-JAX fallbacks.
  - **Sequence Redesign Boundary:** Isolated CPU `.venv-ligandmpnn` environment for benchmark parity with MIT-licensed `dauparas/LigandMPNN` (plus a 100%-JAX bypass via `"resequence": {"enabled": false}`).
- **Verification & CI:** Weight-free `pytest` suite (`tests/`) using CC0 1.0 wwPDB fixtures and synthetic payloads, verified via `.github/workflows/ci.yml`.
- **Clean-Room & Deferred AF3 Scope:** `jaximus-prime` ships 100% clean-room Apache 2.0 schemas and wrappers with **zero redistributed upstream code** (`upstream/` remains strictly local and git-ignored), and defers active AlphaFold 3 (`AF3`) installation to a later milestone.

## Data-Structure & Optimization Roadmap

- **Stereoelectronics-Infused Molecular Graphs (`arXiv:2408.04520`):** Directed donor–acceptor orbital graph PyTrees with a 2D → 3D swap-in interface in **Flax NNX (`flax.nnx`)**.
- **AlphaEvolve Optimization Harness:** Weight-free evolutionary optimization of XLA sequence/motif bucketing heuristics, spatial/motif data structures, and active-site preorganization scoring functions evaluated strictly on CC0 1.0 wwPDB structures.

---

## Governance & Legal Adherence

This project strictly separates Apache 2.0 control-plane & upstream inference code (`LICENSE`, `NOTICE`) from non-commercial-organization-gated model weights (`AP Novo` & `AF3-LA`). **`GATE-02` is blocked indefinitely** unless/until work is conducted under an eligible non-commercial organizational affiliation (university, non-profit research institute, or government body) or written permission from Google; upstream weight terms remain unaccepted while `GATE-02` is held.

- See **[governance/legal-adherence.md](./governance/legal-adherence.md)** for full party definitions, Google Individual CLA (`GATE-01`), commercial employment separation, license matrix, and PR/CI workflow (`GATE-03`).
- See **[docs/control-plane-architecture.md](./docs/control-plane-architecture.md)** for technical specifications.

---

## Quick Setup (Weight-Free Environments & Tests)

```bash
# 1. Bootstrap lightweight .venv-apnovo (jax, flax, -e ".[dev]"); active AF3 installation is deferred
./scripts/setup_envs.sh

# Optional: also clone SHA-pinned upstream repos (git-ignored) + AF3 build_data + .venv-ligandmpnn
# ./scripts/setup_envs.sh --with-upstream-local

# 2. Run weight-free control-plane and governance test suite
.venv-apnovo/bin/pytest -v
```

*(Weight-download scripts are intentionally omitted while `GATE-02` is held. `./scripts/run_kemp_bvt.sh` defaults to weight-free manifest validation, while `./scripts/run_kemp_bvt.sh --run-pipeline` is blocked indefinitely at `GATE-02` unless conducted under an eligible non-commercial organizational affiliation or written permission from Google.)*
