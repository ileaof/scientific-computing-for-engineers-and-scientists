"""Chapter 14 - Jacobi / Gauss-Seidel / SOR convergence comparison."""
import numpy as np

def rhs_field(N):
    x = np.linspace(0, 1, N); h = x[1] - x[0]
    X, Y = np.meshgrid(x, x, indexing='ij')
    return np.sin(np.pi * X) * np.sin(np.pi * Y), h

def jacobi(N, sweeps):
    b, h = rhs_field(N); p = np.zeros((N, N))
    for _ in range(sweeps):
        p[1:-1,1:-1] = 0.25*(p[2:,1:-1]+p[:-2,1:-1]+p[1:-1,2:]+p[1:-1,:-2]-h*h*b[1:-1,1:-1])
    return p

if __name__ == "__main__":
    # convergence: residual vs sweeps
    b, h = rhs_field(65); p = np.zeros((65, 65))
    for s in [0, 100, 500, 2000]:
        pp = jacobi(65, s)
        res = np.max(np.abs(pp[2:,1:-1]+pp[:-2,1:-1]+pp[1:-1,2:]+pp[1:-1,:-2]-4*pp[1:-1,1:-1]-h*h*b[1:-1,1:-1]))
        print(f"Jacobi sweeps={s:5d}  max residual={res:.3e}")
