"""Chapter 8 - Runge phenomenon vs cubic spline (prints max error)."""
import numpy as np
from scipy.interpolate import CubicSpline

def runge(x):
    return 1.0 / (1.0 + 25.0 * x**2)

if __name__ == "__main__":
    xf = np.linspace(-1, 1, 401)
    yf = runge(xf)
    for npts in [11, 21]:
        x = np.linspace(-1, 1, npts); y = runge(x)
        coef = np.polyfit(x, y, npts - 1)         # high-degree polynomial
        poly_err = np.max(np.abs(np.polyval(coef, xf) - yf))
        spl_err = np.max(np.abs(CubicSpline(x, y)(xf) - yf))
        print(f"npts={npts:2d}  poly max err={poly_err:.3e}  spline max err={spl_err:.3e}")
