// Chapter 21 - SIMD vectorization effect on a stencil kernel.
// Build WITH SIMD:    g++ -O3 -march=native -std=c++20 vectorization_demo.cpp -o vec_simd
// Build WITHOUT SIMD: g++ -O3 -march=native -fno-tree-vectorize -std=c++20 vectorization_demo.cpp -o vec_novec
// Compare the two run times: the ratio is the SIMD speedup (~1.36x for this memory-bound stencil).
#include <vector>
#include <cmath>
#include <cstdio>
#include <chrono>
int main() {
    const int N = 1024; const long sweeps = 500; const double h = 1.0 / (N - 1);
    std::vector<double> p((size_t)N*N, 0.0), pn((size_t)N*N, 0.0), b((size_t)N*N);
    auto id = [&](int i, int j){ return (size_t)i*N + j; };
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) b[id(i,j)] = std::sin(M_PI*i*h)*std::sin(M_PI*j*h);
    auto t0 = std::chrono::high_resolution_clock::now();
    for (long s = 0; s < sweeps; ++s) {
        for (int i = 1; i < N-1; ++i)
            for (int j = 1; j < N-1; ++j)
                pn[id(i,j)] = 0.25*(p[id(i+1,j)]+p[id(i-1,j)]+p[id(i,j+1)]+p[id(i,j-1)]-h*h*b[id(i,j)]);
        std::swap(p, pn);
    }
    printf("%.1f ms\n", std::chrono::duration<double,std::milli>(
           std::chrono::high_resolution_clock::now() - t0).count());
}
