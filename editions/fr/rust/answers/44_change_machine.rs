fn donner(montant: u32, piece: u32) -> u32 {
    let nombre = montant / piece;
    if nombre > 0 {
        println!("{nombre} x {piece} centimes");
    }
    montant % piece
}

fn main() {
    let mut reste = 87;
    reste = donner(reste, 50);
    reste = donner(reste, 20);
    reste = donner(reste, 10);
    reste = donner(reste, 5);
    reste = donner(reste, 2);
    reste = donner(reste, 1);
    println!("il reste : {reste}");
}
