"""Chapter 9 - Explicit Euler (order 1) and RK4 (order 4) with observed order."""
import numpy as np

def euler(f, y0, t0, t1, n):
    h = (t1 - t0) / n; y = y0
    for _ in range(n): y = y + h * f(y)
    return y

def rk4(f, y0, t0, t1, n):
    h = (t1 - t0) / n; y = y0
    for _ in range(n):
        k1 = f(y); k2 = f(y + 0.5*h*k1); k3 = f(y + 0.5*h*k2); k4 = f(y + h*k3)
        y = y + h/6 * (k1 + 2*k2 + 2*k3 + k4)
    return y

if __name__ == "__main__":
    f = lambda y: -y; exact = np.exp(-1)
    for name, meth in [("Euler", euler), ("RK4", rk4)]:
        print(name + ":"); prev = None
        for n in [10, 20, 40, 80, 160]:
            e = abs(meth(f, 1.0, 0, 1, n) - exact)
            print(f"  n={n:3d} err={e:.3e}" + (f" p={np.log2(prev/e):.3f}" if prev else ""))
            prev = e
