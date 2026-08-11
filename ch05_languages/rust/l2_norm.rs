// Chapter 5 - L2 (RMS) norm. Build: rustc -O l2_norm.rs -o l2_norm
fn l2_norm(x: &[f64]) -> f64 {
    (x.iter().map(|v| v * v).sum::<f64>() / x.len() as f64).sqrt()
}

fn main() {
    let x = [1.0, 2.0, 3.0, 4.0];
    println!("L2 = {:.12}", l2_norm(&x));
}
