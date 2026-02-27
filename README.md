# Multiphysics Simulation of Atmospheric and Surface Interactions

A fully integrated multiphysics simulation framework for modeling fluid flow (CFD), heat transfer, and material/structural response for surfaces exposed to aerospace or planetary atmospheric conditions. Includes AI surrogate modeling, visualization, documentation, and reproducible example scenarios.

## Features
- Fluid dynamics (Navier–Stokes, RANS)
- Heat transfer (conduction, convection, optional radiation)
- Structural/material analysis (linear elasticity, FEM)
- Optional AI surrogate modeling
- Visualization and reporting


## Installation

### Recommended: Use a Virtual Environment (macOS/Homebrew Python)

1. Create and activate a virtual environment:
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

### (Alternative) Conda Environment
If you use conda:
   ```sh
   conda create -n multiphysics_env python=3.11
   conda activate multiphysics_env
   pip install -r requirements.txt
   ```

## Usage
- Run CFD: `python scripts/fluid_dynamics.py --geometry data/wing_geometry.json`
- Run heat transfer: `python scripts/heat_transfer.py --mesh output_mesh.msh --material data/material_properties.json`
- Run structural analysis: `FreeFEM scripts/structural_analysis.edp`
- Train surrogate: `python scripts/surrogate_model.py --train data/training_dataset.csv`

See `docs/project_report.md` for scientific background, methods, and results.
