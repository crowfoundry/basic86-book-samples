// DÉFI: La caisse qui arrondit
// POINTS: 15
// LIVRE: 36
// BUT: La boulangerie n'a pas de pièces de 1 et 2 centimes, donc sa caisse
// arrondit chaque total aux 5 centimes les plus proches. Termine
// arrondi5() et additionne ce qui a été payé pour les quatre paniers.
// ATTENDU:
// 118 c -> à payer 120 c
// 241 c -> à payer 240 c
// 99 c -> à payer 100 c
// 300 c -> à payer 300 c
// Payé aujourd'hui : 760 c
// FIN
fn arrondi5(centimes: u32) -> u32 {
    // TODO: arrondis aux 5 centimes les plus proches (2 vers le bas, 3 vers le haut).
    centimes
}

fn main() {
    let paniers: [u32; 4] = [118, 241, 99, 300];
    for total in paniers {
        let a_payer = arrondi5(total);
        println!("{total} c -> à payer {a_payer} c");
    }
    // TODO: additionne ce qui a été payé et affiche la dernière ligne.
}
