! Chapter 15 - Poisson Jacobi kernel (CFD hotspot).
! Build: gfortran -O3 -march=native poisson_jacobi_kernel.f90 -o poisson_jacobi_kernel
program jac
    use, intrinsic :: iso_fortran_env, only: dp => real64, i8 => int64
    implicit none
    integer, parameter :: N = 512
    integer(i8), parameter :: sweeps = 2000
    real(dp), parameter :: pi = 3.141592653589793_dp
    real(dp) :: h, c0, c1
    real(dp), allocatable :: p(:,:), pn(:,:), b(:,:), tmp(:,:)
    integer :: i, j
    integer(i8) :: s
    h = 1.0_dp / (N - 1)
    allocate(p(N,N), pn(N,N), b(N,N)); p = 0; pn = 0
    do j = 1, N
        do i = 1, N
            b(i,j) = sin(pi*(i-1)*h) * sin(pi*(j-1)*h)
        end do
    end do
    call cpu_time(c0)
    do s = 1, sweeps
        do j = 2, N-1
            do i = 2, N-1
                pn(i,j) = 0.25_dp*(p(i+1,j)+p(i-1,j)+p(i,j+1)+p(i,j-1)-h*h*b(i,j))
            end do
        end do
        call move_alloc(p, tmp); call move_alloc(pn, p); call move_alloc(tmp, pn)
    end do
    call cpu_time(c1)
    print '(A,F8.1,A,ES13.6)', 'Fortran time=', (c1-c0)*1000, ' ms  p_mid=', p(N/2+1,N/2+1)
end program jac
