use std::io;

fn main() {
    let mut ligne = String::new();
    io::stdin().read_line(&mut ligne).unwrap();
    let nombre: u32 = ligne.trim().parse().unwrap();
    let mut total = 0;
    let mut le_plus_cher = 0;
    for article in 1..=nombre {
        let mut ligne_prix = String::new();
        io::stdin()
            .read_line(&mut ligne_prix)
            .unwrap();
        let prix: u32 =
            ligne_prix.trim().parse().unwrap();
        println!("Article {article} : {prix} c");
        total += prix;
        if prix > le_plus_cher {
            le_plus_cher = prix;
        }
    }
    println!("Total : {total} c");
    println!("Le plus cher : {le_plus_cher} c");
    println!("Moyenne : {} c", total / nombre);
}
