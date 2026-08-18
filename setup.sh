#!/usr/bin/env bash
# hospital-ai-carbon-footprint -- environment bootstrap (PROJECT.md Section 4)
#
# Run this from inside WSL, from the repo root:
#   chmod +x setup.sh && ./setup.sh
#
# What it does:
#   1. Installs uv if missing (strictly enforced environment manager, Section 4).
#   2. Creates/syncs the project-specific virtual environment from pyproject.toml.
#   3. Verifies the active Python executable path.
#   4. Registers a dedicated Jupyter kernel -- cross-project kernel usage is prohibited
#      (never select negawatt-bridge-med-ai's kernel for this project, or vice versa).
#   5. Smoke-tests polars / numpy / pyarrow.

set -euo pipefail

echo "== hospital-ai-carbon-footprint environment bootstrap =="
echo ""

if ! command -v uv &> /dev/null; then
    echo "-- uv not found. Installing (https://astral.sh/uv)... --"
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
fi

echo "-- uv version --"
uv --version
echo ""

echo "-- Syncing project-specific virtual environment (.venv) --"
uv sync
echo ""

echo "-- Verifying active Python executable --"
uv run python -c "import sys; print('Python executable:', sys.executable); print('Python version:', sys.version)"
echo ""

echo "-- Registering dedicated Jupyter kernel (no cross-project kernel usage) --"
uv run python -m ipykernel install --user --name hospital-ai-carbon-footprint --display-name "hospital-ai-carbon-footprint (uv)"
echo ""

echo "-- Smoke-testing core stack --"
uv run python -c "
import polars as pl
import numpy as np
import pyarrow
print('polars  ', pl.__version__)
print('numpy   ', np.__version__)
print('pyarrow ', pyarrow.__version__)
print()
print('Environment OK.')
"
echo ""

echo "-- Running project self-checks (tests/test_schemas.py) --"
uv run pytest -q
echo ""

echo "Setup complete. Next steps:"
echo "  1. uv run jupyter lab"
echo "     -- or select the 'hospital-ai-carbon-footprint (uv)' kernel in VS Code / your notebook client"
echo "  2. Open notebooks/01_carbon_footprint_calculation.ipynb"
echo "  3. Do NOT select the negawatt-bridge-med-ai kernel for this notebook, or vice versa -- the two"
echo "     projects' config modules must not leak into each other at runtime (PROJECT.md Section 4)."
