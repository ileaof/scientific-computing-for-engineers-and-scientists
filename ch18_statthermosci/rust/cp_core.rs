// Chapter 18 - StatThermoSci core: diatomic Cp(T).
// Build: rustc -O cp_core.rs -o cp_core
fn cp_diatomic(t: f64, theta_vib: f64) -> f64 {
    let r = 8.314462618_f64;
    let x = theta_vib / t;
    let cv_vib = r * x * x * x.exp() / (x.exp() - 1.0).powi(2);
    1.5 * r + r + cv_vib + r
}

fn main() {
    for t in [298.15_f64, 500.0, 1000.0, 2000.0] {
        println!("Rust    T={:7.2}  Cp={:.4}", t, cp_diatomic(t, 3374.0));
    }
}
