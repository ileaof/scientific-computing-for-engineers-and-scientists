// Chapter 18 - StatThermoSci core: diatomic Cp(T).
// Build: g++ -O2 -std=c++20 cp_core.cpp -o cp_core
#include <cmath>
#include <cstdio>
double cp_diatomic(double T, double theta_vib) {
    const double R = 8.314462618;
    double x = theta_vib / T;
    double cv_vib = R * x * x * std::exp(x) / std::pow(std::exp(x) - 1.0, 2);
    return 1.5 * R + R + cv_vib + R;
}
int main() {
    double Ts[4] = {298.15, 500, 1000, 2000};
    for (double T : Ts) printf("C++     T=%7.2f  Cp=%.4f\n", T, cp_diatomic(T, 3374.0));
}
