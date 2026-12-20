struct Membre {
    nom: String,
    taches: u32,
}

fn decrire(membre: &Membre) {
    println!("{} a résolu {} tâches.",
        membre.nom, membre.taches);
}

fn main() {
    let lina = Membre {
        nom: String::from("Lina"),
        taches: 31,
    };
    decrire(&lina);
    decrire(&lina);
    println!("La fiche est encore dans la boîte : {}",
        lina.nom);
}
