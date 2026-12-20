// DÉFI: Des badges à ton nom
// POINTS: 20
// LIVRE: 28
// BUT: badge() prend un nom et rend un badge. Fais des badges pour Laura et
// Oskar, affiche encore le nom de Laura après coup, puis donne le badge
// d'Oskar à un nouveau propriétaire appelé gardien.
// ATTENDU:
// *** Laura ***
// *** Oskar ***
// Laura garde son nom : Laura
// Gardé par le club : *** Oskar ***
// FIN
fn badge(nom: String) -> String {
    let mut fiche = String::from("*** ");
    fiche.push_str(&nom);
    fiche.push_str(" ***");
    fiche
}

fn main() {
    let premier = String::from("Laura");
    let fiche1 = badge(premier);
    println!("{fiche1}");
    // TODO: affiche ici aussi le nom de Laura (badge() l'a pris : donne-lui un clone),
    // puis le badge d'Oskar, et son nouveau propriétaire.
}
