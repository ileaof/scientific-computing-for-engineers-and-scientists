! Chapter 18 - StatThermoSci core: diatomic Cp(T).
! Build: gfortran -O2 cp_core.f90 -o cp_core
program thermo
    use, intrinsic :: iso_fortran_env, only: dp => real64
    implicit none
    real(dp) :: T(4) = [298.15_dp, 500.0_dp, 1000.0_dp, 2000.0_dp]
    integer :: i
    do i = 1, 4
        print '(A,F7.2,A,F0.4)', 'Fortran T=', T(i), '  Cp=', cp_diatomic(T(i), 3374.0_dp)
    end do
contains
    real(dp) function cp_diatomic(Tk, theta_vib) result(cp)
        real(dp), intent(in) :: Tk, theta_vib
        real(dp), parameter :: R = 8.314462618_dp
        real(dp) :: x, cv_vib
        x = theta_vib / Tk
        cv_vib = R * x*x * exp(x) / (exp(x) - 1.0_dp)**2
        cp = 1.5_dp*R + R + cv_vib + R
    end function cp_diatomic
end program thermo
