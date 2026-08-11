// Chapter 12 - 2-D transient conduction FTCS (row-major, inner loop over j).
// Build: rustc -O heat2d.rs -o heat2d
fn solve_2d(n: usize, r: f64, steps: usize, t: &mut Vec<f64>) {
    let mut tn = vec![0.0_f64; n * n];
    let id = |i: usize, j: usize| i * n + j;
    for _ in 0..steps {
        for i in 1..n - 1 {
            for j in 1..n - 1 {
                tn[id(i, j)] = t[id(i, j)] + r * (t[id(i+1, j)] + t[id(i-1, j)]
                              + t[id(i, j+1)] + t[id(i, j-1)] - 4.0 * t[id(i, j)]);
            }
        }
        std::mem::swap(t, &mut tn);
    }
}

fn main() {
    let (n, r, steps, alpha) = (201usize, 0.2_f64, 4000usize, 1.0_f64);
    let dx = 1.0 / (n as f64 - 1.0);
    let dt = r * dx * dx;
    let pi = std::f64::consts::PI;
    let mut t = vec![0.0_f64; n * n];
    for i in 0..n {
        for j in 0..n {
            t[i * n + j] = (pi * i as f64 * dx).sin() * (pi * j as f64 * dx).sin();
        }
    }
    solve_2d(n, r, steps, &mut t);
    let tfin = steps as f64 * dt;
    let mut l2 = 0.0;
    for i in 0..n {
        for j in 0..n {
            let ex = (-2.0 * alpha * pi * pi * tfin).exp()
                   * (pi * i as f64 * dx).sin() * (pi * j as f64 * dx).sin();
            l2 += (t[i * n + j] - ex).powi(2);
        }
    }
    println!("Rust  L2={:.4e}  tfin={:.5}", (l2 / (n * n) as f64).sqrt(), tfin);
}
