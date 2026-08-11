! Chapter 2 - Machine epsilon. Build: gfortran -O2 machine_epsilon.f90 -o machine_epsilon
program eps
    use, intrinsic :: iso_fortran_env, only: dp => real64, sp => real32
    implicit none
    print *, 'eps double:', epsilon(1.0_dp)
    print *, 'eps single:', epsilon(1.0_sp)
end program eps
