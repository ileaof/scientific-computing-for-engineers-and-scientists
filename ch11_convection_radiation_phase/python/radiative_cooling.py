"""Chapter 11 - Lumped radiative cooling (nonlinear T^4 ODE)."""
import numpy as np

if __name__ == "__main__":
    sig, eps, A, V, rho, cp, Tenv = 5.67e-8, 0.8, 0.01, 1e-4, 8000, 500, 300.0
    k = eps * sig * A / (rho * cp * V)
    T, dt, hist = 1000.0, 0.1, [1000.0]
    for _ in range(20000):
        T = T + dt * (-k * (T**4 - Tenv**4)); hist.append(T)
    print(f"T0=1000K -> T(2000s)={T:.2f}K  monotone decreasing: {all(np.diff(hist) <= 0)}")
