"""Chapter 23 - Python reads the Fortran stream binary (cross-language exchange)."""
import numpy as np

if __name__ == "__main__":
    a = np.fromfile('data.bin', dtype=np.float64)
    print("Python read:", a)     # expect sqrt(1..5): 1, 1.41421356, 1.73205081, 2, 2.23606798
