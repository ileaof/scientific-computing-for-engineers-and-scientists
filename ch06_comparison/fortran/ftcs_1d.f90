! Chapter 6 - 1-D transient heat FTCS. Build: gfortran -O3 -march=native ftcs_1d.f90 -o ftcs_1d
program heat
    use, intrinsic :: iso_fortran_env, only: dp => real64, i8 => int64
    implicit none
    integer, parameter :: N = 2000
    real(dp), parameter :: alpha = 1.0_dp, r = 0.4_dp, pi = 3.141592653589793_dp
    real(dp) :: dx, dt, tfin, l2, ex, e, c0, c1
    real(dp), allocatable :: T(:), Tn(:), tmp(:)
    integer(i8), parameter :: steps = 20000
    integer :: i
    integer(i8) :: s
    dx = 1.0_dp / (N - 1); dt = r * dx * dx
    allocate(T(N), Tn(N)); Tn = 0.0_dp
    do i = 1, N
        T(i) = sin(pi * (i - 1) * dx)
    end do
    call cpu_time(c0)
    do s = 1, steps
        do i = 2, N - 1
            Tn(i) = T(i) + r * (T(i + 1) - 2.0_dp * T(i) + T(i - 1))
        end do
        Tn(1) = 0.0_dp; Tn(N) = 0.0_dp
        call move_alloc(T, tmp); call move_alloc(Tn, T); call move_alloc(tmp, Tn)
    end do
    call cpu_time(c1)
    tfin = steps * dt; l2 = 0.0_dp
    do i = 1, N
        ex = exp(-alpha * pi * pi * tfin) * sin(pi * (i - 1) * dx)
        e = T(i) - ex; l2 = l2 + e * e
    end do
    l2 = sqrt(l2 / N)
    print '(A,F8.1,A,ES10.3)', 'Fortran time=', (c1 - c0) * 1000.0_dp, ' ms  L2=', l2
end program heat
