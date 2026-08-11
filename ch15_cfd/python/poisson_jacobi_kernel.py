"""Chapter 15 - Streamfunction/pressure Poisson Jacobi kernel (CFD hotspot)."""
import numpy as np, time
if __name__ == "__main__":
    N, sweeps = 512, 2000; h = 1.0 / (N - 1)
    x = np.linspace(0, 1, N); X, Y = np.meshgrid(x, x, indexing='ij')
    b = np.sin(np.pi * X) * np.sin(np.pi * Y)
    def run():
        p = np.zeros((N, N))
        for _ in range(sweeps):
            p[1:-1,1:-1] = 0.25*(p[2:,1:-1]+p[:-2,1:-1]+p[1:-1,2:]+p[1:-1,:-2]-h*h*b[1:-1,1:-1])
        return p
    ts = []
    for _ in range(5):
        t0 = time.perf_counter(); p = run(); ts.append((time.perf_counter()-t0)*1000)
    print(f"NumPy best-of-5: {min(ts):.1f} ms  p_mid={p[N//2,N//2]:.6e}")
