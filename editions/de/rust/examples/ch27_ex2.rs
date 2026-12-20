struct Mitglied {
    name: String,
    alter: u32,
    aufgaben: u32,
}

fn main() {
    let mut oskar = Mitglied {
        name: String::from("Oskar"),
        alter: 12,
        aufgaben: 25,
    };
    oskar.aufgaben += 3;
    oskar.name.push_str(" Rostmeister");
    println!("{}: {} Aufgaben",
        oskar.name, oskar.aufgaben);
}
