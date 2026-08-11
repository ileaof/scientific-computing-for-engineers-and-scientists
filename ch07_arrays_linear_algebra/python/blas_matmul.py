"""Chapter 7 - BLAS matmul (NumPy) vs pure-Python triple loop."""
import numpy as np, time

if __name__ == "__main__":
    n = 1500
    A = np.random.rand(n, n); B = np.random.rand(n, n)
    t0 = time.perf_counter(); C = A @ B; t1 = time.perf_counter()
    print(f"NumPy (BLAS) {n}x{n}: {(t1-t0)*1000:.1f} ms  ~{2*n**3/(t1-t0)/1e9:.1f} GFLOP/s")
