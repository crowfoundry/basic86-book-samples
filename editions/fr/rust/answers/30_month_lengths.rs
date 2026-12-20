fn main() {
    let mut annee = 0;
    for mois in 1..=12 {
        let jours = match mois {
            2 => 28,
            4 | 6 | 9 | 11 => 30,
            _ => 31,
        };
        println!("Mois {mois} : {jours} jours");
        annee += jours;
    }
    println!("Une année : {annee} jours");
}
