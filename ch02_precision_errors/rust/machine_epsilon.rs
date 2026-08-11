// Chapter 2 - Machine epsilon. Build: rustc -O machine_epsilon.rs -o machine_epsilon
fn main() {
    println!("eps f64: {:e}", f64::EPSILON);
    println!("eps f32: {:e}", f32::EPSILON);
}
