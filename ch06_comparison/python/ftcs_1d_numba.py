"""Chapter 6 - 1-D transient heat, FTCS, Numba-compiled loop."""
import numpy as np, time
from numba import njit

@njit
def solve_numba(T, r, steps):
    N = T.size
    Tn = T.copy()
    for _ in range(steps):
        for i in range(1, N - 1):
            Tn[i] = T[i] + r * (T[i + 1] - 2.0 * T[i] + T[i - 1])
        Tn[0] = 0.0; Tn[N - 1] = 0.0
        T, Tn = Tn, T
    return T

if __name__ == "__main__":
    N, r, steps, alpha = 2000, 0.4, 20000, 1.0
    dx = 1.0 / (N - 1); dt = r * dx * dx
    x = np.linspace(0.0, 1.0, N)
    solve_numba(np.sin(np.pi * x).copy(), r, 5)  # warm up JIT
    t0 = time.perf_counter()
    T = solve_numba(np.sin(np.pi * x).copy(), r, steps)
    t1 = time.perf_counter()
    tfin = steps * dt
    ex = np.exp(-alpha * np.pi**2 * tfin) * np.sin(np.pi * x)
    print(f"Numba time={(t1-t0)*1000:8.1f} ms  L2={np.sqrt(np.mean((T-ex)**2)):.3e}")
