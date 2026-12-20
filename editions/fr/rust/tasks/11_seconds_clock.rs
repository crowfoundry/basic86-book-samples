// DÉFI: L'horloge à secondes
// POINTS: 20
// LIVRE: 12
// BUT: Transforme 100000 secondes en jours, heures, minutes et secondes, avec
// seulement / et %.
// ATTENDU:
// 100000 secondes, c'est
// Jours : 1, heures : 3, minutes : 46, secondes : 40
// FIN
fn main() {
    let total = 100000;
    let jours = total / 86400;
    // TODO: les heures, les minutes et les secondes qui restent.
    println!("{total} secondes, c'est");
    println!("Jours : {jours}");
}
