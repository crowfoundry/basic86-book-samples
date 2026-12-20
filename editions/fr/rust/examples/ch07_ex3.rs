fn main() {
    let promenades = 2;
    let minutes = 25;
    let total = promenades * minutes;
    println!("{} promenades font {} minutes.",
        promenades, total);
    println!(
        "{promenades} promenades font {total} minutes."
    );
}
