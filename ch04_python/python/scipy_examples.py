"""Chapter 4 - SciPy: linear solve and ODE integration."""
import numpy as np
from scipy import linalg, integrate

if __name__ == "__main__":
    A = np.array([[3.0, 1.0], [1.0, 2.0]])
    b = np.array([9.0, 8.0])
    x = linalg.solve(A, b)
    print("solution:", x, "residual:", np.linalg.norm(A @ x - b))

    sol = integrate.solve_ivp(lambda t, y: -2.0 * y, (0.0, 1.0), [1.0],
                              dense_output=True, rtol=1e-9, atol=1e-12)
    print("y(1) numeric:", sol.sol(1.0)[0], " exact:", np.exp(-2.0))
