# jaximus-prime

**A systems control-plane engineering project for computational enzyme design, molecular ML representations, and spatial scientific visualization.**

`jaximus-prime` is a non-commercial personal engineering repository exploring how to orchestrate modern scientific AI components into a clean, reproducible, governance-first control plane—spanning local prototyping on Apple Silicon (**M4 MacBook Air**) and scalable cloud execution on **Google Compute Engine (GCE)**.

---

## Architecture & Planned Components

- **AlphaProtein Novo (AP Novo) Control Plane:** Custom **JAX wrappers and orchestration scripts** interfacing with the Apache 2.0 AP Novo pipeline architecture (with strict pre-download compliance gating for restricted model weights).
- **AlphaEvolve Integration:** Evolutionary search and optimization loops for pipeline heuristics, scoring harnesses, and wrapper automation.
- **Stereoelectronics-Infused Molecular Graphs:** Modular molecular ML representation layer (inspired by [arXiv:2408.04520](https://arxiv.org/pdf/2408.04520)), engineered for clean 2D-to-3D model swap-in.
- **Neuroengineering & Spatial Visualization:**
  - Exploring **neuroengineering applications of enzyme design** alongside **Google's [Neuroglancer](https://github.com/google/neuroglancer)** patterns for large-scale volumetric/spatial data inspection.
  - A companion **visionOS app** for interactive 3D spatial exploration of molecular graphs and biomolecular structures.
- **Tiered Compute Execution:**
  - **Local tier:** M4 MacBook Air for control-plane development, schema validation, lightweight JAX tests, and UI prototyping.
  - **Cloud tier:** Google Compute Engine (GCE) GPU/accelerator instances for heavy inference, conformational search, and large-scale graph workloads.

---

## Governance & Legal Adherence

Before installing or requesting any AlphaProtein Novo model parameters, this project explicitly documents and enforces compliance with upstream licensing and terms of use—separating Apache 2.0 source code from restricted non-commercial model weights and outputs.

See **[governance/legal-adherence.md](./governance/legal-adherence.md)** for the full compliance matrix, eligibility gate, and repository guardrails (`.gitignore` weight blocks, zero-redistribution policy, and computational-only boundaries).

---

## Repository Map

- [`AGENTS.md`](./AGENTS.md) — Agent guardrails and project conventions.
- [`index.md`](./index.md) — Living repository index.
- [`log.md`](./log.md) — Chronological engineering and milestone log.
- [`governance/legal-adherence.md`](./governance/legal-adherence.md) — Legal & license compliance controls.
- [`literature/references.md`](./literature/references.md) — Primary papers, policy frameworks, and technical references.
- [`archive/`](./archive/) — Historical notes from initial repository creation.
