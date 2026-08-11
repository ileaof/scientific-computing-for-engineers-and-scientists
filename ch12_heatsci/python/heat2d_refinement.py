"""Chapter 12 - 2-D FTCS spatial refinement (observed order ~2)."""
import numpy as np

def run(N, alpha=1.0, r=0.2, tfin=0.02):
    dx = 1.0/(N-1); dt = r*dx*dx; steps = int(round(tfin/dt)); dt = tfin/steps
    r = alpha*dt/dx**2
    x = np.linspace(0, 1, N); X, Y = np.meshgrid(x, x, indexing='ij')
    T = np.sin(np.pi*X) * np.sin(np.pi*Y)
    for _ in range(steps):
        T[1:-1,1:-1] = T[1:-1,1:-1] + r*(T[2:,1:-1]+T[:-2,1:-1]+T[1:-1,2:]+T[1:-1,:-2]-4*T[1:-1,1:-1])
    ex = np.exp(-2*alpha*np.pi**2*tfin) * np.sin(np.pi*X) * np.sin(np.pi*Y)
    return np.sqrt(np.mean((T-ex)**2))

if __name__ == "__main__":
    print("2-D FTCS spatial refinement:"); prev = None
    for N in [26, 51, 101, 201]:
        e = run(N)
        print(f"  N={N:3d} L2={e:.3e}" + (f" p={np.log2(prev/e):.2f}" if prev else ""))
        prev = e
