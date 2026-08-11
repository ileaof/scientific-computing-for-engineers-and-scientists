"""Chapter 10 - BTCS (order 1) and Crank-Nicolson (order 2) temporal
self-convergence at fixed space."""
import numpy as np

alpha = 1.0; tfinal = 0.02; N = 201
dx = 1.0 / (N - 1); x = np.linspace(0, 1, N)

def cn(nsteps):
    dt = tfinal / nsteps; r = alpha * dt / dx**2; n = N - 2
    A = np.zeros((n, n)); B = np.zeros((n, n))
    for i in range(n):
        A[i, i] = 1 + r; B[i, i] = 1 - r
        if i > 0:     A[i, i-1] = -r/2; B[i, i-1] = r/2
        if i < n-1:   A[i, i+1] = -r/2; B[i, i+1] = r/2
    Ainv = np.linalg.inv(A); Ti = np.sin(np.pi * x[1:-1]).copy()
    for _ in range(nsteps): Ti = Ainv @ (B @ Ti)
    return Ti

def btcs(nsteps):
    dt = tfinal / nsteps; r = alpha * dt / dx**2; n = N - 2
    A = np.zeros((n, n))
    for i in range(n):
        A[i, i] = 1 + 2*r
        if i > 0:   A[i, i-1] = -r
        if i < n-1: A[i, i+1] = -r
    Ainv = np.linalg.inv(A); Ti = np.sin(np.pi * x[1:-1]).copy()
    for _ in range(nsteps): Ti = Ainv @ Ti
    return Ti

def selfconv(method, name):
    ref = method(5120); print(name); prev = None
    for ns in [10, 20, 40, 80, 160]:
        e = np.sqrt(np.mean((method(ns) - ref)**2))
        print(f"  nsteps={ns:3d} err={e:.3e}" + (f" p={np.log2(prev/e):.2f}" if prev else ""))
        prev = e

if __name__ == "__main__":
    selfconv(cn, "Crank-Nicolson (expect order 2):")
    selfconv(btcs, "BTCS / implicit Euler (expect order 1):")
