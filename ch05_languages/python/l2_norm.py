"""Chapter 5 - L2 (RMS) norm reference in NumPy."""
import numpy as np

def l2_norm(x):
    return np.sqrt(np.mean(np.asarray(x) ** 2))

if __name__ == "__main__":
    print(f"L2 = {l2_norm([1.0, 2.0, 3.0, 4.0]):.12f}")
