# Legal & License Adherence — `jaximus-prime`

**Status:** Pre-installation governance gate completed (`2026-11-30`)  
**Scope:** Non-commercial personal engineering portfolio demonstrating systems control-plane design for computational protein/enzyme design and scientific ML.

> *Note: This document records engineering compliance controls and a structured technical reading of upstream terms. It is not formal legal advice.*

---

## 1. Upstream Sources Reviewed

Prior to installing or requesting any AlphaProtein Novo assets, the following upstream terms were reviewed in full:

- **Repository (Apache 2.0 Code):** [`google-deepmind/alphaprotein-novo`](https://github.com/google-deepmind/alphaprotein-novo)
- **Model Parameters Terms of Use (Last Modified `2026-10-05`):** [`WEIGHTS_TERMS_OF_USE.md`](https://github.com/google-deepmind/alphaprotein-novo/blob/main/WEIGHTS_TERMS_OF_USE.md)
- **Referenced companion policies:** `WEIGHTS_PROHIBITED_USE_POLICY.md` and `OUTPUT_TERMS_OF_USE.md` (incorporated by reference in the Terms of Use).

---

## 2. Separation of Assets (Code vs. Weights vs. Outputs)

| Asset Class | Governing License / Terms | Control-Plane Posture in `jaximus-prime` |
|---|---|---|
| **AP Novo Generator Code** | Apache 2.0 | Permitted for inspection, wrapping, orchestration, and integration into custom JAX control-plane scripts. |
| **AP Novo Model Parameters (Weights)** | `WEIGHTS_TERMS_OF_USE.md` + `WEIGHTS_PROHIBITED_USE_POLICY.md` | **Gated.** Strictly non-commercial research by/on behalf of eligible non-commercial organizations. **Never committed, mirrored, or redistributed** in this repository or public buckets. |
| **AP Novo Output & Derived Output** (including LigandMPNN resequencing & visual representations) | `WEIGHTS_TERMS_OF_USE.md` + `OUTPUT_TERMS_OF_USE.md` | May only be generated under authorized access. Any shared/published Output or visualization must carry modification notices and link to `OUTPUT_TERMS_OF_USE.md`. |
| **Third-Party Pipeline Tools** (LigandMPNN, AlphaFold 3) | Respective upstream licenses / terms | Treated as independent compliance boundaries; AlphaFold 3 weights carry separate non-commercial restrictions and are never bundled here. |

---

## 3. Key Obligations & Control-Plane Guardrails

1. **Eligibility Gate (Pre-Download Check):**
   - `WEIGHTS_TERMS_OF_USE.md` restricts Model Parameters and Output to *non-commercial use by, or on behalf of, non-commercial organizations* (universities, non-profit research institutes, educational, journalism, and government bodies) and requires authorization to enter the terms on behalf of an organization.
   - **Action:** Because `jaximus-prime` is a personal non-commercial project on a public GitHub repository, **no AP Novo weights will be downloaded or executed** unless/until eligibility is confirmed or an authorized non-commercial affiliation applies. Until then, all control-plane work operates strictly against the **Apache 2.0** source code, synthetic/mock fixtures, and independently licensed open components.
2. **Zero Weight Redistribution:**
   - `.gitignore` explicitly blocks model weights, checkpoints, and parameter directories (`weights/`, `checkpoints/`, `model_params/`, `*.ckpt`, `*.safetensors`, `*.pt`, `*.pth`, `*.npz`, `*.pkl`).
   - GCE compute instances (when provisioned) must store any authorized weights in private, access-controlled storage—never in public GCS buckets or container images pushed to public registries.
3. **No Competing Model Training / Distillation:**
   - AP Novo Output (and Derived Output) must **never** be used to train, fine-tune, or distill ML models for *de novo* protein/enzyme design, biomolecular structure generation, or protein sequence design similar to AP Novo Generator.
   - Any stereoelectronics-infused molecular graph models or AlphaEvolve loops in this repo must be trained/evaluated strictly on independent public datasets or synthetic benchmarks, not on AP Novo Outputs.
4. **Biosafety, Clinical & Wet-Lab Boundary:**
   - This project is **100% computational (*in silico*)**. No wet-lab synthesis, expression, or biocatalysis is performed.
   - Assets are never used for clinical, diagnostic, or human therapeutic purposes, nor for any restricted domain under `WEIGHTS_PROHIBITED_USE_POLICY.md`.
5. **Attribution & Output Notice:**
   - Any public demonstration, benchmark, or visualization referencing AP Novo will cite the foundational paper (*Wu, Z. et al., "Designing enzymes for new-to-nature chemistry and non-natural substrates with AlphaProtein Novo"*) and attach required notices if any authorized Output is displayed.
6. **Terms Change Monitoring:**
   - Upstream terms may be updated by Google DeepMind (14 days' notice generally; immediate for legal/biosecurity updates). Re-check `WEIGHTS_TERMS_OF_USE.md` before any pipeline version bump.
