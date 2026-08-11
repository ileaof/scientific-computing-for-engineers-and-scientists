! Chapter 5 - L2 (RMS) norm with whole-array intrinsics.
! Build: gfortran -O2 l2_norm.f90 -o l2_norm
program l2
    use, intrinsic :: iso_fortran_env, only: dp => real64
    implicit none
    real(dp) :: x(4) = [1.0_dp, 2.0_dp, 3.0_dp, 4.0_dp]
    print '(A,F0.12)', 'L2 = ', sqrt(sum(x**2) / size(x))
end program l2
