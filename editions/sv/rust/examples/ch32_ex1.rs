#[derive(Debug, Clone, Copy, PartialEq)]
enum Trafikljus {
    Rod,
    Gul,
    Gron,
}

impl Trafikljus {
    fn nasta(self) -> Trafikljus {
        match self {
            Trafikljus::Rod => Trafikljus::Gron,
            Trafikljus::Gron => Trafikljus::Gul,
            Trafikljus::Gul => Trafikljus::Rod,
        }
    }
}

fn main() {
    let mut trafikljus = Trafikljus::Rod;
    for _ in 0..4 {
        println!("{:?}", trafikljus);
        trafikljus = trafikljus.nasta();
    }
}
