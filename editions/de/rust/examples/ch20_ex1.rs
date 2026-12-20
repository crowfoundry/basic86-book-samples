fn main() {
    for zeile in 1..=4 {
        for spalte in 1..=4 {
            print!("{} ", zeile * spalte);
        }
        println!();
    }
}
