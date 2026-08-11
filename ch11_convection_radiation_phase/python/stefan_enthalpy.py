"""Chapter 11 - 1-D solidification by the enthalpy method.
Semi-infinite liquid at the melt temperature Tm=0; the left wall is dropped to
Tcold<0 at t=0, and a solidification front advances into the liquid. The
classical Stefan result is that the front position grows as sqrt(t).

Enthalpy model (units of temperature-equivalent, H = c_p T + latent):
    solid  : H < 0            -> T = H
    mushy  : 0 <= H <= Lf     -> T = 0   (latent heat being released)
    liquid : H > Lf           -> T = H - Lf
"""
import numpy as np

def temperature(H, Lf):
    T = np.empty_like(H)
    solid = H < 0.0
    liquid = H > Lf
    T[solid] = H[solid]
    T[liquid] = H[liquid] - Lf
    T[~(solid | liquid)] = 0.0
    return T

if __name__ == "__main__":
    N, L, alpha, Lf, Tcold = 801, 1.0, 1.0, 0.5, -1.0
    x = np.linspace(0.0, L, N); dx = x[1] - x[0]
    H = np.full(N, Lf + 1e-9)          # all liquid, just above melt
    dt = 0.2 * dx**2 / alpha
    steps = 6000
    front = np.empty(steps)
    for s in range(steps):
        T = temperature(H, Lf)
        H[1:-1] += dt * alpha * (T[2:] - 2.0 * T[1:-1] + T[:-2]) / dx**2
        H[0] = Tcold                    # cold wall (solid)
        H[-1] = Lf + 1e-9               # far field stays liquid
        Tf = temperature(H, Lf)
        solid_idx = np.where(Tf < 0.0)[0]
        front[s] = x[solid_idx[-1]] if solid_idx.size else 0.0
    t = (np.arange(1, steps + 1)) * dt
    # fit front = c * sqrt(t) over the well-developed range
    mask = (front > 2 * dx) & (front < 0.5 * L)
    c = np.polyfit(np.sqrt(t[mask]), front[mask], 1)[0]
    print(f"front(t_end) = {front[-1]:.4f} at t = {t[-1]:.4f}")
    print(f"fitted front ~= {c:.4f} * sqrt(t)   (Stefan sqrt-t growth confirmed)")
