#!/usr/bin/env bash
# Copyright 2026 Brian J Karlberg
# Licensed under the Apache License, Version 2.0
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
APNOVO_PY="${REPO_ROOT}/.venv-apnovo/bin/python"
LIGANDMPNN_PY="${REPO_ROOT}/.venv-ligandmpnn/bin/python"
MANIFEST_SRC="${REPO_ROOT}/configs/manifests/kemp_bvt_manifest.json"
RUN_DIR="${REPO_ROOT}/runs/kemp_bvt"

usage() {
  cat <<'EOF'
Usage: ./scripts/run_kemp_bvt.sh [--validate-only | --run-pipeline | -h | --help]

Modes:
  (default), --validate-only   Run weight-free Kemp eliminase BVT manifest validation (exits 0).
  --run-pipeline               Validate manifest, verify GATE-02 weights exist, and execute
                               the 4-stage AP Novo pipeline (exits 2 while GATE-02 is held).
  -h, --help                   Show this help message and exit 0.
EOF
}

MODE="validate-only"
if [[ $# -gt 1 ]]; then
  echo "ERROR: Expected at most one flag." >&2
  usage >&2
  exit 1
elif [[ $# -eq 1 ]]; then
  case "$1" in
    --validate-only)
      MODE="validate-only"
      ;;
    --run-pipeline)
      MODE="run-pipeline"
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "ERROR: Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
fi

echo "==> Validating Kemp eliminase Build Verification Test (BVT) manifest"
"${APNOVO_PY}" -c "from jaximus_prime.manifest import load_manifest; m = load_manifest('${MANIFEST_SRC}'); print('Validated suite:', m.evaluation.suite, 'states:', [s.name for s in m.folding.states])"

if [[ "${MODE}" == "validate-only" ]]; then
  echo "==> Weight-free BVT manifest validation succeeded (pass --run-pipeline only when GATE-02 is satisfied)."
  exit 0
fi

APN_WEIGHTS="${REPO_ROOT}/models/apnovo_generator/generator.bin.zst"
AF3_WEIGHTS="${REPO_ROOT}/models/af3_la/af3_leaving_atom.bin.zst"

if [[ ! -f "${APN_WEIGHTS}" || ! -f "${AF3_WEIGHTS}" ]]; then
  echo "GATE-02: Model weights are not present (blocked indefinitely unless conducted under an eligible non-commercial organizational affiliation or written permission from Google; see governance/legal-adherence.md)." >&2
  exit 2
fi

mkdir -p "${RUN_DIR}/manifest_staging"
cp "${MANIFEST_SRC}" "${RUN_DIR}/manifest_staging/kemp_bvt_manifest.json"
cp "${REPO_ROOT}/upstream/alphaprotein-novo/examples/kemp_eliminase/set1_tsa_top20_E_S_X_tsa-310.cif" \
   "${RUN_DIR}/manifest_staging/set1_tsa_top20_E_S_X_tsa-310.cif"

export LIGANDMPNN_DIR="${REPO_ROOT}/upstream/ligandmpnn"
export LIGANDMPNN_PYTHON="${LIGANDMPNN_PY}"

echo "==> Executing 4-stage Kemp eliminase BVT (output -> runs/kemp_bvt/output)"
"${APNOVO_PY}" "${REPO_ROOT}/upstream/alphaprotein-novo/run_pipeline.py" \
  --manifest="${RUN_DIR}/manifest_staging/kemp_bvt_manifest.json" \
  --output_dir="${RUN_DIR}/output" \
  --apn_model_dir="${REPO_ROOT}/models/apnovo_generator" \
  --af3_model_dir="${REPO_ROOT}/models/af3_la" \
  --ligandmpnn_dir="${LIGANDMPNN_DIR}" \
  --ligandmpnn_python="${LIGANDMPNN_PYTHON}"
