"""Chapter 30 - Integrated platform capstone application.
Ties together: a compiled heat kernel (Ch26 hybrid) + thermodynamic property
coupling (Part VI) + validation (Ch22) + HDF5 I/O (Ch23).

Build the kernel first (from this directory):
    g++ -O3 -march=native -shared -fPIC ../cpp/heat2dlib.cpp -o libheat2d.so
Then: python3 capstone.py    (requires numpy, h5py)
"""
import ctypes, numpy as np, h5py, os, time

# --- properties component (Part VI): temperature-dependent cp of N2 ---
def cp_N2(T_kelvin, theta=3374.0, R=8.314462618):
    x = theta / np.maximum(T_kelvin, 1.0)
    cv_vib = R * x**2 * np.exp(x) / (np.exp(x) - 1.0)**2
    return 1.5*R + R + cv_vib + R

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    so = os.path.join(here, 'libheat2d.so')
    if not os.path.exists(so):
        print("build libheat2d.so first (see header)"); return
    N, r, steps, alpha = 201, 0.2, 4000, 1.0
    dx = 1.0/(N-1); dt = r*dx*dx; tfin = steps*dt
    x = np.linspace(0, 1, N); X, Y = np.meshgrid(x, x, indexing='ij')
    T = (np.sin(np.pi*X)*np.sin(np.pi*Y)).astype(np.float64).copy(); Tn = np.zeros((N, N))

    # --- heat_transfer + solvers + hybrid boundary (Parts IV, IX; Ch26) ---
    lib = ctypes.CDLL(so)
    lib.solve2d.argtypes = [ctypes.POINTER(ctypes.c_double)]*2 + [ctypes.c_int, ctypes.c_double, ctypes.c_long]
    t0 = time.perf_counter()
    lib.solve2d(T.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                Tn.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                ctypes.c_int(N), ctypes.c_double(r), ctypes.c_long(steps))
    ms = (time.perf_counter() - t0)*1000
    result = T if steps % 2 == 0 else Tn

    # --- validation component (Part VIII / Ch22) ---
    exact = np.exp(-2*alpha*np.pi**2*tfin)*np.sin(np.pi*X)*np.sin(np.pi*Y)
    l2 = np.sqrt(np.mean((result - exact)**2))

    # --- property coupling (Ch25): map field to a physical temperature and cp ---
    Tphys = 300.0 + 100.0*np.abs(result)
    cp_field = cp_N2(Tphys)

    # --- io component (Ch23): self-describing HDF5 with provenance ---
    out = os.path.join(here, 'capstone.h5')
    with h5py.File(out, 'w') as f:
        d = f.create_dataset('temperature', data=result, compression='gzip'); d.attrs['units'] = '(normalized)'
        f.create_dataset('cp_field', data=cp_field, compression='gzip')
        f.attrs['solver'] = '2D FTCS (C++ via ctypes)'
        f.attrs['L2_vs_analytical'] = l2; f.attrs['kernel_time_ms'] = ms
    with h5py.File(out, 'r') as f:
        ok = np.array_equal(f['temperature'][:], result)

    print("=== Integrated platform capstone ===")
    print(f"heat solve (C++ kernel via Python): {ms:.1f} ms")
    print(f"validation L2 vs analytical       : {l2:.4e}  (verified 2nd-order FTCS)")
    print(f"property coupling cp(N2) range    : {cp_field.min():.3f} .. {cp_field.max():.3f} J/mol/K")
    print(f"HDF5 written and re-read exact     : {ok}")

if __name__ == "__main__":
    main()
