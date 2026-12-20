fn contar_bytes(texto: &String) -> usize {
    texto.len()
}

fn main() {
    let nombre = String::from("Option");
    let n = contar_bytes(&nombre);
    println!("{nombre} tiene {n} bytes.");
}
