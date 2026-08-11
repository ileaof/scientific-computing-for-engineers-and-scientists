! Chapter 1 - Harmonic sum. Build: gfortran -O2 harmonic_sum.f90 -o harmonic_sum
program harmonic
    use, intrinsic :: iso_fortran_env, only: dp => real64, i8 => int64
    implicit none
    print '(A,F0.12)', 'harmonic(1e6) = ', harmonic_sum(1000000_i8)
contains
    pure function harmonic_sum(n) result(total)
        integer(i8), intent(in) :: n
        real(dp) :: total
        integer(i8) :: k
        total = 0.0_dp
        do k = 1, n
            total = total + 1.0_dp / real(k, dp)
        end do
    end function harmonic_sum
end program harmonic
