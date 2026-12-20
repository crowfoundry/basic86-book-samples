fn main() {
    for riga in 1..=4 {
        for colonna in 1..=4 {
            print!("{} ", riga * colonna);
        }
        println!();
    }
}
