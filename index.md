# Index — jaximus-prime

Living map of the `jaximus-prime` repository.

## Root Files
- `README.md` — Project overview, control-plane architecture, and setup quickstart.
- `AGENTS.md` — Agent guardrails, Flax NNX / Tokamax standards, and governance rules.
- `CONTRIBUTING.md` — `jaximus-prime` PR workflow, license headers, and 4-part AI disclosure policy (`GATE-03`).
- `index.md` — This file; directory and module index.
- `log.md` — Chronological log of repository milestones and engineering sessions.
- `LICENSE` & `NOTICE` — Apache License 2.0 and Section 4(d) upstream attributions.
- `pyproject.toml` — Control-plane Python package (`jaximus-prime`) and `pytest` configuration.
- `.gitignore` — Excludes weights, `upstream/`, `.venv*/`, `runs/`, `operations/`, and secrets.

## Governance, Literature & Docs
- `governance/legal-adherence.md` — Party definitions, Individual CLA (`GATE-01`), `GATE-02` eligibility gate, PR discipline (`GATE-03`), and license matrix.
- `literature/references.md` — Primary papers, terms of use, AI science policy, Neuroglancer, and exploratory notes.
- `docs/control-plane-architecture.md` — Control-plane data layer definition, Flax NNX, Tokamax, PyTorch boundary, and GCE tiering.

## Control-Plane Data Layer, Configs, Scripts & Tests
- `src/jaximus_prime/` — Typed control-plane package (`manifest.py`, `seeds.py`, `artifacts.py`, `evaluation.py`).
- `configs/manifests/kemp_bvt_manifest.json` — Deterministic 4-stage Kemp eliminase Build Verification Test (BVT) manifest.
- `scripts/` — `setup_envs.sh` and `run_kemp_bvt.sh` (defaults to weight-free manifest validation; `--run-pipeline` gated at `GATE-02`).
- `tests/` — Weight-free `pytest` suite + CC0 1.0 wwPDB fixture (`cc0_wwpdb_1xzm_catalytic_triad.cif`).
- `.github/workflows/ci.yml` & `.github/pull_request_template.md` — Automated GitHub Actions PR/push verification and PR disclosure template.

## Git-Ignored Local Directories (Not Committed)
- `upstream/` — SHA-pinned clones (`alphaprotein-novo`, `ligandmpnn`).
- `.venv-apnovo/` & `.venv-ligandmpnn/` — Local Python 3.12 (JAX/`jax-mps`) and Python 3.11 (CPU PyTorch) environments.
- `models/` & `runs/` — Gated model weights and local BVT outputs.
- `operations/` — Local-only branch remediation and IDE engineering runbooks.
