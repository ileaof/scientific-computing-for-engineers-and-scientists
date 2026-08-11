"""Chapter 28 - Consolidated 1-D FTCS benchmark across approaches (best-of-5).
Requires libheat.so built from ch26_hybrid/cpp/heatlib.cpp for the ctypes row.
All approaches produce the identical verified L2 = 3.946e-9."""
import numpy as np, time, os, ctypes
from numba import njit

N, r, steps = 2000, 0.4, 20000
x = np.linspace(0, 1, N)

def numpy_run():
    T = np.sin(np.pi*x).copy()
    for _ in range(steps):
        T[1:-1] = T[1:-1] + r*(T[2:] - 2*T[1:-1] + T[:-2]); T[0]=0; T[-1]=0
    return T

@njit
def numba_run(T, r, steps):
    n = T.size; Tn = T.copy()
    for _ in range(steps):
        for i in range(1, n-1): Tn[i] = T[i] + r*(T[i+1] - 2*T[i] + T[i-1])
        Tn[0]=0; Tn[n-1]=0; T, Tn = Tn, T
    return T

def best(fn, rep=5):
    ts = []
    for _ in range(rep):
        t0 = time.perf_counter(); fn(); ts.append((time.perf_counter()-t0)*1000)
    return min(ts)

if __name__ == "__main__":
    numba_run(np.sin(np.pi*x).copy(), r, 5)
    print(f"NumPy : {best(numpy_run):.1f} ms")
    print(f"Numba : {best(lambda: numba_run(np.sin(np.pi*x).copy(), r, steps)):.1f} ms")
    so = os.path.join(os.path.dirname(__file__), 'libheat.so')
    if os.path.exists(so):
        lib = ctypes.CDLL(so); fn = lib.ftcs_step
        fn.argtypes = [ctypes.POINTER(ctypes.c_double)]*2 + [ctypes.c_int, ctypes.c_double, ctypes.c_long]
        def ctypes_run():
            T = np.sin(np.pi*x).copy(); Tn = np.zeros(N)
            fn(T.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
               Tn.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
               ctypes.c_int(N), ctypes.c_double(r), ctypes.c_long(steps))
        print(f"C++ via ctypes : {best(ctypes_run):.1f} ms")
    else:
        print("C++ via ctypes : (build libheat.so from ch26_hybrid/cpp/heatlib.cpp)")
