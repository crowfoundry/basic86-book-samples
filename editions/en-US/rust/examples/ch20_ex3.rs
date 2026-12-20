fn main() {
    for row in 1..=4 {
        for _ in 0..row {
            print!("*");
        }
        println!();
    }
}
