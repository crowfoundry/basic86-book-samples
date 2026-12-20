// DÉFI: Le compte d'argent de poche
// POINTS: 25
// LIVRE: 27
// BUT: Applique les cinq changements avec appliquer(), puis affiche un relevé
// avec chaque changement en entrée ou en sortie, le total dépensé, la
// plus grosse dépense et le solde.
// ATTENDU:
// Compte : Oskar, 500 c au départ
// 1. entrée 200 c
// 2. sortie 150 c
// 3. sortie 80 c
// 4. entrée 200 c
// 5. sortie 320 c
// Dépensé : 550 c
// Dépense max : 320 c
// Solde : 350 c
// FIN
struct Compte {
    proprietaire: String,
    solde: i32,
    historique: Vec<i32>,
}

fn appliquer(compte: Compte, changement: i32) -> Compte {
    let mut fiche = compte;
    fiche.solde += changement;
    // TODO: garde le changement dans historique.
    fiche
}

fn main() {
    let mut compte = Compte {
        proprietaire: String::from("Oskar"),
        solde: 500,
        historique: Vec::new(),
    };
    compte = appliquer(compte, 200);
    // TODO: puis -150, -80, 200 et -320, et le relevé.
    println!("Compte : {}, 500 c au départ", compte.proprietaire);
    println!("Solde : {} c", compte.solde);
}
