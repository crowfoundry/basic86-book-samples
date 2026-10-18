fn main() {
    for row in 1..=4 {
        for col in 1..=4 {
            print!("{} ", row * col);
        }
        println!();
    }
}
