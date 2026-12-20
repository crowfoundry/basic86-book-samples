fn grida(testo: String) {
    println!("{testo}!!!");
}

fn main() {
    let nome = String::from("Option");
    grida(nome.clone());
    println!("{nome} è ancora qui.");
}
