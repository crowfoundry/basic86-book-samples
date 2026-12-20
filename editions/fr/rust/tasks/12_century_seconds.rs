// DÉFI: Un siècle en secondes
// POINTS: 15
// LIVRE: 13
// BUT: Compte les secondes d'une année et de cent ans. Le siècle ne tient pas
// dans un i32 : choisis un type qui le contient.
// ATTENDU:
// Une année : 31536000 secondes
// Un siècle : 3153600000 secondes
// FIN
fn main() {
    let secondes_par_an: i32 = 365 * 24 * 60 * 60;
    println!("Une année : {secondes_par_an} secondes");
    // TODO: un siècle demande un type plus grand pour les deux boîtes.
}
