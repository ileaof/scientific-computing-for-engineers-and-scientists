! Chapter 20 - OpenMP-parallel Jacobi stencil.
! Build: gfortran -O3 -march=native -fopenmp jacobi_openmp.f90 -o jacobi_openmp
! Run:   OMP_NUM_THREADS=2 ./jacobi_openmp
program jac
    use, intrinsic :: iso_fortran_env, only: dp => real64, i8 => int64
    use omp_lib
    implicit none
    integer, parameter :: N = 1024
    integer(i8), parameter :: sweeps = 500
    real(dp), parameter :: pi = 3.141592653589793_dp
    real(dp) :: h, c0, c1
    real(dp), allocatable :: p(:,:), pn(:,:), b(:,:), tmp(:,:)
    integer :: i, jj
    integer(i8) :: s
    h = 1.0_dp / (N - 1)
    allocate(p(N,N), pn(N,N), b(N,N)); p = 0; pn = 0
    do jj = 1, N
        do i = 1, N
            b(i,jj) = sin(pi*(i-1)*h) * sin(pi*(jj-1)*h)
        end do
    end do
    c0 = omp_get_wtime()
    do s = 1, sweeps
        !$omp parallel do private(i)
        do jj = 2, N-1
            do i = 2, N-1
                pn(i,jj) = 0.25_dp*(p(i+1,jj)+p(i-1,jj)+p(i,jj+1)+p(i,jj-1)-h*h*b(i,jj))
            end do
        end do
        !$omp end parallel do
        call move_alloc(p, tmp); call move_alloc(pn, p); call move_alloc(tmp, pn)
    end do
    c1 = omp_get_wtime()
    print '(A,I2,A,F8.1,A)', 'threads=', omp_get_max_threads(), ' time=', (c1-c0)*1000, ' ms'
end program jac
