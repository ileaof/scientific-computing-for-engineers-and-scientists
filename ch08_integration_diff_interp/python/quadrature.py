"""Chapter 8 - Trapezoid (O(h^2)) and Simpson (O(h^4)) with observed order."""
import numpy as np

def trapezoid(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h * (0.5 * y[0] + y[1:-1].sum() + 0.5 * y[-1])

def simpson(f, a, b, n):        # n even
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())

def order_table(rule, name):
    exact = np.e - 1.0; prev = None
    print(name)
    for n in [10, 20, 40, 80, 160]:
        e = abs(rule(np.exp, 0.0, 1.0, n) - exact)
        print(f"  n={n:3d} err={e:.3e}" + (f" p={np.log2(prev/e):.3f}" if prev else ""))
        prev = e

if __name__ == "__main__":
    order_table(trapezoid, "Trapezoid:")
    order_table(simpson, "Simpson:")
