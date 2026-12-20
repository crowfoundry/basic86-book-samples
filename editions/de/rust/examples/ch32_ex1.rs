#[derive(Debug, Clone, Copy, PartialEq)]
enum Ampel {
    Rot,
    Gelb,
    Gruen,
}

impl Ampel {
    fn naechste(self) -> Ampel {
        match self {
            Ampel::Rot => Ampel::Gruen,
            Ampel::Gruen => Ampel::Gelb,
            Ampel::Gelb => Ampel::Rot,
        }
    }
}

fn main() {
    let mut ampel = Ampel::Rot;
    for _ in 0..4 {
        println!("{:?}", ampel);
        ampel = ampel.naechste();
    }
}
