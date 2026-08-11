"""Chapter 2 - Catastrophic cancellation in the quadratic formula."""
import numpy as np

if __name__ == "__main__":
    b, c = 1e8, 1.0
    naive = b - np.sqrt(b * b - c)          # subtracts nearly equal numbers
    stable = c / (b + np.sqrt(b * b - c))   # mathematically identical, no cancellation
    print(f"naive  = {naive:.6e}")
    print(f"stable = {stable:.6e}")
    print(f"exact ~= {c / (2 * b):.6e}")
