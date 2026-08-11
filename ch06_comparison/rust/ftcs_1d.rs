// Chapter 6 - 1-D transient heat FTCS. Build: rustc -O ftcs_1d.rs -o ftcs_1d
fn solve(n: usize, r: f64, steps: usize, t: &mut Vec<f64>) {
    let mut tn = vec![0.0_f64; n];
    for _ in 0..steps {
        for i in 1..n - 1 {
            tn[i] = t[i] + r * (t[i + 1] - 2.0 * t[i] + t[i - 1]);
        }
        tn[0] = 0.0; tn[n - 1] = 0.0;
        std::mem::swap(t, &mut tn);
    }
}

fn main() {
    let (n, r, steps, alpha) = (2000usize, 0.4_f64, 20000usize, 1.0_f64);
    let dx = 1.0 / (n as f64 - 1.0);
    let dt = r * dx * dx;
    let pi = std::f64::consts::PI;
    let mut t: Vec<f64> = (0..n).map(|i| (pi * i as f64 * dx).sin()).collect();
    solve(n, r, steps, &mut t);
    let tfin = steps as f64 * dt;
    let mut l2 = 0.0;
    for i in 0..n {
        let ex = (-alpha * pi * pi * tfin).exp() * (pi * i as f64 * dx).sin();
        l2 += (t[i] - ex).powi(2);
    }
    println!("Rust  L2={:.3e}  tfin={:.5}", (l2 / n as f64).sqrt(), tfin);
}
