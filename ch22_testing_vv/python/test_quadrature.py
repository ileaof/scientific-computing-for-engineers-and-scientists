"""Chapter 22 - pytest example: value test AND observed-order test.
Run: pytest -q"""
import numpy as np

def trapezoid(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h * (0.5*y[0] + y[1:-1].sum() + 0.5*y[-1])

def test_trapezoid_value():
    assert abs(trapezoid(np.exp, 0, 1, 1000) - (np.e - 1)) < 1e-6

def test_trapezoid_order():
    e1 = abs(trapezoid(np.exp, 0, 1, 20) - (np.e - 1))
    e2 = abs(trapezoid(np.exp, 0, 1, 40) - (np.e - 1))
    assert abs(np.log2(e1 / e2) - 2.0) < 0.05     # second-order accuracy
