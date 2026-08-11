"""Chapter 2 - Unstable forward vs stable backward integral recurrence
I_n = int_0^1 x^n e^{x-1} dx,  I_n = 1 - n I_{n-1}."""
import numpy as np

def forward(n_max):
    I = np.empty(n_max + 1)
    I[0] = 1.0 - np.exp(-1.0)
    for n in range(1, n_max + 1):
        I[n] = 1.0 - n * I[n - 1]
    return I

def backward(n_max, n_start=60):
    I = np.zeros(n_start + 1)
    for n in range(n_start, 0, -1):
        I[n - 1] = (1.0 - I[n]) / n
    return I[:n_max + 1]

if __name__ == "__main__":
    fwd, bwd = forward(25), backward(25)
    for n in range(0, 26, 5):
        print(f"I[{n:2d}]  forward={fwd[n]: .6e}   backward={bwd[n]: .6e}")
