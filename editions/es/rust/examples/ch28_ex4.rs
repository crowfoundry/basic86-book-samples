fn gritar(texto: String) {
    println!("¡¡¡{texto}!!!");
}

fn main() {
    let nombre = String::from("Option");
    gritar(nombre.clone());
    println!("{nombre} sigue aquí.");
}
