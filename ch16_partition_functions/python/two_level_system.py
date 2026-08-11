"""Chapter 16 - Two-level system: partition function and average energy vs T.
Levels 0 and epsilon; Z -> 1 as T->0, Z -> 2 as T->inf."""
import numpy as np
kB = 1.380649e-23

def partition(eps, T):
    return 1.0 + np.exp(-eps / (kB * T))

def avg_energy(eps, T):
    x = eps / (kB * T)
    return eps * np.exp(-x) / (1.0 + np.exp(-x))

if __name__ == "__main__":
    eps = 1e-21  # J, characteristic temperature ~72 K
    for T in [1, 10, 72, 300, 3000, 1e6]:
        print(f"T={T:8.0f} K   Z={partition(eps,T):.4f}   <E>/eps={avg_energy(eps,T)/eps:.4f}")
