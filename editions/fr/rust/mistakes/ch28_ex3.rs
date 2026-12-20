fn crier(texte: String) {
    println!("{texte} !!!");
}

fn main() {
    let nom = String::from("Option");
    crier(nom);
    println!("{nom}");
}
