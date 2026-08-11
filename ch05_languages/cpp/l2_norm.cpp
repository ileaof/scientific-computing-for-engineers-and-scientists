// Chapter 5 - L2 (RMS) norm. Build: g++ -O2 -std=c++20 l2_norm.cpp -o l2_norm
#include <vector>
#include <cmath>
#include <numeric>
#include <iostream>

double l2_norm(const std::vector<double>& x) {
    double s = std::transform_reduce(x.begin(), x.end(), 0.0, std::plus<>(),
                                     [](double v){ return v * v; });
    return std::sqrt(s / static_cast<double>(x.size()));
}

int main() {
    std::vector<double> x{1.0, 2.0, 3.0, 4.0};
    std::cout.precision(12);
    std::cout << "L2 = " << l2_norm(x) << '\n';   // sqrt(30/4)
}
