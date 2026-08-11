! Chapter 26 - Fortran FTCS heat kernel with a C-compatible interface (iso_c_binding).
! Build: gfortran -O3 -march=native -shared -fPIC heatlib.f90 -o libheatf.so
subroutine ftcs_step(T, Tn, n, r, steps) bind(c, name="ftcs_step_f")
    use, intrinsic :: iso_c_binding, only: c_double, c_int, c_long
    implicit none
    integer(c_int),  value :: n
    integer(c_long), value :: steps
    real(c_double),  value :: r
    real(c_double), intent(inout) :: T(n), Tn(n)
    integer :: i
    integer(c_long) :: s
    real(c_double) :: tmp(n)
    do s = 1, steps
        do i = 2, n-1
            Tn(i) = T(i) + r*(T(i+1) - 2.0_c_double*T(i) + T(i-1))
        end do
        Tn(1) = 0.0_c_double; Tn(n) = 0.0_c_double
        tmp = T; T = Tn; Tn = tmp
    end do
end subroutine
