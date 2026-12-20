// DÉFI: La longueur des mois
// POINTS: 15
// LIVRE: 23
// BUT: Affiche combien de jours a chaque mois (année non bissextile) avec un
// seul match, en utilisant | pour les mois de même longueur, puis le
// total de l'année.
// ATTENDU:
// Mois 1 : 31 jours
// Mois 2 : 28 jours
// Mois 3 : 31 jours
// Mois 4 : 30 jours
// Mois 5 : 31 jours
// Mois 6 : 30 jours
// Mois 7 : 31 jours
// Mois 8 : 31 jours
// Mois 9 : 30 jours
// Mois 10 : 31 jours
// Mois 11 : 30 jours
// Mois 12 : 31 jours
// Une année : 365 jours
// FIN
fn main() {
    for mois in 1..=12 {
        let jours = 31; // TODO: un match choisit les jours.
        println!("Mois {mois} : {jours} jours");
    }
    // TODO: additionne toute l'année.
}
