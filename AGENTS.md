# AGENTS.md — jaximus-prime

Control-plane engineering instructions for AI coding agents working in `jaximus-prime`.

## Project Scope
- **Domain:** Systems control-plane engineering combining **AlphaProtein Novo (AP Novo)**, custom **JAX wrappers & scripts**, **AlphaEvolve**, **stereoelectronics-infused molecular graphs**, **Google Neuroglancer** / **neuroengineering applications of enzyme design**, and a **visionOS** visualization app.
- **Compute Tiers:** Develop and test lightweight control-plane logic locally on an **M4 MacBook Air**; design heavy inference, graph, and search workloads for clean offload to **Google Compute Engine (GCE)**.

## Governance & Legal Guardrails
- This is a non-commercial personal project; all AP Novo integration strictly adheres to upstream code/weight boundaries documented in [governance/legal-adherence.md](./governance/legal-adherence.md) (must be respected prior to any AP Novo install or weight download).
- **Never** commit model weights, checkpoints, credentials, or restricted AP Novo Outputs to this repository (enforced via `.gitignore`).
- **Never** design pipelines that train, fine-tune, or distill competing generative protein/enzyme models on AP Novo Outputs.

## Size & Maintenance Budget
- Keep this file **under 2–8 KB** (40–150 lines; hard tool-chain caps are ~32 KiB, but adherence degrades well before that).
- Put detailed specs, legal matrices, and literature notes in linked files or subdirectory `AGENTS.md` files.

## Navigation & State Files
- **Repository map:** [index.md](./index.md) — update when adding or reorganizing directories or modules.
- **Change & session log:** [log.md](./log.md) — append dated entries for milestones, architectural decisions, and structural changes.
- **Literature & policy:** [literature/references.md](./literature/references.md).

## Repository Conventions
- **Canonical repo:** `briankarlberg/jaximus-prime` at `/Users/briankarlberg/src/jaximus-prime`.
- **Git workflow:** Keep commits small, scoped, and descriptive; never rewrite published `main` history without explicit approval.
- **Engineering style:** Favor explicit schemas, clean 2D/3D model swap-in interfaces, reproducible configs, and strict separation between local dev mocks and GCE execution targets.
