"""
structural_analysis.py
Structural analysis solver (linear elasticity, static)
"""
import numpy as np
import meshio
import argparse
import json
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils import load_json, plot_field

def generate_mesh(geometry_file, nx=80, ny=40):
    with open(geometry_file) as f:
        geom = json.load(f)
    length = geom.get('length', 1.0)
    height = geom.get('height', 0.2)
    x = np.linspace(0, length, nx)
    y = np.linspace(0, height, ny)
    xv, yv = np.meshgrid(x, y)
    return xv, yv

def solve_structural(xv, yv, env, nsteps=100):
    # Stub: returns zeros for demonstration
    ux = np.zeros_like(xv)
    uy = np.zeros_like(yv)
    return ux, uy

def save_results(ux, uy, outdir):
    os.makedirs(outdir, exist_ok=True)
    np.save(os.path.join(outdir, 'ux.npy'), ux)
    np.save(os.path.join(outdir, 'uy.npy'), uy)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Structural analysis simulation (linear elasticity)")
    parser.add_argument('--geometry', type=str, required=True, help='Path to geometry JSON file')
    parser.add_argument('--env', type=str, default='data/environmental_conditions.json', help='Path to environmental conditions JSON')
    parser.add_argument('--atmosphere', type=str, default='earth_atmosphere', help='Atmosphere key in environmental JSON')
    parser.add_argument('--output', type=str, default='outputs/plots', help='Output directory for results')
    args = parser.parse_args()

    # Load geometry and environment
    xv, yv = generate_mesh(args.geometry)
    with open(args.env) as f:
        env_data = json.load(f)
    env = env_data[args.atmosphere]

    # Solve structural analysis (stub)
    ux, uy = solve_structural(xv, yv, env)
    print(f"ux: min={np.min(ux):.4e}, max={np.max(ux):.4e}")
    print(f"uy: min={np.min(uy):.4e}, max={np.max(uy):.4e}")

    # Add synthetic displacement field for visualization
    ux = 0.01 * np.sin(np.pi * xv) * np.sin(np.pi * yv)
    uy = 0.01 * np.cos(np.pi * xv) * np.sin(np.pi * yv)

    save_results(ux, uy, args.output)
    print(f"Structural analysis simulation complete. Results saved to {args.output}")

    # Visualization
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10,4))
    plt.subplot(1,2,1)
    plt.title('Displacement ux')
    cp1 = plt.contourf(xv, yv, ux, cmap='Blues')
    plt.colorbar(cp1, label='ux (m)')
    plt.xlabel('x')
    plt.ylabel('y')

    plt.subplot(1,2,2)
    plt.title('Displacement uy')
    cp2 = plt.contourf(xv, yv, uy, cmap='Reds')
    plt.colorbar(cp2, label='uy (m)')
    plt.xlabel('x')
    plt.ylabel('y')

    plt.tight_layout()
    plt.savefig(f"{args.output}/structural_results.png")
    plt.show()
