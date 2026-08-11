"""Chapter 4 - SymPy: heat-equation residual / manufactured source term."""
import sympy as sp

if __name__ == "__main__":
    x, alpha, t = sp.symbols('x alpha t', positive=True)
    T = sp.exp(-alpha * t) * sp.sin(sp.pi * x)
    residual = sp.diff(T, t) - alpha * sp.diff(T, x, 2)
    print("residual (source term needed):", sp.simplify(residual))
