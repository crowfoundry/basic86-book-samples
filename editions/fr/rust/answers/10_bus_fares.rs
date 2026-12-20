fn main() {
    let adultes = 3;
    let enfants = 5;
    let tarif_adulte = 120;
    let tarif_enfant = 60;
    let plein = adultes * tarif_adulte
        + enfants * tarif_enfant;
    let groupe = (adultes + enfants) * 70;
    println!("Plein tarif : {plein} c");
    println!("Billet de groupe : {groupe} c");
    println!("Économie : {} c", plein - groupe);
}
