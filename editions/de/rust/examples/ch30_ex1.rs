struct Mitglied {
    name: String,
    alter: u32,
}

fn geburtstag(mitglied: &mut Mitglied) {
    mitglied.alter += 1;
}

fn main() {
    let mut gus = Mitglied {
        name: String::from("Gus"),
        alter: 12,
    };
    geburtstag(&mut gus);
    geburtstag(&mut gus);
    println!("{} ist jetzt {}.", gus.name, gus.alter);
}
