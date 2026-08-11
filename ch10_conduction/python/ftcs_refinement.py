"""Chapter 10 - FTCS transient conduction spatial order (fixed r)."""
import numpy as np

alpha = 1.0; tfinal = 0.02

def ftcs(N, r=0.4):
    dx = 1.0 / (N - 1); dt = r * dx * dx
    x = np.linspace(0, 1, N); T = np.sin(np.pi * x)
    nsteps = int(round(tfinal / dt)); dt = tfinal / nsteps
    r = alpha * dt / dx**2
    for _ in range(nsteps):
        T[1:-1] = T[1:-1] + r * (T[2:] - 2*T[1:-1] + T[:-2]); T[0]=0; T[-1]=0
    ex = np.exp(-np.pi**2 * tfinal) * np.sin(np.pi * x)
    return np.sqrt(np.mean((T - ex)**2))

if __name__ == "__main__":
    print("FTCS spatial refinement (r=0.4):"); prev = None
    for N in [11, 21, 41, 81, 161]:
        e = ftcs(N)
        print(f"  N={N:3d} L2={e:.3e}" + (f" p={np.log2(prev/e):.2f}" if prev else ""))
        prev = e
