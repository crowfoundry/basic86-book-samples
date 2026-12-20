fn compter_octets(texte: &String) -> usize {
    texte.len()
}

fn main() {
    let nom = String::from("Option");
    let n = compter_octets(&nom);
    println!("{nom} a {n} octets.");
}
