"""Chapter 9 - Stiff problem dy/dt=-100y: explicit vs implicit Euler."""
import numpy as np

if __name__ == "__main__":
    print("exact y(1) =", np.exp(-100))
    for h in [0.03, 0.01]:
        n = int(1 / h); y = 1.0
        for _ in range(n): y = y + h * (-100 * y)
        print(f"explicit Euler h={h}: y(1)={y:.3e}  "
              f"{'BLOWS UP' if abs(y) > 1 else 'stable'}")
    for h in [0.03, 0.10]:
        n = int(1 / h); y = 1.0
        for _ in range(n): y = y / (1 + 100 * h)
        print(f"implicit Euler h={h}: y(1)={y:.3e}  stable")
