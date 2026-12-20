// DÉFI: Le prix des billets
// POINTS: 15
// LIVRE: 15
// BUT: Moins de 4 ans, c'est gratuit ; moins de 16 ans paie 250 c ; 65 ans et
// plus paie 300 c ; tous les autres 500 c. Utilise if comme valeur pour
// les âges 9 et 70.
// ATTENDU:
// Âge 9 : 250 c
// Âge 70 : 300 c
// FIN
fn main() {
    let age = 9;
    let prix = if age < 16 { 250 } else { 500 };
    println!("Âge {age} : {prix} c");
    // TODO: les quatre prix, puis l'âge 70 aussi.
}
