// Chapter 1 - Harmonic sum. Build: g++ -O2 -std=c++20 harmonic_sum.cpp -o harmonic_sum
#include <cstdint>
#include <iostream>

double harmonic_sum(std::int64_t n) {
    double total = 0.0;
    for (std::int64_t k = 1; k <= n; ++k)
        total += 1.0 / static_cast<double>(k);
    return total;
}

int main() {
    std::cout.precision(12);
    std::cout << "harmonic(1e6) = " << harmonic_sum(1'000'000) << '\n';
}
