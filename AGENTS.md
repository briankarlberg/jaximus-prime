# AGENTS.md — jaximus-prime

Control-plane engineering instructions for AI coding agents working in `jaximus-prime`.

## Project Scope
- **Core Stack (Milestone 1):** Tight **control-plane data layer** (`src/jaximus_prime/`), `pytest` suite (`tests/`), and reproducible dual-environment scripts (`scripts/`) orchestrating **AlphaProtein Novo (AP Novo)**, **AlphaFold 3 (`AF3-LA`)**, **JAX (`0.10.2`)**, **Flax NNX (`flax.nnx`)**, **Tokamax (`0.0.12`)**, and optional **LigandMPNN** across local **Apple Silicon** (`jax-mps` / CPU) and **Google Compute Engine (GCE)** (CUDA 12).
- **Framework Rule:** `dm-haiku` is deprecated/maintenance-only (retained internally by upstream AP Novo / AF3). Write all new neural or molecular-graph modules in `jaximus-prime` using **Flax NNX (`flax.nnx`)**.
- **Data-Structure & Optimization Roadmap:** Stereoelectronics-infused molecular graphs (`arXiv:2408.04520`) in Flax NNX and a weight-free **AlphaEvolve** optimization harness/client over CC0 1.0 wwPDB structures (exploratory spatial/volumetric threads live solely in [literature/references.md](./literature/references.md)). Do not scaffold post-M1 directories prematurely unless requested.

## Governance, Terminology & Legal Guardrails
- **Governance Prerequisite:** Autonomous agents must obey [governance/legal-adherence.md](./governance/legal-adherence.md) (`GATE-02`, `.gitignore` weight exclusions, and zero-weight CI constraints) before modifying `scripts/` or `pyproject.toml`.
- **Party & Directory Naming:** Never use `third_party/` for Google/DeepMind or external upstream clones; store SHA-pinned checkouts in git-ignored `upstream/`.
- **Manual Gate `GATE-02`:** Downloading AP Novo or AF3-LA weights is blocked indefinitely unless/until work is conducted under an eligible non-commercial organizational affiliation (university, non-profit research institute, or government body) or written permission from Google; `jaximus-prime` intentionally omits weight-download scripts. Keep all repo CI/unit tests 100% weight-free using Apache 2.0 code, CC0 1.0 wwPDB fixtures, and synthetic payloads.
- **Zero Restricted Commits:** Never commit model weights, checkpoints, `.bin.zst` archives, restricted AP Novo Outputs, or `upstream/` clones (enforced by `.gitignore` and `tests/test_governance_guards.py`). Instead, cite canonical URLs in Markdown.
- **License Headers & PRs:** Include the Apache 2.0 header (`Copyright 2026 Brian J Karlberg`) on new `.py` and `.sh` files, follow `jaximus-prime`'s repo-root [CONTRIBUTING.md](./CONTRIBUTING.md) (4-part AI-assisted code/doc disclosure in PRs; upstream patches follow `google-deepmind/alphaprotein-novo/CONTRIBUTING.md`), and use formal terminology e.g. **Build Verification Test (BVT)**.

## Size & Maintenance Budget
- Keep this file **strictly within 2–8 KB** (40–150 lines; hard tool-chain caps are ~32 KiB).
- Store detailed architecture, target states, legal matrices, and errata in `docs/`, `governance/`, and `literature/`.

## Navigation & State Files
- **Index & Log:** [index.md](./index.md) and [log.md](./log.md) — update whenever files or milestones change.
- **Governance:** [governance/legal-adherence.md](./governance/legal-adherence.md).
- **Architecture:** [docs/control-plane-architecture.md](./docs/control-plane-architecture.md).
- **Literature:** [literature/references.md](./literature/references.md).
