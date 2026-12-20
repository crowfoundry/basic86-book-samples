struct Medlem {
    namn: String,
    alder: u32,
    uppgifter: u32,
}

fn main() {
    let mut oskar = Medlem {
        namn: String::from("Oskar"),
        alder: 12,
        uppgifter: 25,
    };
    oskar.uppgifter += 3;
    oskar.namn.push_str(" Rostberg");
    println!("{}: {} uppgifter",
        oskar.namn, oskar.uppgifter);
}
