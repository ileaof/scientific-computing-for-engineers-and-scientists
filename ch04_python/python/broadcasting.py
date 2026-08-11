"""Chapter 4 - Broadcasting a 2-D grid without loops."""
import numpy as np

if __name__ == "__main__":
    x = np.linspace(0, 1, 4)
    y = np.linspace(0, 2, 3)
    grid = x[:, None] + y[None, :]     # (4,1) + (1,3) -> (4,3)
    print("shape:", grid.shape)
    print(grid)
