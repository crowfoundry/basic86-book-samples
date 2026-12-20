struct Mitglied {
    name: String,
    alter: u32,
    aufgaben: u32,
}

fn main() {
    let laura = Mitglied {
        name: String::from("Laura"),
        alter: 12,
        aufgaben: 27,
    };
    println!("{} ist {} und hat {} Aufgaben gelöst.",
        laura.name, laura.alter, laura.aufgaben);
}
