// Chapter 20 - OpenMP-parallel Jacobi stencil. Measures scaling with OMP_NUM_THREADS.
// Build: g++ -O3 -march=native -fopenmp -std=c++20 jacobi_openmp.cpp -o jacobi_openmp
// Run:   OMP_NUM_THREADS=2 ./jacobi_openmp
#include <vector>
#include <cmath>
#include <cstdio>
#include <chrono>
#include <omp.h>
int main() {
    const int N = 1024; const long sweeps = 500; const double h = 1.0 / (N - 1);
    std::vector<double> p((size_t)N*N, 0.0), pn((size_t)N*N, 0.0), b((size_t)N*N);
    auto id = [&](int i, int j){ return (size_t)i*N + j; };
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) b[id(i,j)] = std::sin(M_PI*i*h)*std::sin(M_PI*j*h);
    auto t0 = std::chrono::high_resolution_clock::now();
    for (long s = 0; s < sweeps; ++s) {
        #pragma omp parallel for
        for (int i = 1; i < N-1; ++i)
            for (int j = 1; j < N-1; ++j)
                pn[id(i,j)] = 0.25*(p[id(i+1,j)]+p[id(i-1,j)]+p[id(i,j+1)]+p[id(i,j-1)]-h*h*b[id(i,j)]);
        std::swap(p, pn);
    }
    auto t1 = std::chrono::high_resolution_clock::now();
    printf("threads=%d  time=%8.1f ms  p_mid=%.6e\n", omp_get_max_threads(),
           std::chrono::duration<double,std::milli>(t1-t0).count(), p[id(N/2,N/2)]);
}
