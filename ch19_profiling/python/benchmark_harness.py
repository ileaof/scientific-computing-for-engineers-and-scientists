"""Chapter 19 - Reproducible benchmark harness: warm up, repeat, take best."""
import time, statistics

def benchmark(fn, repeats=5, warmup=1):
    for _ in range(warmup):
        fn()                                  # exclude one-time costs (JIT, cold cache)
    times = []
    for _ in range(repeats):
        t0 = time.perf_counter(); fn(); times.append(time.perf_counter() - t0)
    return {"best": min(times), "mean": statistics.mean(times),
            "median": statistics.median(times), "n": repeats}

if __name__ == "__main__":
    import numpy as np
    A = np.random.rand(800, 800)
    r = benchmark(lambda: A @ A, repeats=7)
    print(f"matmul 800x800: best={r['best']*1e3:.1f} ms  mean={r['mean']*1e3:.1f} ms  "
          f"median={r['median']*1e3:.1f} ms  (best-of-{r['n']})")
