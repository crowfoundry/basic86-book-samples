// DÉFI: La somme des chiffres
// POINTS: 15
// LIVRE: 22
// BUT: Additionne les chiffres de 1986, de 2026 et de 99999. Indice : n % 10
// est le dernier chiffre, et n / 10 l'enlève.
// ATTENDU:
// 1986 : 24
// 2026 : 10
// 99999 : 45
// FIN
fn somme_chiffres(depart: u32) -> u32 {
    let n = depart;
    // TODO: boucle tant que n > 0, en ajoutant le dernier chiffre à chaque tour.
    n % 10
}

fn main() {
    println!("1986 : {}", somme_chiffres(1986));
}
