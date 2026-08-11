! Chapter 23 - Fortran writes an unformatted STREAM of doubles for a non-Fortran reader.
! Build: gfortran -O2 write_stream.f90 -o write_stream ; then read with read_stream.py
program wr
    use, intrinsic :: iso_fortran_env, only: dp => real64
    implicit none
    integer, parameter :: N = 5
    real(dp) :: a(N)
    integer :: i
    do i = 1, N
        a(i) = sqrt(real(i, dp))
    end do
    open(10, file='data.bin', form='unformatted', access='stream', status='replace')
    write(10) a               ! stream access: no record markers
    close(10)
    print *, 'Fortran wrote:', a
end program wr
