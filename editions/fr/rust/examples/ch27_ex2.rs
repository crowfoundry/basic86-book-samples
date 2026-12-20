struct Membre {
    nom: String,
    age: u32,
    taches: u32,
}

fn main() {
    let mut oskar = Membre {
        nom: String::from("Oskar"),
        age: 12,
        taches: 25,
    };
    oskar.taches += 3;
    oskar.nom.push_str(" Rouillard");
    println!("{} : {} tâches",
        oskar.nom, oskar.taches);
}
