fn main() {
    let jour = 3;
    match jour {
        1 => println!("Lundi"),
        2 => println!("Mardi"),
        3 => println!("Mercredi"),
        4 => println!("Jeudi"),
        5 => println!("Vendredi"),
        6 | 7 => println!("Le week-end !"),
        _ => println!("Il n'y a pas de jour {jour}."),
    }
}
