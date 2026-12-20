// DÉFI: Le stand de limonade
// POINTS: 25
// LIVRE: 30
// BUT: Termine vendre() et regarnir(), qui empruntent le stand avec &mut. Une
// vente demande assez de verres ; un rachat demande assez d'argent en
// caisse. Fais tourner l'après-midi dans main et affiche les verres
// restants, les verres vendus et la caisse.
// ATTENDU:
// Vendu : 4 verres
// Vendu : 3 verres
// Reste 3 verres, pas assez pour 5
// Pas assez d'argent pour racheter
// Racheté : 12 verres pour 300 c
// Vendu : 5 verres
// Vendu : 6 verres
// Verres restants : 4
// Verres vendus : 18
// Caisse : 600 c
// FIN
struct Stand {
    verres: u32,
    caisse: u32,
    vendus: u32,
}

fn vendre(stand: &mut Stand, voulu: u32, prix: u32) {
    // TODO: ne vends que s'il y a assez de verres, et dis-le.
    stand.verres -= voulu;
    stand.caisse += voulu * prix;
    println!("Vendu : {voulu} verres");
}

// TODO: regarnir(stand, verres, cout)

fn main() {
    let mut stand = Stand { verres: 10, caisse: 0, vendus: 0 };
    vendre(&mut stand, 4, 50);
    vendre(&mut stand, 3, 50);
    // TODO: vends 5, regarnis 12 pour 400 c, regarnis 12 pour 300 c, vends 5, vends 6.
    println!("Verres restants : {}", stand.verres);
    println!("Verres vendus : {}", stand.vendus);
    println!("Caisse : {} c", stand.caisse);
}
