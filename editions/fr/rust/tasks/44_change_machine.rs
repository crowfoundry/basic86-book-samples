// DÉFI: La machine à rendre la monnaie
// POINTS: 20
// LIVRE: 35
// BUT: Rends 87 centimes avec le moins de pièces possible (50, 20, 10, 5, 2,
// 1). N'affiche que les pièces utilisées, puis ce qui reste.
// ATTENDU:
// 1 x 50 centimes
// 1 x 20 centimes
// 1 x 10 centimes
// 1 x 5 centimes
// 1 x 2 centimes
// il reste : 0
// FIN
fn donner(montant: u32, piece: u32) -> u32 {
    let nombre = montant / piece;
    println!("{nombre} x {piece} centimes");
    montant % piece
}

fn main() {
    let mut reste = 87;
    reste = donner(reste, 50);
    println!("il reste : {reste}");
}
