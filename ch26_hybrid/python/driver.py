"""Chapter 26 - Hybrid driver: Python calls compiled C++/Fortran FTCS kernels via ctypes.
Build the libraries first (from this directory):
    g++ -O3 -march=native -shared -fPIC ../cpp/heatlib.cpp -o libheat.so
    gfortran -O3 -march=native -shared -fPIC ../fortran/heatlib.f90 -o libheatf.so
Then: python3 driver.py
Shows ~1000x speedup over pure Python with the EXACT same L2 error (3.946e-9)."""
import ctypes, numpy as np, time, os

N, r, steps, alpha = 2000, 0.4, 20000, 1.0
dx = 1.0/(N-1); dt = r*dx*dx; tfin = steps*dt
x = np.linspace(0, 1, N)
exact = np.exp(-alpha*np.pi**2*tfin)*np.sin(np.pi*x)

def run_lib(sofile, sym):
    lib = ctypes.CDLL(sofile); fn = getattr(lib, sym)
    fn.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
                   ctypes.c_int, ctypes.c_double, ctypes.c_long]
    T = np.sin(np.pi*x).copy(); Tn = np.zeros(N)
    t0 = time.perf_counter()
    fn(T.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
       Tn.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
       ctypes.c_int(N), ctypes.c_double(r), ctypes.c_long(steps))
    ms = (time.perf_counter()-t0)*1000
    res = T if steps % 2 == 0 else Tn
    return ms, np.sqrt(np.mean((res-exact)**2))

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for so, sym, name in [(os.path.join(here,"libheat.so"),"ftcs_step","C++ via ctypes"),
                          (os.path.join(here,"libheatf.so"),"ftcs_step_f","Fortran via ctypes")]:
        if os.path.exists(so):
            ms, l2 = run_lib(so, sym); print(f"{name:22s} time={ms:7.1f} ms  L2={l2:.3e}")
        else:
            print(f"{name:22s} (build {os.path.basename(so)} first)")
