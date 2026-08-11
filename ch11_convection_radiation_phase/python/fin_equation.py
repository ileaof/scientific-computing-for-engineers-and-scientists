"""Chapter 11 - Fin (Robin) equation: first-order vs second-order tip BC.
Demonstrates that a first-order boundary caps the interior's second order."""
import numpy as np

L, m, Tb, Tinf = 0.1, 20.0, 100.0, 20.0

def analytic(x):
    return Tinf + (Tb - Tinf) * np.cosh(m * (L - x)) / np.cosh(m * L)

def solve(N, second_order_tip):
    x = np.linspace(0, L, N); dx = x[1] - x[0]
    A = np.zeros((N, N)); b = np.zeros(N)
    A[0, 0] = 1; b[0] = Tb
    for i in range(1, N - 1):
        A[i, i-1] = 1/dx**2; A[i, i] = -2/dx**2 - m**2; A[i, i+1] = 1/dx**2
        b[i] = -m**2 * Tinf
    if second_order_tip:                       # ghost node T[N]=T[N-2]
        A[N-1, N-2] = 2/dx**2; A[N-1, N-1] = -2/dx**2 - m**2; b[N-1] = -m**2 * Tinf
    else:                                       # first-order one-sided
        A[N-1, N-1] = 1; A[N-1, N-2] = -1; b[N-1] = 0
    return x, np.linalg.solve(A, b)

if __name__ == "__main__":
    for label, so in [("first-order tip", False), ("second-order ghost tip", True)]:
        print(label + ":"); prev = None
        for N in [11, 21, 41, 81, 161]:
            x, T = solve(N, so); e = np.sqrt(np.mean((T - analytic(x))**2))
            print(f"  N={N:3d} L2={e:.3e}" + (f" p={np.log2(prev/e):.2f}" if prev else ""))
            prev = e
