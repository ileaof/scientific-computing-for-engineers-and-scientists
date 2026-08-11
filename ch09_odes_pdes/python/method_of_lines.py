"""Chapter 9 - Method of lines: 1-D heat via explicit Euler (FTCS) in time."""
import numpy as np

def solve(N=201, r=0.4, steps=2000):
    x = np.linspace(0, 1, N); T = np.sin(np.pi * x)
    for _ in range(steps):
        T[1:-1] = T[1:-1] + r * (T[2:] - 2*T[1:-1] + T[:-2]); T[0]=0; T[-1]=0
    return x, T

if __name__ == "__main__":
    N, r, steps = 201, 0.4, 2000
    dx = 1/(N-1); dt = r*dx*dx; tfin = steps*dt
    x, T = solve(N, r, steps)
    ex = np.exp(-np.pi**2 * tfin) * np.sin(np.pi * x)
    print(f"tfin={tfin:.5f}  L2={np.sqrt(np.mean((T-ex)**2)):.3e}")
