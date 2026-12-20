// DÉFI: Les étapes de Collatz
// POINTS: 20
// LIVRE: 35
// BUT: Compte les étapes pour arriver à 1 : divise par deux les nombres
// pairs, transforme les impairs en 3 x n + 1. Affiche les étapes pour 6
// et pour 27.
// ATTENDU:
// Depuis 6 : 8 étapes
// Depuis 27 : 111 étapes
// FIN
fn etapes(depart: u64) -> u64 {
    let n = depart;
    // TODO: boucle jusqu'à ce que n vaille 1, en comptant les étapes.
    n - depart
}

fn main() {
    println!("Depuis 6 : {} étapes", etapes(6));
}
