"""Chapter 12 - 2-D transient conduction (FTCS), vectorized NumPy.
Exact: exp(-2 pi^2 t) sin(pi x) sin(pi y) on [0,1]^2, alpha=1."""
import numpy as np, time

def solve_2d(N=201, r=0.2, steps=4000):
    x = np.linspace(0.0, 1.0, N)
    X, Y = np.meshgrid(x, x, indexing='ij')
    T = np.sin(np.pi * X) * np.sin(np.pi * Y)
    for _ in range(steps):
        T[1:-1, 1:-1] = T[1:-1, 1:-1] + r * (
            T[2:, 1:-1] + T[:-2, 1:-1] +
            T[1:-1, 2:] + T[1:-1, :-2] - 4.0 * T[1:-1, 1:-1])
    return X, Y, T

if __name__ == "__main__":
    N, r, steps, alpha = 201, 0.2, 4000, 1.0
    dx = 1.0 / (N - 1); dt = r * dx * dx
    t0 = time.perf_counter(); X, Y, T = solve_2d(N, r, steps); t1 = time.perf_counter()
    tfin = steps * dt
    ex = np.exp(-2 * alpha * np.pi**2 * tfin) * np.sin(np.pi * X) * np.sin(np.pi * Y)
    print(f"NumPy time={(t1-t0)*1000:8.1f} ms  L2={np.sqrt(np.mean((T-ex)**2)):.4e}  tfin={tfin:.5f}")
