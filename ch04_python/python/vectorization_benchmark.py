"""Chapter 4 - Vectorized NumPy vs explicit Python loop."""
import numpy as np, time

if __name__ == "__main__":
    n = 5_000_000
    x = np.linspace(0.0, 10.0, n)
    t0 = time.perf_counter()
    s_loop = 0.0
    for xi in x:
        s_loop += np.sin(xi) ** 2
    t_loop = time.perf_counter() - t0
    t0 = time.perf_counter()
    s_vec = np.sum(np.sin(x) ** 2)
    t_vec = time.perf_counter() - t0
    print(f"loop: {s_loop:.6f} in {t_loop:.3f} s")
    print(f"vec : {s_vec:.6f} in {t_vec:.3f} s")
    print(f"speedup: {t_loop / t_vec:.1f}x")
