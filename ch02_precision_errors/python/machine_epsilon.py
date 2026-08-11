"""Chapter 2 - Machine epsilon (double and single)."""
import numpy as np

if __name__ == "__main__":
    print("eps float64:", np.finfo(np.float64).eps)
    print("eps float32:", np.finfo(np.float32).eps)
    print("0.1 + 0.2   :", repr(0.1 + 0.2), "== 0.3 ?", 0.1 + 0.2 == 0.3)
