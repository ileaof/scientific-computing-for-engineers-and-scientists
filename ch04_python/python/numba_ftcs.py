"""Chapter 4 - Numba-compiled 1-D FTCS heat kernel."""
import numpy as np
from numba import njit

@njit
def heat_step(T, r, steps):
    n = T.size
    Tn = T.copy()
    for _ in range(steps):
        for i in range(1, n - 1):
            Tn[i] = T[i] + r * (T[i + 1] - 2.0 * T[i] + T[i - 1])
        Tn[0] = 0.0; Tn[n - 1] = 0.0
        T, Tn = Tn, T
    return T

if __name__ == "__main__":
    T0 = np.sin(np.linspace(0, np.pi, 201))
    T_final = heat_step(T0.copy(), 0.4, 500)
    print("max temperature after 500 steps:", T_final.max())
