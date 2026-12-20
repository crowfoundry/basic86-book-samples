fn main() {
    let mut billet = String::from("Billet pour ");
    let nom = "Laura";
    billet.push_str(nom);
    let place = 14;
    println!("{billet}, place {place}");
    billet.clear();
    println!("Après clear : [{billet}] (vide : {})",
        billet.is_empty());
}
