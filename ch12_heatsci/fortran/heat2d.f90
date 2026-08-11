! Chapter 12 - 2-D transient conduction FTCS (column-major, inner loop over i).
! Build: gfortran -O3 -march=native heat2d.f90 -o heat2d
program h2d
    use, intrinsic :: iso_fortran_env, only: dp => real64, i8 => int64
    implicit none
    integer, parameter :: N = 201
    real(dp), parameter :: alpha = 1.0_dp, r = 0.2_dp, pi = 3.141592653589793_dp
    real(dp) :: dx, dt, tfin, l2, ex, e, c0, c1
    real(dp), allocatable :: T(:,:), Tn(:,:), tmp(:,:)
    integer(i8), parameter :: steps = 4000
    integer :: i, j
    integer(i8) :: s
    dx = 1.0_dp / (N - 1); dt = r * dx * dx
    allocate(T(N,N), Tn(N,N)); Tn = 0.0_dp
    do j = 1, N
        do i = 1, N
            T(i,j) = sin(pi*(i-1)*dx) * sin(pi*(j-1)*dx)
        end do
    end do
    call cpu_time(c0)
    do s = 1, steps
        do j = 2, N - 1
            do i = 2, N - 1
                Tn(i,j) = T(i,j) + r * (T(i+1,j) + T(i-1,j) &
                                      + T(i,j+1) + T(i,j-1) - 4.0_dp*T(i,j))
            end do
        end do
        call move_alloc(T, tmp); call move_alloc(Tn, T); call move_alloc(tmp, Tn)
    end do
    call cpu_time(c1)
    tfin = steps * dt; l2 = 0.0_dp
    do j = 1, N
        do i = 1, N
            ex = exp(-2*alpha*pi*pi*tfin) * sin(pi*(i-1)*dx) * sin(pi*(j-1)*dx)
            e = T(i,j) - ex; l2 = l2 + e*e
        end do
    end do
    l2 = sqrt(l2 / (real(N,dp) * N))
    print '(A,F8.1,A,ES11.4,A,F0.5)', 'Fortran time=', (c1-c0)*1000, ' ms  L2=', l2, '  tfin=', tfin
end program h2d
