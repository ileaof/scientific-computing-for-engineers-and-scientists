// Chapter 1 - Harmonic sum. Build: rustc -O harmonic_sum.rs -o harmonic_sum
fn harmonic_sum(n: u64) -> f64 {
    (1..=n).map(|k| 1.0 / k as f64).sum()
}

fn main() {
    println!("harmonic(1e6) = {:.12}", harmonic_sum(1_000_000));
}
