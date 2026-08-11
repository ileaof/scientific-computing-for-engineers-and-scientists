// Chapter 8 - Simpson's rule. Build: g++ -O2 -std=c++20 simpson.cpp -o simpson
#include <cmath>
#include <cstdio>

double simpson(double (*f)(double), double a, double b, int n) {
    double h = (b - a) / n, s = f(a) + f(b);
    for (int i = 1; i < n; ++i) s += (i % 2 ? 4.0 : 2.0) * f(a + i * h);
    return h / 3.0 * s;
}

int main() {
    double v = simpson([](double x){ return std::exp(x); }, 0, 1, 160);
    printf("C++ Simpson n=160: %.15f  exact e-1=%.15f\n", v, std::exp(1.0) - 1.0);
}
