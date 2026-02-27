"""
utils.py
Utility functions for mesh, plotting, and data handling
"""
import numpy as np
import matplotlib.pyplot as plt
import meshio
# ...existing code for utilities...

def plot_field(x, y, field, title="Field", cmap="viridis"):
    import matplotlib.pyplot as plt
    plt.figure()
    cp = plt.contourf(x, y, field, cmap=cmap)
    plt.colorbar(cp)
    plt.title(title)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()

def load_json(path):
    """Load a JSON file and return the data."""
    import json
    with open(path, 'r') as f:
        return json.load(f)
