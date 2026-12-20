struct Membre {
    nom: String,
    age: u32,
    taches: u32,
}

fn anniversaire(membre: Membre) -> Membre {
    let mut fiche = membre;
    fiche.age += 1;
    fiche
}

fn main() {
    let gus = Membre {
        nom: String::from("Gus"),
        age: 12,
        taches: 9,
    };
    let gus = anniversaire(gus);
    print!("Joyeux anniversaire, {} ! ", gus.nom);
    println!(
        "{} ans maintenant, et {} tâches résolues.",
        gus.age, gus.taches
    );
}
