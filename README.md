# Scientific Computing for Engineers and Scientists — Code Repository

Runnable source for the code listings in *Scientific Computing for Engineers and
Scientists: Python, Rust, C++, and Fortran*. Files are organized **chapter by
chapter, language by language**:

```
chNN_topic/
├── python/    *.py
├── cpp/       *.cpp
├── rust/      *.rs
└── fortran/   *.f90
```

Every example is self-contained and has a `main` / driver so it runs on its own.
All C++ and Fortran files compile cleanly with GCC 11; all Python files run on
Python 3.10+; the Rust files are written to idiomatic standard.

## Contents

| Chapter | Topic | Languages |
|---|---|---|
| ch01 | Fundamentals — harmonic sum | Py, C++, Rust, Fortran |
| ch02 | Precision, errors, stability | Py, C++, Rust, Fortran |
| ch04 | Python scientific stack (NumPy/SciPy/SymPy/Numba) | Py |
| ch05 | Language essentials — L2 norm, harmonic sum | Py, C++, Rust, Fortran |
| ch06 | Four-language comparison — 1-D FTCS heat | Py, C++, Rust, Fortran |
| ch07 | Arrays & linear algebra — memory layout, BLAS, LU | Py, C++ |
| ch08 | Integration, differentiation, interpolation | Py, C++, Fortran |
| ch09 | ODEs & PDEs — Euler/RK4, stiffness, method of lines | Py |
| ch10 | Conduction — FTCS/BTCS/Crank–Nicolson, steady | Py |
| ch11 | Convection, radiation, phase change | Py |
| ch12 | HeatSci — 2-D conduction solver | Py, C++, Rust, Fortran |
| ch13 | Fluid properties & governing equations | Py |
| ch14 | Finite volume, Poisson, SIMPLE | Py |
| ch15 | CFD — lid-driven cavity, Jacobi kernel | Py, C++, Rust, Fortran |
| ch16 | Partition functions — two-level system | Py |
| ch17 | Thermo properties — Sackur–Tetrode, diatomic Cp | Py |
| ch18 | StatThermoSci — Cp core | Py, C++, Rust, Fortran |
| ch19 | Profiling & benchmarking harness | Py |
| ch20 | OpenMP parallel Jacobi | C++, Fortran |
| ch21 | SIMD vectorization demo | C++ |
| ch22 | Testing & V&V — MMS, pytest | Py |
| ch23 | Scientific data — HDF5, cross-language binary | Py, Fortran |
| ch24 | Git / CI-CD example | (yaml) |
| ch26 | Hybrid Python+compiled — ctypes FFI | Py, C++, Fortran |
| ch28 | Consolidated performance benchmark | Py |
| ch30 | Final project — integrated capstone | Py, C++ |

## Requirements

- **Python** 3.10+ with `numpy`, `scipy`, `sympy`, `numba`, `matplotlib`
  (`pip install numpy scipy sympy numba matplotlib`).
- **C++**: any C++20 compiler (`g++`/`clang++`).
- **Fortran**: `gfortran` (Fortran 2008+).
- **Rust**: stable toolchain (`rustc`/`cargo`).

## Build & run

Python:

```bash
python3 ch06_comparison/python/ftcs_1d_numpy.py
```

C++ (optimize for numerical work):

```bash
g++ -O3 -march=native -std=c++20 ch12_heatsci/cpp/heat2d.cpp -o heat2d && ./heat2d
```

Fortran:

```bash
gfortran -O3 -march=native ch12_heatsci/fortran/heat2d.f90 -o heat2d && ./heat2d
```

Rust:

```bash
rustc -O ch12_heatsci/rust/heat2d.rs -o heat2d && ./heat2d
```

Or build every C++ and Fortran example at once with the provided Makefile:

```bash
make            # compiles all *.cpp and *.f90 into build/
make clean
```

## Verification note

The compiled examples solve the *same* discrete problem as their Python
counterparts and reproduce identical error metrics — e.g. the four 1-D FTCS
solvers (ch06) all yield L2 = 3.946e-09, and the 2-D solvers (ch12) all yield
L2 = 3.8099e-06; and the CFD Poisson kernels (ch15) all give p_mid = -1.879085e-03 — cross-language verification (see book Chapters 6, 12, and 15). The lid-driven cavity (ch15) matches the Ghia et al. (1982) benchmark to within 0.004.
