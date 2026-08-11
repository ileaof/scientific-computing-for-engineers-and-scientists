// Chapter 6 - 1-D transient heat FTCS. Build: g++ -O3 -march=native -std=c++20 ftcs_1d.cpp -o ftcs_1d
#include <vector>
#include <cmath>
#include <cstdio>
#include <chrono>

int main() {
    const int N = 2000; const double alpha = 1.0, r = 0.4;
    const double dx = 1.0 / (N - 1), dt = r * dx * dx;
    const long steps = 20000;
    std::vector<double> T(N), Tn(N, 0.0);
    for (int i = 0; i < N; ++i) T[i] = std::sin(M_PI * i * dx);
    auto t0 = std::chrono::high_resolution_clock::now();
    for (long s = 0; s < steps; ++s) {
        for (int i = 1; i < N - 1; ++i)
            Tn[i] = T[i] + r * (T[i + 1] - 2.0 * T[i] + T[i - 1]);
        Tn[0] = 0.0; Tn[N - 1] = 0.0;
        std::swap(T, Tn);
    }
    auto t1 = std::chrono::high_resolution_clock::now();
    double tfin = steps * dt, l2 = 0.0;
    for (int i = 0; i < N; ++i) {
        double ex = std::exp(-alpha * M_PI * M_PI * tfin) * std::sin(M_PI * i * dx);
        l2 += (T[i] - ex) * (T[i] - ex);
    }
    l2 = std::sqrt(l2 / N);
    printf("C++   time=%8.1f ms  L2=%.3e  tfin=%.5f\n",
           std::chrono::duration<double, std::milli>(t1 - t0).count(), l2, tfin);
}
