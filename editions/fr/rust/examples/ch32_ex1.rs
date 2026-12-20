#[derive(Debug, Clone, Copy, PartialEq)]
enum Feu {
    Rouge,
    Jaune,
    Vert,
}

impl Feu {
    fn suivant(self) -> Feu {
        match self {
            Feu::Rouge => Feu::Vert,
            Feu::Vert => Feu::Jaune,
            Feu::Jaune => Feu::Rouge,
        }
    }
}

fn main() {
    let mut feu = Feu::Rouge;
    for _ in 0..4 {
        println!("{:?}", feu);
        feu = feu.suivant();
    }
}
