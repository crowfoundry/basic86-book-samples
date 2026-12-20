fn main() {
    let taille = 4;
    for rangee in 1..=taille {
        for _ in 0..taille - rangee {
            print!(" ");
        }
        for _ in 0..rangee {
            print!("*");
        }
        println!();
    }
}
