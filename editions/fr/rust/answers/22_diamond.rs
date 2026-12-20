fn main() {
    let taille = 4;
    for rangee in 1..=taille {
        for _ in 0..taille - rangee {
            print!(" ");
        }
        for _ in 0..2 * rangee - 1 {
            print!("*");
        }
        println!();
    }
    for rangee in 1..taille {
        for _ in 0..rangee {
            print!(" ");
        }
        for _ in 0..2 * (taille - rangee) - 1 {
            print!("*");
        }
        println!();
    }
}
