"""Chapter 18 - StatThermoSci core: diatomic Cp(T) reference."""
import numpy as np
R = 8.314462618

def cp_diatomic(T, theta_vib):
    x = theta_vib / T
    cv_vib = R * x**2 * np.exp(x) / (np.exp(x) - 1.0)**2
    return 1.5*R + R + cv_vib + R

if __name__ == "__main__":
    for T in [298.15, 500, 1000, 2000]:
        print(f"Python  T={T:7.2f}  Cp={cp_diatomic(T,3374.0):.4f}")
