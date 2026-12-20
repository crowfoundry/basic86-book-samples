// DÉFI: Les nombres parfaits, en vitesse
// POINTS: 30
// LIVRE: 22
// BUT: Trouve tous les nombres parfaits en dessous de 10000. Tester tous les
// diviseurs épuise le carburant : les diviseurs vont par paires, donc
// teste seulement tant que d * d <= n.
// ATTENDU:
// 6 est parfait
// 28 est parfait
// 496 est parfait
// 8128 est parfait
// FIN
fn somme_diviseurs(n: u32) -> u32 {
    let mut somme = 0;
    for d in 1..n {
        if n % d == 0 {
            somme += d;
        }
    }
    somme
}

fn main() {
    // Ça marche, mais trop lentement pour le ZM-801. Accélère somme_diviseurs.
    for n in 2..10000 {
        if somme_diviseurs(n) == n {
            println!("{n} est parfait");
        }
    }
}
