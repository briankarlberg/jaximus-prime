## Summary
<!-- Describe the scope of this PR, why the changes are needed, and any key design decisions. -->

## Governance & Weight-Free Checklist
- [ ] Zero model weights, checkpoints, `.bin.zst` archives, nor restricted AP Novo/AF3 outputs are staged or committed (`GATE-02`).
- [ ] New `.py` / `.sh` files include the Apache 2.0 license header (`Copyright 2026 Brian J Karlberg`).
- [ ] `AGENTS.md` remains within the 2–8 KB budget (`test_agents_md_size_within_budget`).
- [ ] `Control-Plane CI` (`.github/workflows/ci.yml`) is green and all checks are weight-free.

## Verification Evidence
<!-- Record ONLY commands actually executed and output directly observed. Do not fabricate or extrapolate results. -->
- Local tests: `` (e.g., `.venv-apnovo/bin/pytest -v` — `X passed`)
- Shell syntax check: `` (e.g., `bash -n scripts/*.sh` — exit `0`)

## AI-Assisted Development Disclosure (`GATE-03` / `CONTRIBUTING.md`)
- **Tools / Models Used:** <!-- e.g., Antigravity IDE (<model>), or "None" -->
- **Scope of AI Assistance:** <!-- List files/sections drafted or refactored with AI assistance vs. human-directed -->
- [ ] **Manual Human Review Attestation:** I have manually reviewed the full diff, architecture claims, and governance text prior to opening/merging this PR.
- [ ] **Non-Hallucinated Test Evidence:** All reported test results above were directly observed after the final edit.
- [ ] *(Optional — recommended for governance/core changes)* **Independent Cross-AI Review Performed:** <!-- Model/tool used and findings resolved, or leave unchecked if not applicable -->
