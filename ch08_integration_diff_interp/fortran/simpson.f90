! Chapter 8 - Simpson's rule. Build: gfortran -O2 simpson.f90 -o simpson
program s
    use, intrinsic :: iso_fortran_env, only: dp => real64
    implicit none
    print '(A,F0.15,A,F0.15)', 'Fortran Simpson n=160: ', simpson(0.0_dp, 1.0_dp, 160), &
        '  exact e-1=', exp(1.0_dp) - 1.0_dp
contains
    real(dp) function simpson(a, b, n) result(res)
        real(dp), intent(in) :: a, b
        integer,  intent(in) :: n
        real(dp) :: h, acc
        integer  :: i
        h = (b - a) / n
        acc = exp(a) + exp(b)
        do i = 1, n - 1
            if (mod(i, 2) == 1) then
                acc = acc + 4.0_dp * exp(a + i * h)
            else
                acc = acc + 2.0_dp * exp(a + i * h)
            end if
        end do
        res = h / 3.0_dp * acc
    end function simpson
end program s
