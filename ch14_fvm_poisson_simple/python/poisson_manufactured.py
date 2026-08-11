"""Chapter 14 - 2-D pressure Poisson, manufactured solution, observed order 2.
lap(p) = -2 pi^2 sin(pi x) sin(pi y),  exact p = sin(pi x) sin(pi y)."""
import numpy as np
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve

def solve(N):
    x = np.linspace(0, 1, N); h = x[1] - x[0]
    exact = lambda X, Y: np.sin(np.pi * X) * np.sin(np.pi * Y)
    X, Y = np.meshgrid(x, x, indexing='ij')
    b = -2 * np.pi**2 * np.sin(np.pi * X) * np.sin(np.pi * Y)
    idx = lambda i, j: i * N + j
    A = lil_matrix((N * N, N * N)); rhs = np.zeros(N * N)
    for i in range(N):
        for j in range(N):
            k = idx(i, j)
            if i in (0, N - 1) or j in (0, N - 1):
                A[k, k] = 1.0; rhs[k] = exact(x[i], x[j])
            else:
                A[k, k] = -4 / h**2
                A[k, idx(i+1, j)] = A[k, idx(i-1, j)] = 1 / h**2
                A[k, idx(i, j+1)] = A[k, idx(i, j-1)] = 1 / h**2
                rhs[k] = b[i, j]
    p = spsolve(csr_matrix(A), rhs).reshape(N, N)
    return np.sqrt(np.mean((p - exact(X, Y))**2))

if __name__ == "__main__":
    print("2-D Poisson (manufactured) refinement:"); prev = None
    for N in [11, 21, 41, 81]:
        e = solve(N)
        print(f"  N={N:3d} L2={e:.3e}" + (f" p={np.log2(prev/e):.2f}" if prev else ""))
        prev = e
