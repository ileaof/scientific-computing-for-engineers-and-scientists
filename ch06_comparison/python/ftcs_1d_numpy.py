"""Chapter 6 - 1-D transient heat, FTCS, vectorized NumPy.
Problem: [0,1], alpha=1, T0=sin(pi x), Dirichlet 0. Exact e^{-pi^2 t} sin(pi x)."""
import numpy as np, time

def solve_numpy(N=2000, r=0.4, steps=20000):
    x = np.linspace(0.0, 1.0, N)
    T = np.sin(np.pi * x)
    for _ in range(steps):
        T[1:-1] = T[1:-1] + r * (T[2:] - 2.0 * T[1:-1] + T[:-2])
        T[0] = 0.0; T[-1] = 0.0
    return x, T

if __name__ == "__main__":
    N, r, steps, alpha = 2000, 0.4, 20000, 1.0
    dx = 1.0 / (N - 1); dt = r * dx * dx
    t0 = time.perf_counter(); x, T = solve_numpy(N, r, steps); t1 = time.perf_counter()
    tfin = steps * dt
    ex = np.exp(-alpha * np.pi**2 * tfin) * np.sin(np.pi * x)
    l2 = np.sqrt(np.mean((T - ex)**2))
    print(f"NumPy time={(t1-t0)*1000:8.1f} ms  L2={l2:.3e}  tfin={tfin:.5f}")
