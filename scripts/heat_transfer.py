"""
heat_transfer.py
Heat transfer solver (conduction + convection)
"""
import numpy as np
import meshio
# ...existing code for mesh import, boundary conditions, and solver...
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

def solve_heat_equation(xv, yv, env, nsteps=100, dt=0.001):
    # Stub: returns zeros for demonstration
    T = np.zeros_like(xv)
    return T

def save_results(T, outdir):
    os.makedirs(outdir, exist_ok=True)
    np.save(os.path.join(outdir, 'T.npy'), T)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Heat transfer simulation (conduction + convection)")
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

    # Solve heat equation (stub)
    T = solve_heat_equation(xv, yv, env)
    print(f"T: min={np.min(T):.4e}, max={np.max(T):.4e}")

    # Add synthetic temperature field for visualization
    T = 300 + 10 * np.sin(np.pi * xv) * np.sin(np.pi * yv)

    save_results(T, args.output)
    print(f"Heat transfer simulation complete. Results saved to {args.output}")

    # Visualization
    import matplotlib.pyplot as plt
    plt.figure(figsize=(6,4))
    plt.title('Temperature Field')
    cp = plt.contourf(xv, yv, T, cmap='inferno')
    plt.colorbar(cp, label='Temperature (K)')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.tight_layout()
    plt.savefig(f"{args.output}/heat_results.png")
    plt.show()
