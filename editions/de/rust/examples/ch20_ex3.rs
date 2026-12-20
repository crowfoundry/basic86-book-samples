fn main() {
    for zeile in 1..=4 {
        for _ in 0..zeile {
            print!("*");
        }
        println!();
    }
}
