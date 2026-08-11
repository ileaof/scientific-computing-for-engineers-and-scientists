"""Chapter 2 - Observed order of the trapezoidal rule by refinement."""
import numpy as np

def trapezoid(f, a, b, n):
    x = np.linspace(a, b, n + 1)
    y = f(x)
    h = (b - a) / n
    return h * (0.5 * y[0] + y[1:-1].sum() + 0.5 * y[-1])

if __name__ == "__main__":
    exact = np.e - 1.0
    print(f"{'n':>6} {'error':>14} {'ratio':>8} {'order p':>9}")
    prev = None
    for n in [10, 20, 40, 80, 160, 320]:
        err = abs(trapezoid(np.exp, 0.0, 1.0, n) - exact)
        if prev is None:
            print(f"{n:6d} {err:14.3e} {'-':>8} {'-':>9}")
        else:
            ratio = prev / err
            print(f"{n:6d} {err:14.3e} {ratio:8.3f} {np.log2(ratio):9.3f}")
        prev = err
