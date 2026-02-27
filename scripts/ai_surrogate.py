"""
ai_surrogate.py
AI surrogate modeling for multiphysics simulation (regression/classification)
"""
import numpy as np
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

def ai_surrogate_predict(xv, yv, env):
    # Stub: returns synthetic prediction for demonstration
    prediction = 0.5 * np.sin(np.pi * xv) * np.cos(np.pi * yv)
    return prediction

def save_results(prediction, outdir):
    os.makedirs(outdir, exist_ok=True)
    np.save(os.path.join(outdir, 'ai_prediction.npy'), prediction)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI surrogate modeling for multiphysics simulation")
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

    # AI surrogate prediction (stub)
    prediction = ai_surrogate_predict(xv, yv, env)
    print(f"Prediction: min={np.min(prediction):.4e}, max={np.max(prediction):.4e}")

    save_results(prediction, args.output)
    print(f"AI surrogate modeling complete. Results saved to {args.output}")

    # Visualization
    import matplotlib.pyplot as plt
    plt.figure(figsize=(6,4))
    plt.title('AI Surrogate Prediction')
    cp = plt.contourf(xv, yv, prediction, cmap='cividis')
    plt.colorbar(cp, label='Prediction')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.tight_layout()
    plt.savefig(f"{args.output}/ai_surrogate_results.png")
    plt.show()
