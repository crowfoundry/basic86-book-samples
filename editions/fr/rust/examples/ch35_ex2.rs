fn rendre_pieces(montant: u32, piece: u32) -> u32 {
    let nombre = montant / piece;
    if nombre > 0 {
        println!("  {nombre} x {piece} c");
    }
    montant % piece
}

fn main() {
    let prix = 60;
    let paye = 200;
    let mut monnaie = paye - prix;
    println!("Monnaie : {monnaie} c");
    monnaie = rendre_pieces(monnaie, 100);
    monnaie = rendre_pieces(monnaie, 50);
    monnaie = rendre_pieces(monnaie, 20);
    monnaie = rendre_pieces(monnaie, 10);
    println!("Reste : {monnaie} c");
}
