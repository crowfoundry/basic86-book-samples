fn crier(texte: String) {
    println!("{texte} !!!");
}

fn main() {
    let nom = String::from("Option");
    crier(nom.clone());
    println!("{nom} est toujours là.");
}
