enum Feu {
    Rouge,
    Jaune,
    Vert,
}

fn main() {
    let feu = Feu::Jaune;
    match feu {
        Feu::Rouge => println!("Stop"),
        Feu::Vert => println!("On passe"),
    }
}
