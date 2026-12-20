#[derive(Debug, Clone, Copy, PartialEq)]
enum Luksofors {
    Sarkans,
    Dzeltens,
    Zals,
}

impl Luksofors {
    fn nakamais(self) -> Luksofors {
        match self {
            Luksofors::Sarkans => Luksofors::Zals,
            Luksofors::Zals => Luksofors::Dzeltens,
            Luksofors::Dzeltens => Luksofors::Sarkans,
        }
    }
}

fn main() {
    let mut luksofors = Luksofors::Sarkans;
    for _ in 0..4 {
        println!("{:?}", luksofors);
        luksofors = luksofors.nakamais();
    }
}
