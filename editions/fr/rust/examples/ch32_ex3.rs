enum Paiement {
    Centimes(u32),
    Bouton,
}

fn decrire(p: Paiement) {
    match p {
        Paiement::Centimes(n) if n >= 100 => {
            println!("{n} c : une grosse pièce !");
        }
        Paiement::Centimes(n) => println!("{n} c"),
        Paiement::Bouton => println!("Un bouton !"),
    }
}

fn main() {
    decrire(Paiement::Centimes(20));
    decrire(Paiement::Bouton);
    decrire(Paiement::Centimes(200));
}
