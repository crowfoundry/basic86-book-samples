struct Membre {
    nom: String,
    age: u32,
    taches: u32,
}

fn main() {
    let laura = Membre {
        nom: String::from("Laura"),
        age: 12,
        taches: 27,
    };
    println!("{} a {} ans et a résolu {} tâches.",
        laura.nom, laura.age, laura.taches);
}
