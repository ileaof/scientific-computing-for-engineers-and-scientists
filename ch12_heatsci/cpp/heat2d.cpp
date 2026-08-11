// Chapter 12 - 2-D transient conduction FTCS (row-major, inner loop over j).
// Build: g++ -O3 -march=native -std=c++20 heat2d.cpp -o heat2d
#include <vector>
#include <cmath>
#include <cstdio>
#include <chrono>

int main() {
    const int N = 201; const double alpha = 1.0, r = 0.2, pi = M_PI;
    const double dx = 1.0 / (N - 1), dt = r * dx * dx;
    const long steps = 4000;
    std::vector<double> T((size_t)N * N), Tn((size_t)N * N, 0.0);
    auto id = [&](int i, int j){ return (size_t)i * N + j; };
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) T[id(i, j)] = std::sin(pi*i*dx) * std::sin(pi*j*dx);
    auto t0 = std::chrono::high_resolution_clock::now();
    for (long s = 0; s < steps; ++s) {
        for (int i = 1; i < N - 1; ++i)
            for (int j = 1; j < N - 1; ++j)
                Tn[id(i,j)] = T[id(i,j)] + r * (T[id(i+1,j)] + T[id(i-1,j)]
                              + T[id(i,j+1)] + T[id(i,j-1)] - 4.0 * T[id(i,j)]);
        std::swap(T, Tn);
    }
    auto t1 = std::chrono::high_resolution_clock::now();
    double tfin = steps * dt, l2 = 0.0;
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) {
            double ex = std::exp(-2*alpha*pi*pi*tfin) * std::sin(pi*i*dx) * std::sin(pi*j*dx);
            l2 += (T[id(i,j)] - ex) * (T[id(i,j)] - ex);
        }
    l2 = std::sqrt(l2 / ((double)N * N));
    printf("C++   time=%8.1f ms  L2=%.4e  tfin=%.5f\n",
           std::chrono::duration<double, std::milli>(t1 - t0).count(), l2, tfin);
}
