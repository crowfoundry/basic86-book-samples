enum Ampel {
    Rot,
    Gelb,
    Gruen,
}

fn main() {
    let ampel = Ampel::Gelb;
    match ampel {
        Ampel::Rot => println!("Stehen"),
        Ampel::Gruen => println!("Gehen"),
    }
}
