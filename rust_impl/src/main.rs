use std::time::Instant;

fn main() {
    heavy_calculation(100_000_000);
}

fn heavy_calculation(n: usize) {
    let start_time = Instant::now();
    let mut result = 0f64;

    for i in 0..n {
        let fi = i as f64;
        result += fi.sin() + fi.cos() + fi.sqrt() + (fi + 1.0).ln();
    }

    let elapsed = start_time.elapsed();
    println!("result: {}", result);
    println!("duration: {:?}s", elapsed.as_secs_f64());
    println!("{} ns per iteration", elapsed.as_nanos() as f64 / n as f64);
}
