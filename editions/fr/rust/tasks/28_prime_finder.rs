// DÉFI: Le chercheur de nombres premiers
// POINTS: 20
// LIVRE: 22
// BUT: Affiche tous les nombres premiers de 1 à 50 sur une ligne. Un nombre
// premier ne se divise que par 1 et par lui-même.
// ATTENDU:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
// FIN
fn est_premier(n: u32) -> bool {
    // TODO: essaie les diviseurs à partir de 2 tant que d * d <= n.
    n > 1
}

fn main() {
    for n in 1..=10 {
        if est_premier(n) {
            print!("{n} ");
        }
    }
    println!();
}
