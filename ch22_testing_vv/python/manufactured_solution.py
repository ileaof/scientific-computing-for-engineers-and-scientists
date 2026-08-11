"""Chapter 22 - Method of Manufactured Solutions: verify a steady-conduction
solver recovers second order. -T'' = s(x), T(0)=T(1)=0.
Choose exact T=sin(pi x)  =>  s = pi^2 sin(pi x)."""
import numpy as np

def solve(N):
    x = np.linspace(0, 1, N); h = x[1] - x[0]
    s = np.pi**2 * np.sin(np.pi * x)          # manufactured source
    A = np.zeros((N, N)); b = np.zeros(N)
    A[0, 0] = 1; A[-1, -1] = 1
    for i in range(1, N - 1):
        A[i, i-1] = -1/h**2; A[i, i] = 2/h**2; A[i, i+1] = -1/h**2; b[i] = s[i]
    T = np.linalg.solve(A, b)
    return np.sqrt(np.mean((T - np.sin(np.pi * x))**2))

if __name__ == "__main__":
    print("MMS refinement (expect order 2):"); prev = None
    for N in [11, 21, 41, 81, 161]:
        e = solve(N)
        print(f"  N={N:3d} L2={e:.3e}" + (f" p={np.log2(prev/e):.2f}" if prev else ""))
        prev = e
