"""Chapter 7 - LU solve and Hilbert-matrix conditioning."""
import numpy as np
from scipy import linalg

if __name__ == "__main__":
    A = np.array([[3.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 3.0]])
    b = np.array([4.0, 6.0, 4.0])
    lu, piv = linalg.lu_factor(A)
    x = linalg.lu_solve((lu, piv), b)
    print("solution:", x, "residual:", np.linalg.norm(A @ x - b))

    for n in [4, 6, 8, 10]:
        H = np.array([[1.0 / (i + j + 1) for j in range(n)] for i in range(n)])
        xtrue = np.ones(n)
        xnum = np.linalg.solve(H, H @ xtrue)
        print(f"Hilbert n={n:2d}  cond={np.linalg.cond(H):.2e}  "
              f"max err={np.max(np.abs(xnum - xtrue)):.2e}")
