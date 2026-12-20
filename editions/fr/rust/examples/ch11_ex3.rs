fn main() {
    let verres = 8;
    let prix = 60;
    let prix_verre = 5;
    let recette = verres * prix;
    let depenses = verres * prix_verre;
    let benefice = recette - depenses;
    println!("Recette {}, dépenses {}, bénéfice {}",
        recette, depenses, benefice);
}
