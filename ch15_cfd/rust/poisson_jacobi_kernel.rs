// Chapter 15 - Poisson Jacobi kernel (CFD hotspot).
// Build: rustc -O poisson_jacobi_kernel.rs -o poisson_jacobi_kernel
fn main() {
    let n = 512usize;
    let sweeps = 2000usize;
    let h = 1.0 / (n as f64 - 1.0);
    let pi = std::f64::consts::PI;
    let id = |i: usize, j: usize| i * n + j;
    let mut b = vec![0.0_f64; n * n];
    for i in 0..n {
        for j in 0..n {
            b[id(i, j)] = (pi * i as f64 * h).sin() * (pi * j as f64 * h).sin();
        }
    }
    let mut p = vec![0.0_f64; n * n];
    let mut pn = vec![0.0_f64; n * n];
    for _ in 0..sweeps {
        for i in 1..n - 1 {
            for j in 1..n - 1 {
                pn[id(i, j)] = 0.25 * (p[id(i+1, j)] + p[id(i-1, j)]
                              + p[id(i, j+1)] + p[id(i, j-1)] - h * h * b[id(i, j)]);
            }
        }
        std::mem::swap(&mut p, &mut pn);
    }
    println!("Rust  p_mid={:.6e}", p[id(n/2, n/2)]);
}
