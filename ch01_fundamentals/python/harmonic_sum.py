"""Chapter 1 - Harmonic sum H_N = sum_{k=1}^N 1/k.
Run: python3 harmonic_sum.py
"""

def harmonic_sum(n: int) -> float:
    total = 0.0
    for k in range(1, n + 1):
        total += 1.0 / k
    return total


if __name__ == "__main__":
    print(f"harmonic(1e6) = {harmonic_sum(1_000_000):.12f}")
