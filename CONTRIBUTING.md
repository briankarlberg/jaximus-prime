# Contributing to `jaximus-prime`

This guide governs contributions to **`jaximus-prime`** (`briankarlberg/jaximus-prime`).

> **Scope & Upstream Distinction:** Rules in this file apply strictly to `jaximus-prime` (`src/`, `tests/`, `scripts/`, `docs/`, `governance/`). Any future patches submitted upstream to `google-deepmind/alphaprotein-novo` must follow upstream [`google-deepmind/alphaprotein-novo/CONTRIBUTING.md`](https://github.com/google-deepmind/alphaprotein-novo/blob/main/CONTRIBUTING.md) and require an executed Google CLA (`GATE-01`).

---

## 1. Branching, Licensing & Governance Guardrails

1. **Scoped Feature Branches:** Develop all changes on dedicated feature/milestone branches and merge into `main` via Pull Request after `Control-Plane CI` (`.github/workflows/ci.yml`) passes.
2. **Apache 2.0 License Headers:** Include the repository Apache 2.0 header (`Copyright 2026 Brian J Karlberg`) at the top of every new `.py` and `.sh` file.
3. **Zero Restricted Commits (`GATE-02`):** Never commit model weights, checkpoints, `.bin.zst` archives, restricted AP Novo/AF3 outputs, or `upstream/` clones. Keep `jaximus-prime` 100% free of weight-download scripts while `GATE-02` is held.
4. **Framework & Testing Standards:** Write new data structure or optimization code in `Flax NNX` (`flax.nnx`) rather than deprecated `dm-haiku`. All PRs must pass the weight-free test suite (`pytest -v`).
5. **Clean-Room Authorship & Zero Upstream File Redistribution:** Do not vendor, copy, or commit source files, example manifests, or structure files from `google-deepmind/alphaprotein-novo`, `google-deepmind/alphafold3`, or `dauparas/LigandMPNN` into `jaximus-prime`. Keep all upstream clones strictly inside git-ignored `upstream/`, and ensure all committed code in `src/jaximus_prime/` and `tests/` is 100% original Apache 2.0 work (`Copyright 2026 Brian J Karlberg`) tested against CC0 1.0 wwPDB fixtures or synthetic payloads.

---

## 2. AI-Assisted Code & Documentation Policy (`GATE-03`)

AI coding assistants and LLMs are permitted for drafting code, tests, documentation, and PR descriptions provided every PR meets these requirements:

1. **Tools / Models Used:** Explicitly name the AI tool(s) and model(s) used in the PR description.
2. **Scope of AI Assistance:** Identify which files, modules, tests, or documents were AI-drafted or AI-refactored versus human-authored.
3. **Manual Human Review Attestation:** Confirm that a human maintainer manually reviewed the complete diff, architecture claims, and governance statements before opening or merging the PR.
4. **Non-Hallucinated Verification Evidence:** Report only commands actually executed and results directly observed (e.g., exact `.venv-apnovo/bin/pytest -v` pass counts and green GitHub Actions CI status). Never fabricate or extrapolate test outputs.

### Optional Cross-AI Review
- For high-impact changes (governance/legal policy updates, compliance guards, or core control-plane schemas), an **optional independent review** using a second, distinct AI model or unprimed review session is recommended to reduce confirmation bias and catch subtle inconsistencies.
- Cross-AI review **never replaces mandatory human review** or automated test execution.
- **Data Boundary:** Never paste git-ignored local or proprietary documents into external AI services.

---

## 3. Pre-PR Verification Checklist

Before opening a Pull Request to `main`:
- [ ] `.venv-apnovo/bin/pytest -v` passes with zero skipped or failing governance tests.
- [ ] `bash -n scripts/*.sh` exits `0`.
- [ ] `git status --short` contains no restricted binaries, local virtualenvs, or `.DS_Store` files.
- [ ] The `.github/pull_request_template.md` sections—including **AI-Assisted Development Disclosure**—are completed accurately.
