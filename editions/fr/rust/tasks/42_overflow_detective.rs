// DÉFI: Le détective des débordements
// POINTS: 15
// LIVRE: 34
// BUT: Ce programme panique : 15! ne tient pas dans un i32. Trouve le bon
// type pour que les deux lignes s'affichent.
// ATTENDU:
// 10! = 3628800
// 15! = 1307674368000
// FIN
fn factorielle(n: i32) -> i32 {
    let mut resultat = 1;
    for i in 1..=n {
        resultat *= i;
    }
    resultat
}

fn main() {
    println!("10! = {}", factorielle(10));
    println!("15! = {}", factorielle(15));
}
