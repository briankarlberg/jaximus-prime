# Literature & Policy References — `jaximus-prime`

Curated primary papers, terms of use, policy frameworks, and technical references informing `jaximus-prime`.

---

## Primary Foundation: AlphaProtein Novo & AlphaFold 3

1. **AlphaProtein Novo Preprint (Wu et al., 2026):**
   - Wu, Z., Abramson, J., Frerix, T., et al. *"Designing enzymes for new-to-nature chemistry and non-natural substrates with AlphaProtein Novo."* `bioRxiv` (2026), DOI: [`10.64898/2026.10.01.756017`](https://www.biorxiv.org/content/10.64898/2026.10.01.756017v1).
   - **Supplemental Information (`media-1.pdf`):** [bioRxiv Supplemental PDF](https://www.biorxiv.org/content/biorxiv/early/2026/10/05/2026.10.01.756017/DC1/embed/media-1.pdf?download=true).
   - Repository & Governance: [`google-deepmind/alphaprotein-novo`](https://github.com/google-deepmind/alphaprotein-novo) (`LICENSE`, `CONTRIBUTING.md`, `WEIGHTS_TERMS_OF_USE.md`, `WEIGHTS_PROHIBITED_USE_POLICY.md`, `OUTPUT_TERMS_OF_USE.md`).

2. **AlphaFold 3 (Abramson et al., 2024):**
   - Abramson, J., Adler, J., Dunger, J., et al. *"Accurate structure prediction of biomolecular interactions with AlphaFold 3."* *Nature* **630**, 493–500 (2024). [`https://www.nature.com/articles/s41586-024-07487-w`](https://www.nature.com/articles/s41586-024-07487-w).
   - Repository & Governance: [`google-deepmind/alphafold3`](https://github.com/google-deepmind/alphafold3) (`LICENSE`, `WEIGHTS_TERMS_OF_USE.md`, `WEIGHTS_PROHIBITED_USE_POLICY.md`, `OUTPUT_TERMS_OF_USE.md`).

3. **LigandMPNN & ProteinMPNN (Dauparas et al., 2022–2023):**
   - Dauparas, J., Lee, G. R., Pecoraro, R., An, L., Anishchenko, I., Glasscock, C., & Baker, D. *"Atomic context-conditioned protein sequence design using LigandMPNN."* `bioRxiv` (2023). [`dauparas/LigandMPNN`](https://github.com/dauparas/LigandMPNN) (MIT License).
   - Dauparas, J., Anishchenko, I., Bennett, N., et al. *"Robust deep learning–based protein sequence design using ProteinMPNN."* *Science* **378**(6615), 49–56 (2022).

---

## AI & Science Policy

- **Google Public Policy — AI Policy Framework for Science:**  
  [`ai_policy_framework_science_en.pdf`](https://static.googleusercontent.com/media/publicpolicy.google/en//resources/ai_policy_framework_science_en.pdf) *(migrated from initial `app_domains.txt`)*.

---

## Secondary & Exploratory Research Threads

- **Stereoelectronics-Infused Molecular Graphs (CMU, Secondary Priority):**
  - Paper: [`arXiv:2408.04520`](https://arxiv.org/pdf/2408.04520) | Overview: [CMU MCS News (2025)](https://www.cmu.edu/mcs/news-events/2025/0605_machine-learning-quantum-chemical-insight.html).
  - Engineering note: prototype with a 2D representation model and design a clean swap-in interface for 3D stereoelectronic graphs.
- **AlphaEvolve (Google DeepMind, Secondary Priority):**
  - Server-accessed evolutionary algorithm/code discovery system for optimizing control-plane scoring heuristics and wrapper pipelines.
- **Spatial Computing & Volumetric Visualization (`Google Neuroglancer` & `visionOS` / `OpenUSD`):**
  - [`google/neuroglancer`](https://github.com/google/neuroglancer) — WebGL multi-scale chunked volumetric data viewer alongside `visionOS` (`RealityKit` / `OpenUSD`) spatial computing; exploratory downstream targets for serializing 3D biomolecular coordinate buffers, active-site pocket meshes, and volumetric grids strictly from CC0 1.0 wwPDB structures (zero bundled weights or restricted outputs).
- **Quantum Chemistry / Quantum ML & Biomolecular Condensates (Exploratory Notes `2026-12-02`):**
  - Google Quantum AI / quantum chemistry ML resources for high-accuracy electronic structure priors.
  - Biomolecular condensates (membraneless organelles / liquid-liquid phase separation, LLPS) as cytoplasmic compartments modulating local enzyme and substrate concentrations.
