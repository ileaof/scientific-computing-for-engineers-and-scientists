// Chapter 30 - 2-D transient conduction kernel as a C-ABI shared library.
// Build: g++ -O3 -march=native -shared -fPIC heat2dlib.cpp -o libheat2d.so
#include <cstddef>
extern "C" void solve2d(double* T, double* Tn, int N, double r, long steps) {
    auto id = [&](int i, int j){ return (std::size_t)i*N + j; };
    for (long s = 0; s < steps; ++s) {
        for (int i = 1; i < N-1; ++i)
            for (int j = 1; j < N-1; ++j)
                Tn[id(i,j)] = T[id(i,j)] + r*(T[id(i+1,j)]+T[id(i-1,j)]
                              + T[id(i,j+1)]+T[id(i,j-1)] - 4.0*T[id(i,j)]);
        double* t = T; T = Tn; Tn = t;
    }
}
