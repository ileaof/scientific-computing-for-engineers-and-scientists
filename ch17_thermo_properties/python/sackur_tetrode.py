"""Chapter 17 - Sackur-Tetrode absolute entropy of a monatomic gas.
Validates argon: S(298.15 K, 1 bar) ~ 154.8 J/mol/K."""
import numpy as np
kB=1.380649e-23; h=6.62607015e-34; NA=6.02214076e23; R=NA*kB; amu=1.66053906660e-27

def sackur_tetrode(m, T, p):
    lam = (2*np.pi*m*kB*T/h**2)**1.5
    return R*(np.log(lam*kB*T/p) + 2.5)

if __name__ == "__main__":
    for name, M in [("Ar", 39.948), ("He", 4.0026), ("Ne", 20.180)]:
        S = sackur_tetrode(M*amu, 298.15, 1e5)
        print(f"{name}: S(298.15 K, 1 bar) = {S:.2f} J/mol/K")
    print("(NIST argon standard molar entropy ~154.8 J/mol/K)")
