"""Chapter 2 - Forward-difference U-shaped total error for f'(1), f=exp."""
import numpy as np

def forward_diff_error():
    f = np.exp
    x0, exact = 1.0, np.exp(1.0)
    print(f"{'h':>10} {'approx':>20} {'abs error':>14}")
    for k in range(1, 18):
        h = 10.0 ** (-k)
        approx = (f(x0 + h) - f(x0)) / h
        print(f"{h:10.1e} {approx:20.12f} {abs(approx - exact):14.3e}")

if __name__ == "__main__":
    forward_diff_error()
