// Chapter 26 - C++ FTCS heat kernel as a C-ABI shared library.
// Build: g++ -O3 -march=native -shared -fPIC heatlib.cpp -o libheat.so
extern "C" void ftcs_step(double* T, double* Tn, int n, double r, long steps) {
    for (long s = 0; s < steps; ++s) {
        for (int i = 1; i < n-1; ++i)
            Tn[i] = T[i] + r*(T[i+1] - 2.0*T[i] + T[i-1]);
        Tn[0] = 0.0; Tn[n-1] = 0.0;
        double* tmp = T; T = Tn; Tn = tmp;
    }
}
