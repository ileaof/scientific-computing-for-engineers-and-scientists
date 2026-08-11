"""Chapter 8 - Centered difference and the complex-step derivative."""
import numpy as np

def centered(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)

def complex_step(f, x, h):
    return np.imag(f(x + 1j * h)) / h

if __name__ == "__main__":
    exact = np.e
    print("Centered difference:")
    prev = None
    for k in range(1, 8):
        h = 10.0 ** (-k)
        e = abs(centered(np.exp, 1.0, h) - exact)
        print(f"  h=1e-{k} err={e:.3e}" + (f" ratio={prev/e:.1f}" if prev else ""))
        prev = e
    print("Complex-step at h=1e-200:", abs(complex_step(np.exp, 1.0, 1e-200) - exact))
