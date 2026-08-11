"""Chapter 17 - Diatomic Cp(T): rigid rotor + harmonic oscillator (Einstein).
Validates nitrogen against NIST."""
import numpy as np
R = 8.314462618

def cp_diatomic(T, theta_vib):
    x = theta_vib / T
    cv_vib = R * x**2 * np.exp(x) / (np.exp(x) - 1.0)**2
    return 1.5*R + R + cv_vib + R          # trans + rot + vib + (Cp = Cv + R)

if __name__ == "__main__":
    theta_N2 = 3374.0
    nist = {298.15: 29.12, 500: 29.58, 1000: 32.70, 2000: 35.97}
    print(f"{'T(K)':>8}{'Cp calc':>10}{'NIST':>9}{'diff%':>8}")
    for T, kn in nist.items():
        c = cp_diatomic(T, theta_N2)
        print(f"{T:8.2f}{c:10.4f}{kn:9.2f}{100*(c-kn)/kn:8.2f}")
