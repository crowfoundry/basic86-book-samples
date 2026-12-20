fn badge(nom: String) -> String {
    let mut fiche = String::from("*** ");
    fiche.push_str(&nom);
    fiche.push_str(" ***");
    fiche
}

fn main() {
    let premier = String::from("Laura");
    let deuxieme = String::from("Oskar");
    let fiche1 = badge(premier.clone());
    let fiche2 = badge(deuxieme);
    println!("{fiche1}");
    println!("{fiche2}");
    println!("Laura garde son nom : {premier}");
    let gardien = fiche2;
    println!("Gardé par le club : {gardien}");
}
