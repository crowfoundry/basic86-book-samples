// DÉFI: Le budget biscuits
// POINTS: 10
// LIVRE: 17
// BUT: Option a 10 biscuits et en mange 3 par jour. Affiche ce qui reste
// après chaque jour, tant qu'il y en a assez pour une journée entière,
// puis la ligne du week-end.
// ATTENDU:
// Jour 1, biscuits restants : 7
// Jour 2, biscuits restants : 4
// Jour 3, biscuits restants : 1
// Biscuits pour Option ce week-end : 1
// FIN
fn main() {
    let mut biscuits = 10;
    let par_jour = 3;
    // TODO: recommence tant qu'il y a assez de biscuits pour un jour.
    biscuits -= par_jour;
    println!("Jour 1, biscuits restants : {biscuits}");
}
