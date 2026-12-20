fn main() {
    for ligne in 1..=4 {
        for colonne in 1..=4 {
            print!("{} ", ligne * colonne);
        }
        println!();
    }
}
