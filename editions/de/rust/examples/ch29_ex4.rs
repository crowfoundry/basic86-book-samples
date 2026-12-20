struct Mitglied {
    name: String,
    aufgaben: u32,
}

fn beschreibe(mitglied: &Mitglied) {
    println!("{} hat {} Aufgaben gelöst.",
        mitglied.name, mitglied.aufgaben);
}

fn main() {
    let lina = Mitglied {
        name: String::from("Lina"),
        aufgaben: 31,
    };
    beschreibe(&lina);
    beschreibe(&lina);
    println!("Die Karte steckt noch im Kasten: {}",
        lina.name);
}
