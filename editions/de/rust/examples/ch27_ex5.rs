struct Mitglied {
    name: String,
    alter: u32,
    aufgaben: u32,
}

fn geburtstag(mitglied: Mitglied) -> Mitglied {
    let mut karte = mitglied;
    karte.alter += 1;
    karte
}

fn main() {
    let gus = Mitglied {
        name: String::from("Gus"),
        alter: 12,
        aufgaben: 9,
    };
    let gus = geburtstag(gus);
    print!("Alles Gute, {}! ", gus.name);
    println!("Jetzt {}, mit {} gelösten Aufgaben.",
        gus.alter, gus.aufgaben);
}
