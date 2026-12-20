// DÉFI: Le tableau des scores
// POINTS: 20
// LIVRE: 29
// BUT: Écris total(), meilleur() et compter_au_dessus() pour que chacune
// emprunte les scores avec & au lieu de les prendre. Affiche le total,
// le meilleur, combien sont au-dessus de 60 et de 65, et enfin combien
// de scores sont conservés.
// ATTENDU:
// Total : 431
// Meilleur : 72
// Au-dessus de 60 : 4
// Au-dessus de 65 : 3
// Scores conservés : 7
// FIN
fn total(scores: &Vec<u32>) -> u32 {
    let mut somme = 0;
    for s in scores {
        somme += *s;
    }
    somme
}

// TODO: meilleur(scores) et compter_au_dessus(scores, limite), qui empruntent toutes les deux.

fn main() {
    let scores: Vec<u32> = vec![55, 61, 48, 72, 66, 59, 70];
    println!("Total : {}", total(&scores));
    println!("Scores conservés : {}", scores.len());
}
