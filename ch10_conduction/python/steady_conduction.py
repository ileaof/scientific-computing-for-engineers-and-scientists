"""Chapter 10 - 1-D steady conduction; centered difference is exact for the
linear profile (no source) to machine precision."""
import numpy as np

if __name__ == "__main__":
    N = 51; x = np.linspace(0, 1, N); dx = x[1] - x[0]
    Ta, Tb = 100.0, 20.0
    A = np.zeros((N, N)); b = np.zeros(N)
    A[0, 0] = 1; b[0] = Ta
    A[-1, -1] = 1; b[-1] = Tb
    for i in range(1, N - 1):
        A[i, i-1] = 1; A[i, i] = -2; A[i, i+1] = 1; b[i] = 0.0
    T = np.linalg.solve(A, b)
    exact = Ta + (Tb - Ta) * x
    print("max error vs exact linear profile:", np.max(np.abs(T - exact)))
