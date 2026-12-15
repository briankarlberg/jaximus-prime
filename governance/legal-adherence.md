# Legal & License Adherence — `jaximus-prime`

**Status:** Governance baseline established (`2026-12-02`)  
**Scope:** Non-commercial personal research software engineering (RSE) portfolio demonstrating systems control-plane design for computational protein/enzyme design and scientific ML.

> *Note: This document records engineering compliance controls, upstream license boundaries, and verifiable provenance for human review. It is not formal legal advice.*

---

## 1. Party Definitions & Directory Naming Discipline

In contract and open-source licensing law (Apache 2.0 §§1 and 4(d), the Google Individual Contributor License Agreement, and AP Novo WEIGHTS_TERMS_OF_USE.md Preamble and §2(3)):
- **First Party:** `Brian J Karlberg` (author and maintainer of `jaximus-prime`, GitHub `briankarlberg`).
- **Second Party:** Direct licensor / counterparty on an executed agreement (`Google LLC` under the Google Individual CLA and Apache 2.0 / Terms agreements).
- **Third Party:** External entities outside a given First-to-Second-Party bilateral agreement (e.g., `dauparas/LigandMPNN` under the MIT License).

Accordingly, `jaximus-prime` does **not** label Google/DeepMind or external repositories as `third_party/`. SHA-pinned local checkouts live in a git-ignored **`upstream/`** directory organized by engineering dependency role.

---

## 2. Individual & Employer Separation Posture

- **Hardware & Account Isolation:** All `jaximus-prime` development runs exclusively on personal hardware (Apple Silicon) under personal GitHub/Google accounts, maintained with 100% separation from commercial employer systems, accounts, data, and working hours.
- **Google Individual CLA (`GATE-01`):** Executed on `2026-12-02` under personal GitHub/Google identity strictly as an individual (`KIND_INDIVIDUAL`), never on behalf of a commercial employer.
- **No Commercial Rights Conveyed:** Consistent with `WEIGHTS_PROHIBITED_USE_POLICY.md` §1.3, no commercial organization holds or acquires rights in any `jaximus-prime` artifact or upstream model asset.
- **Clean-Room Authorship & Zero Upstream File Redistribution:** Although the author is currently employed by a commercial organization, all `jaximus-prime` development is conducted 100% independently off-hours on personal hardware with zero employer nexus, data, funding, or rights conveyed. While upstream Python source code in `google-deepmind/alphaprotein-novo` is licensed under Apache 2.0 without non-commercial restrictions, `jaximus-prime` adopts a strict **Zero Upstream File Redistribution** posture: local upstream checkouts remain git-ignored in `upstream/`, zero files from `alphaprotein-novo` (or `alphafold3` / `LigandMPNN`) are committed or pushed to `jaximus-prime`, and 100% of tracked Python code in `src/jaximus_prime/` consists of original clean-room wrappers, schemas, and data structures authored by Brian J Karlberg.

---

## 3. Asset, License & Eligibility Matrix

| Asset / Component | Governing License / Terms | Eligibility & Control-Plane Posture in `jaximus-prime` |
|---|---|---|
| **`jaximus-prime` Control Plane** (`src/`, `tests/`, `scripts/`, `docs/`) | **Apache 2.0** (`LICENSE`, `NOTICE`) | Original work by Brian J Karlberg; includes Apache 2.0 Section 4(d) attributions in `NOTICE`. |
| **`google-deepmind/alphaprotein-novo` Source & Inference Code** | **Apache 2.0** | Per upstream `README.md` (*Licensing & Disclaimer*), software (`*.py`, `pyproject.toml`) is **Apache 2.0** (inspected locally in git-ignored `upstream/` for weight-free clean-room schema/wrapper alignment; **never redistributed** in `jaximus-prime`), whereas pre-computed repository outputs (e.g., `examples/dehp_esterase_partial_diffusion/GDM_DEHP_0176.cif`) are governed by `OUTPUT_TERMS_OF_USE.md` (non-commercial organization restricted; **never copied or used**) and other non-code materials are **CC-BY 4.0** (not redistributed). Upstream contributions follow [`CONTRIBUTING.md`](https://github.com/google-deepmind/alphaprotein-novo/blob/main/CONTRIBUTING.md). |
| **`google-deepmind/alphafold3` Source & Inference Code (`build_data`)** | **Apache 2.0** | **DEFERRED (Post-Milestone 1).** Software is Apache 2.0 while weights and outputs carry separate non-commercial organization terms; active AF3 integration is omitted from Milestone 1 and deferred for future weight-free local inspection under the same `.gitignore` boundary. |
| **AP Novo Model Parameters** (`generator.bin.zst`, `547 MB`) | [`WEIGHTS_TERMS_OF_USE.md`](https://github.com/google-deepmind/alphaprotein-novo/blob/main/WEIGHTS_TERMS_OF_USE.md) (`2026-10-05`) & [`WEIGHTS_PROHIBITED_USE_POLICY.md`](https://github.com/google-deepmind/alphaprotein-novo/blob/main/WEIGHTS_PROHIBITED_USE_POLICY.md) | **BLOCKED (`GATE-02`).** Restricted strictly to non-commercial use by, or on behalf of, eligible **non-commercial organizations** (`WEIGHTS_PROHIBITED_USE_POLICY.md` Part 1 §§1.1–1.3; Part 2 §4 express authorization by Google). Unaccepted and never downloaded while `GATE-02` is held; never committed or redistributed. |
| **AlphaFold 3 / AF3-LA Model Parameters** (`af3_leaving_atom.bin.zst`, `1.02 GB`) | [`alphafold3/WEIGHTS_TERMS_OF_USE.md`](https://github.com/google-deepmind/alphafold3/blob/main/WEIGHTS_TERMS_OF_USE.md) (`2024-11-09`) & [`WEIGHTS_PROHIBITED_USE_POLICY.md`](https://github.com/google-deepmind/alphafold3/blob/main/WEIGHTS_PROHIBITED_USE_POLICY.md) | **BLOCKED (`GATE-02`).** Near-identical non-commercial organization boilerplate (Google LLC & Isomorphic Labs); governs AF3-LA weights used for covalent intermediates. Unaccepted and never downloaded while `GATE-02` is held; never committed or redistributed. |
| **AP Novo & AF3 Outputs** (`01_generation`–`03_folded` `.cif` / visual representations) | [`AP Novo OUTPUT_TERMS_OF_USE.md`](https://github.com/google-deepmind/alphaprotein-novo/blob/main/OUTPUT_TERMS_OF_USE.md) & [`AF3 OUTPUT_TERMS_OF_USE.md`](https://github.com/google-deepmind/alphafold3/blob/main/OUTPUT_TERMS_OF_USE.md) | Restricted to authorized non-commercial use; never used to train/fine-tune/distill competing *de novo* protein/enzyme or structure-prediction models; requires conspicuous notice + citation if distributed. |
| **`dauparas/LigandMPNN` Code & Weights** (`ligandmpnn_v_32_030_25.pt`) | **MIT License** | Permitted for individual research and control-plane benchmarking; weights kept in git-ignored `upstream/ligandmpnn/model_params/`. Cite Dauparas et al. (2022, 2023). |
| **wwPDB Core Archive Structures** (`tests/fixtures/*.cif`) | **CC0 1.0 Universal** | Public domain dedication; safe to commit as test fixtures and bundle in any future public demo. |
| **AlphaEvolve & Stereoelectronics Graphs** *(Secondary Priority)* | Upstream project/paper terms | Legalities and citation requirements tracked in `literature/references.md` prior to code integration. |

---

## 4. Recorded Manual Checkpoints & Human-in-the-Loop Gates

1. **`GATE-01 [COMPLETED 2026-12-02]` — Google Individual CLA & Employer Separation:**
   - Signed Google Individual CLA under personal GitHub/Google identity; confirmed 100% personal hardware, cloud account, and off-hours separation from commercial employment.
2. **`GATE-02 [BLOCKED INDEFINITELY — NON-COMMERCIAL ORG GATE]` — Pre-Weight Eligibility Gate:**
   - Under `WEIGHTS_TERMS_OF_USE.md` (*Key Things to Know* and Preamble organizational authority confirmation) and `WEIGHTS_PROHIBITED_USE_POLICY.md` (Part 1 §§1.1–1.2 and Part 2 §4), Model Parameters and Output are restricted strictly to non-commercial use by, or on behalf of, eligible non-commercial organizations (universities, non-profit organizations and research institutes, educational, journalism, and government bodies). Because the maintainer currently has no active non-commercial organizational affiliation (and is employed in a separate capacity by a commercial organization, even though `jaximus-prime` is 100% independent personal portfolio work), the organizational authority representation cannot be made and no weights or restricted outputs are requested, accepted, downloaded, or executed.
   - `jaximus-prime` intentionally omits weight-download scripts while `GATE-02` is held. Downloading `./models/apnovo_generator/generator.bin.zst` and `./models/af3_la/af3_leaving_atom.bin.zst` is blocked indefinitely unless/until work is conducted under an eligible non-commercial organizational affiliation (university, non-profit research institute, or government body) or written permission from Google.
   - All public repository unit and governance tests (`pytest`) run **100% weight-free** using Apache 2.0 schemas, CC0 wwPDB fixtures, and synthetic evaluation payloads.
3. **`GATE-03 [ACTIVE WORKFLOW]` — Portfolio & Upstream PR Discipline:**
   - Every PR on `jaximus-prime` follows the repo-root [`CONTRIBUTING.md`](../CONTRIBUTING.md) and [`.github/pull_request_template.md`](../.github/pull_request_template.md) (separate from upstream [`google-deepmind/alphaprotein-novo/CONTRIBUTING.md`](https://github.com/google-deepmind/alphaprotein-novo/blob/main/CONTRIBUTING.md), which governs any future patch PR submitted upstream).
   - Required controls: scoped feature branches, automated CI checks (`.github/workflows/ci.yml`), manual human code review, manual test verification, and a **4-part AI-Assisted Development Disclosure** in the PR description: (1) AI tools/models used, (2) scope of AI-drafted or refactored changes, (3) manual human review attestation, and (4) non-hallucinated test/CI verification evidence.
   - *Optional Cross-AI Review:* For governance, compliance, or core control-plane changes, an independent review by a second, distinct AI model or unprimed review session is recommended to catch confirmation bias or policy contradictions. Cross-AI review never replaces mandatory human review, and git-ignored proprietary documents must never be pasted into external AI tools.
4. **Hard Technical & Biosecurity Guardrails:**
   - Zero weights, checkpoints, or restricted outputs committed to Git (`.gitignore` + `tests/test_governance_guards.py`).
   - 100% *in silico* computational scope; no wet-lab synthesis, clinical/diagnostic claims, or competing model training/distillation on restricted Outputs. Upstream weight terms remain unaccepted while `GATE-02` is held.
