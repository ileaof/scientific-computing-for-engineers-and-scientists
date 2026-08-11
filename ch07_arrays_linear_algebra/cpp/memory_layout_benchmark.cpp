// Chapter 7 - Row-major vs strided traversal of a matrix (cache effect).
// Build: g++ -O3 -march=native -std=c++20 memory_layout_benchmark.cpp -o memory_layout_benchmark
#include <vector>
#include <chrono>
#include <cstdio>

int main() {
    const int N = 8000;
    std::vector<double> A((size_t)N * N, 1.0);   // row-major: A[i*N + j]
    auto t0 = std::chrono::high_resolution_clock::now();
    double s1 = 0.0;
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) s1 += A[(size_t)i * N + j];   // contiguous
    auto t1 = std::chrono::high_resolution_clock::now();
    double s2 = 0.0;
    for (int j = 0; j < N; ++j)
        for (int i = 0; i < N; ++i) s2 += A[(size_t)i * N + j];   // stride N
    auto t2 = std::chrono::high_resolution_clock::now();
    double ms1 = std::chrono::duration<double, std::milli>(t1 - t0).count();
    double ms2 = std::chrono::duration<double, std::milli>(t2 - t1).count();
    printf("contiguous (inner j): %7.1f ms  sum=%.0f\n", ms1, s1);
    printf("strided    (inner i): %7.1f ms  sum=%.0f\n", ms2, s2);
    printf("slowdown factor: %.1fx\n", ms2 / ms1);
}
