struct Compte {
    proprietaire: String,
    solde: i32,
    historique: Vec<i32>,
}

fn appliquer(
    compte: Compte,
    changement: i32,
) -> Compte {
    let mut fiche = compte;
    fiche.solde += changement;
    fiche.historique.push(changement);
    fiche
}

fn main() {
    let mut compte = Compte {
        proprietaire: String::from("Oskar"),
        solde: 500,
        historique: Vec::new(),
    };
    compte = appliquer(compte, 200);
    compte = appliquer(compte, -150);
    compte = appliquer(compte, -80);
    compte = appliquer(compte, 200);
    compte = appliquer(compte, -320);

    println!("Compte : {}, 500 c au départ",
        compte.proprietaire);
    let mut depense = 0;
    let mut le_plus_grand = 0;
    for i in 0..compte.historique.len() {
        let changement = compte.historique[i];
        if changement >= 0 {
            println!("{}. entrée {} c",
                i + 1, changement);
        } else {
            println!("{}. sortie {} c",
                i + 1, -changement);
            depense -= changement;
            if -changement > le_plus_grand {
                le_plus_grand = -changement;
            }
        }
    }
    println!("Dépensé : {depense} c");
    println!("Dépense max : {le_plus_grand} c");
    println!("Solde : {} c", compte.solde);
}
