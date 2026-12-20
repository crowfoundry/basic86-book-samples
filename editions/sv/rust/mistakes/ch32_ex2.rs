enum Trafikljus {
    Rod,
    Gul,
    Gron,
}

fn main() {
    let trafikljus = Trafikljus::Gul;
    match trafikljus {
        Trafikljus::Rod => println!("Stanna"),
        Trafikljus::Gron => println!("Kör"),
    }
}
