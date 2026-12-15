# Log — jaximus-prime

Chronological log of repository changes, milestones, and working sessions.

## 2026-12-13 (Milestone 1 Clean-Room Authorship & Legal-Citation Audit)
- Confirmed Zero Upstream File Redistribution posture in `governance/legal-adherence.md` and `CONTRIBUTING.md`.
- Corrected upstream section citations (`Apache 2.0 §§1 & 4(d)`, `WEIGHTS_TERMS_OF_USE.md` Preamble & `§2(3)`, `WEIGHTS_PROHIBITED_USE_POLICY.md` Part 1 `§§1.1–1.3` & Part 2 `§4`) and documented pre-computed `examples/` `OUTPUT_TERMS_OF_USE.md` boundaries.
- Deferred active AlphaFold 3 local environment build steps behind `--with-upstream-local` in `scripts/setup_envs.sh`; ignored `operations/` for local IDE runbooks.

## 2026-12-04 (Pre-PR Governance Streamlining & Risk Reduction)
- Removed `archive/` and `scripts/download_weights.sh` prior to Milestone 1 commit.
- Added repo-root `CONTRIBUTING.md` and `.github/pull_request_template.md`, explicitly distinguishing `jaximus-prime` PR rules from upstream `google-deepmind/alphaprotein-novo/CONTRIBUTING.md`.
- Upgraded `governance/legal-adherence.md` §5.3 (`GATE-03`) with the 4-part AI-assisted development disclosure and optional cross-AI review guidance, and streamlined §5.4 by removing non-scientific upstream liability/venue parentheticals.
- Updated `scripts/run_kemp_bvt.sh` to default to weight-free manifest validation (`--validate-only`, exit `0`) while gating `run_pipeline.py` behind `--run-pipeline` and `GATE-02`.

## 2026-12-02 (Milestone 1 — Governance Discipline & Control-Plane Data Layer)
- Recorded `GATE-01` (Google Individual CLA signed under personal GitHub/Google identity; confirmed 100% personal hardware, cloud account, and off-hours separation from commercial employment) and held `GATE-02` indefinitely (upstream AP Novo / AF3-LA weight terms unaccepted; no self-serve path for unaffiliated individuals) in `governance/legal-adherence.md`, covering Apache 2.0 inference/source code, MIT LigandMPNN, and CC0 wwPDB fixtures.
- Added Apache 2.0 `LICENSE` and Section 4(d) `NOTICE`; hardened `.gitignore` to ignore `upstream/`, `.venv*/`, `models/`, and `runs/`.
- Updated `literature/references.md` with Wu et al. (2026) bioRxiv preprint & supplemental references, AF3, LigandMPNN, and exploratory notes.
- Standardized architecture documentation (`docs/control-plane-architecture.md`, `AGENTS.md`, `README.md`) on the **control-plane data layer**, **Flax NNX** (replacing deprecated `dm-haiku` for new code), **Tokamax**, `upstream/` naming, and Build Verification Test (`BVT`) terminology.
- Implemented `src/jaximus_prime/` (`manifest.py`, `seeds.py`, `artifacts.py`, `evaluation.py`), `configs/manifests/kemp_bvt_manifest.json`, weight-free `tests/` + CC0 wwPDB fixture, `.github/workflows/ci.yml`, and environment/BVT scripts (`scripts/`).
- Built `.venv-apnovo` (Python 3.12, JAX, AF3 + `build_data`) and `.venv-ligandmpnn` (Python 3.11) via `scripts/setup_envs.sh`; stopped at `GATE-02` with zero restricted weights downloaded.

## 2026-11-30
- Renamed GitHub repository from `briankarlberg/jaximus_prime` to `briankarlberg/jaximus-prime`.
- Cloned repository locally and initialized `AGENTS.md`, `index.md`, `log.md`, `governance/legal-adherence.md`, `literature/references.md`, and `.gitignore`.
