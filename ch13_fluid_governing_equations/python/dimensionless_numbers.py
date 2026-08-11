"""Chapter 13 - Reynolds, Prandtl, Rayleigh numbers and flow classification."""

def reynolds(rho, U, L, mu): return rho * U * L / mu
def prandtl(mu, cp, k):      return mu * cp / k
def rayleigh(g, beta, dT, L, nu, alpha): return g * beta * dT * L**3 / (nu * alpha)

if __name__ == "__main__":
    # water in a pipe: rho=1000, U=1 m/s, L=0.05 m, mu=1e-3
    Re = reynolds(1000, 1.0, 0.05, 1e-3)
    print(f"water in pipe: Re = {Re:.0f}  -> {'turbulent' if Re > 2300 else 'laminar'}")
    # air: mu=1.8e-5, cp=1005, k=0.026
    print(f"air Prandtl: Pr = {prandtl(1.8e-5, 1005, 0.026):.3f}")
    Ra = rayleigh(9.81, 3.4e-3, 20.0, 0.1, 1.5e-5, 2.1e-5)
    print(f"heated air cavity: Ra = {Ra:.2e}")
