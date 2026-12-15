#!/usr/bin/env bash
# Copyright 2026 Brian J Karlberg
# Licensed under the Apache License, Version 2.0
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="${HOME}/.local/bin:/opt/homebrew/bin:${PATH}"

APNOVO_SHA="e7ce276cb4a1f68c2ba7d5aa793192cfcb4845c8"
LIGANDMPNN_SHA="26ec57ac976ade5379920dbd43c7f97a91cf82de"
WITH_UPSTREAM_LOCAL=0

usage() {
  cat <<'EOF'
Usage: ./scripts/setup_envs.sh [--with-upstream-local] [-h|--help]

Default (no flags):
  Creates .venv-apnovo (Python 3.12) and installs jax, flax, and -e ".[dev]"
  for clean-room control-plane development and weight-free pytest checks.
  Active AlphaFold 3 (build_data) and upstream editable installs are deferred.

Options:
  --with-upstream-local  Also clone SHA-pinned upstream repos into git-ignored
                         upstream/, install upstream/alphaprotein-novo + AF3
                         build_data, and set up .venv-ligandmpnn.
  -h, --help             Show this help message and exit.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --with-upstream-local)
      WITH_UPSTREAM_LOCAL=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "ERROR: Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

echo "==> Checking uv prerequisite"
if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi

echo "==> Creating primary environment: .venv-apnovo (Python 3.12)"
if [[ ! -d "${REPO_ROOT}/.venv-apnovo" ]]; then
  uv venv --python 3.12 "${REPO_ROOT}/.venv-apnovo"
fi

if [[ "${WITH_UPSTREAM_LOCAL}" -eq 0 ]]; then
  echo "==> Installing lightweight control-plane dependencies (jax, flax, .[dev])"
  uv pip install --python "${REPO_ROOT}/.venv-apnovo/bin/python" "jax" "flax" -e "${REPO_ROOT}[dev]"
  echo "==> Lightweight setup complete."
  echo "    Note: upstream/alphaprotein-novo, AlphaFold 3 (build_data), and .venv-ligandmpnn are deferred (use --with-upstream-local to opt in)."
  echo "    GATE-02: AP Novo and AF3-LA weights remain blocked indefinitely without eligible non-commercial organizational affiliation or written permission from Google."
  exit 0
fi

if ! command -v wget >/dev/null 2>&1; then
  SHIM_BIN="$(mktemp -d)"
  trap 'rm -rf "${SHIM_BIN}"' EXIT
  cat > "${SHIM_BIN}/wget" <<'SHIM'
#!/usr/bin/env bash
set -euo pipefail
url=""
out=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    -q|--quiet) shift ;;
    -O) out="$2"; shift 2 ;;
    *) url="$1"; shift ;;
  esac
done
if [[ -n "${out}" ]]; then
  curl -fsSL "${url}" -o "${out}"
else
  curl -fsSLO "${url}"
fi
SHIM
  chmod +x "${SHIM_BIN}/wget"
  export PATH="${SHIM_BIN}:${PATH}"
fi

mkdir -p "${REPO_ROOT}/upstream"

clone_pinned() {
  local url="$1"
  local dest="$2"
  local sha="$3"
  if [[ ! -d "${dest}/.git" ]]; then
    git clone "${url}" "${dest}"
  fi
  git -C "${dest}" fetch --all --tags
  git -C "${dest}" checkout "${sha}"
}

echo "==> Cloning SHA-pinned upstream repositories into upstream/ (git-ignored)"
clone_pinned "https://github.com/google-deepmind/alphaprotein-novo.git" "${REPO_ROOT}/upstream/alphaprotein-novo" "${APNOVO_SHA}"
clone_pinned "https://github.com/dauparas/LigandMPNN.git" "${REPO_ROOT}/upstream/ligandmpnn" "${LIGANDMPNN_SHA}"

echo "==> Installing upstream/alphaprotein-novo + AF3 build_data + .[dev] into .venv-apnovo"
if [[ "$(uname -s)" == "Darwin" && "$(uname -m)" == "arm64" ]]; then
  OVERRIDES_FILE="$(mktemp)"
  printf "jax-mps==0.10.11; sys_platform == 'darwin' and platform_machine == 'arm64'\n" > "${OVERRIDES_FILE}"
  uv pip install --python "${REPO_ROOT}/.venv-apnovo/bin/python" --override "${OVERRIDES_FILE}" -e "${REPO_ROOT}/upstream/alphaprotein-novo"
  rm -f "${OVERRIDES_FILE}"
else
  uv pip install --python "${REPO_ROOT}/.venv-apnovo/bin/python" -e "${REPO_ROOT}/upstream/alphaprotein-novo"
fi
uv pip install --python "${REPO_ROOT}/.venv-apnovo/bin/python" -e "${REPO_ROOT}[dev]"

echo "==> Compiling AlphaFold 3 chemical component data (build_data)"
if ! "${REPO_ROOT}/.venv-apnovo/bin/build_data"; then
  CIF_FILE="$(find "${REPO_ROOT}/.venv-apnovo" -name "components.cif" -print -quit || true)"
  if [[ -n "${CIF_FILE}" ]]; then
    export LIBCIFPP_DATA_DIR="$(dirname "${CIF_FILE}")"
    "${REPO_ROOT}/.venv-apnovo/bin/build_data"
  else
    echo "ERROR: build_data failed and components.cif could not be located." >&2
    exit 1
  fi
fi

echo "==> Creating LigandMPNN environment: .venv-ligandmpnn (Python 3.11)"
if [[ ! -d "${REPO_ROOT}/.venv-ligandmpnn" ]]; then
  uv venv --python 3.11 "${REPO_ROOT}/.venv-ligandmpnn"
fi

if [[ "$(uname -s)" == "Darwin" ]]; then
  # Filter Linux-only nvidia-*-cu12 and triton pins from upstream requirements.txt; keep ProDy/pkg_resources compatible setuptools<82
  uv pip install --python "${REPO_ROOT}/.venv-ligandmpnn/bin/python" \
    "torch>=2.2,<2.6" \
    "numpy>=1.26,<2.0" \
    "scipy>=1.12" \
    "biopython>=1.79" \
    "ProDy>=2.4.1" \
    "ml-collections>=0.1.1" \
    "dm-tree>=0.1.8" \
    "networkx>=3.2.1" \
    "filelock>=3.13.1" \
    "fsspec>=2024.3.1" \
    "Jinja2>=3.1.3" \
    "MarkupSafe>=2.1.5" \
    "mpmath>=1.3.0" \
    "pyparsing>=3.1.1" \
    "sympy>=1.12" \
    "typing_extensions>=4.10.0" \
    "setuptools<82"
else
  uv pip install --python "${REPO_ROOT}/.venv-ligandmpnn/bin/python" -r "${REPO_ROOT}/upstream/ligandmpnn/requirements.txt"
  uv pip install --python "${REPO_ROOT}/.venv-ligandmpnn/bin/python" "setuptools<82"
fi

echo "==> Fetching MIT-licensed LigandMPNN parameters into upstream/ligandmpnn/model_params"
(
  cd "${REPO_ROOT}/upstream/ligandmpnn"
  if [[ ! -f "./model_params/ligandmpnn_v_32_030_25.pt" ]]; then
    bash get_model_params.sh ./model_params
  fi
)

echo "==> Setup complete. GATE-02: AP Novo and AF3-LA weights are blocked indefinitely without eligible non-commercial organizational affiliation or written permission from Google."
