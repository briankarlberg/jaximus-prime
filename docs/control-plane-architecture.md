# Control-Plane Architecture — `jaximus-prime`

## 1. Control-Plane Data Layer vs. Compute Data Plane

In a scientific ML pipeline, separating the **control-plane data layer** from the **compute data plane** prevents ad-hoc shell scripts and untyped JSON dictionaries from breaking reproducibility across local development and cloud accelerators:

| Layer | Responsibility | Implementation in `jaximus-prime` |
|---|---|---|
| **Control-Plane Data Layer** *(Owned & tested in `src/jaximus_prime/`)* | Typed manifest & motif grammar validation (`Pydantic v2`), deterministic 3-stage RNG seed lineage, SHA-256 input/config provenance, `.gitignore` / restricted-asset compliance verification, and typed multi-state (`apo` vs. `holo`) evaluation aggregation. | `manifest.py`, `seeds.py`, `artifacts.py`, `evaluation.py`, tested weight-free via `pytest`. |
| **Compute / Execution Plane** *(Invoked on Apple Silicon or GCE when `GATE-02` is cleared)* | Diffusion backbone/sequence co-generation (`run_generator.py`), optional sequence redesign (`run_ligandmpnn.py`), AF3-LA multi-state folding (`run_alphafold.py`), and geometric scoring (`evaluate_design.py`). | Local git-ignored `upstream/alphaprotein-novo` + `upstream/ligandmpnn` via opt-in `scripts/` (zero upstream code redistributed). |

---

## 2. Framework Stack: JAX, Flax NNX, Tokamax & PyTorch Boundary

### Why JAX + Flax NNX (and Replacing Legacy Haiku)
- **Upstream Runtime:** Both `google-deepmind/alphaprotein-novo` and `google-deepmind/alphafold3` pin `jax==0.10.2` (`jax-mps==0.10.11` override on Apple Silicon `darwin/arm64`; `jax[cuda12]==0.10.2` on Linux GCE), `flax`, and `tokamax==0.0.12`.
- **`dm-haiku` Status:** DeepMind placed `dm-haiku` in maintenance-only mode in favor of **Flax (`flax.nnx`)**. Upstream `alphaprotein-novo` and `alphafold3` still import `dm-haiku==0.0.17` internally to load their pretrained parameter trees, so `.venv-apnovo` retains `dm-haiku` solely as an upstream runtime dependency. **All new JAX neural or graph modules written in `jaximus-prime` use `Flax NNX` (`flax.nnx`) exclusively.**
- **`Tokamax` (`tokamax==0.0.12`):** Google DeepMind's library of fused XLA/Pallas/Triton kernels (attention, triangular multiplicative updates, layer norms) used across AF3 and AP Novo, providing automatic pure-JAX fallbacks so the exact same Python code executes on macOS Apple Silicon (`jax-mps` / CPU) and GCE NVIDIA GPUs (CUDA 12).

### PyTorch Substitution Analysis (`Stage 2: LigandMPNN`)
75% of the AP Novo pipeline (`run_generator.py`, `run_alphafold.py`, `evaluate_design.py`) is **already 100% PyTorch-free**. PyTorch appears only in optional **Stage 2 (`run_ligandmpnn.py`)**, which executes `dauparas/LigandMPNN` in a separate Python subprocess (`CUDA_VISIBLE_DEVICES=""` CPU mode):

1. **Immediate 100%-JAX Mode:** Set `"resequence": {"enabled": false}` in a manifest; AP Novo's JAX diffusion generator natively co-generates complete sequences alongside 3D backbones.
2. **Benchmark-Faithful Baseline (Milestone 1):** Maintain an isolated Python 3.11 `.venv-ligandmpnn` environment (filtering Linux-only `nvidia-*-cu12` / `triton` wheels from upstream `requirements.txt` on macOS) so `kemp_eliminase` and the 6 Example Design Campaigns reproduce the DeepMind preprint protocol identically.
3. **Future Control-Plane Upgrade:** Because `LigandMPNN` is **MIT-licensed** and compact (~2–3M parameters), its `.pt` checkpoints can be converted to `safetensors` and loaded into a pure **Flax NNX** message-passing module in `jaximus-prime`, eliminating the cross-interpreter subprocess boundary. *(TensorFlow is legacy for biomolecular GNNs relative to JAX/Flax NNX and is not targeted.)*

---

## 3. Tiered Compute Execution (Apple Silicon → GCE)

- **Local Tier (Apple Silicon, `darwin/arm64`):** Lightweight control-plane validation and weight-free `pytest` suite (`jax` / `flax`) by default; optional `--with-upstream-local` environment bootstrap for `alphafold3` C++20 `build_data` (`ccd.msgpack`) and `LigandMPNN` CPU parity; short-trajectory (`num_sampling_steps: 50`) Build Verification Tests (`kemp_bvt_manifest.json`) gated behind `GATE-02`.
- **Cloud Tier (Google Compute Engine, Linux `x86_64` + CUDA 12 GPUs):** Full `num_sampling_steps: 1000` Example Design Campaigns (200+ designs × 5–7 folding states × 5 AF3 seeds). Note that AP Novo sets `unpaired_msa=''`, `paired_msa=''`, and `templates=[]` in `run_alphafold.py`, so neither local nor GCE nodes require the ~600 GB AF3 MSA genetic databases.

---

## 4. Data-Structure & Optimization Extension Roadmap (Post-Milestone 1)

- **Stereoelectronics-Infused Molecular Graphs (`arXiv:2408.04520`):** Modular `Flax NNX` (`flax.nnx`) graph PyTree representation layer capturing directed donor–acceptor orbital interactions (lone pairs into $\sigma^* / \pi^*$ antibonding orbitals and hyperconjugation) with a clean 2D-to-3D swap-in interface for catalytic transition-state geometry.
- **AlphaEvolve Optimization Harness & Server Client:** Weight-free evaluation contract and control-plane adapter submitting algorithmic data-structure kernels (XLA sequence/motif bucketing heuristics, spatial-index & motif-interval solvers, and stereoelectronic active-site preorganization scoring functions) to an external **AlphaEvolve** evolutionary loop evaluated strictly on CC0 1.0 wwPDB structures.
