struct Membre {
    nom: String,
    age: u32,
}

fn anniversaire(membre: &mut Membre) {
    membre.age += 1;
}

fn main() {
    let mut gus = Membre {
        nom: String::from("Gus"),
        age: 12,
    };
    anniversaire(&mut gus);
    anniversaire(&mut gus);
    println!("{} a maintenant {} ans.",
        gus.nom, gus.age);
}
