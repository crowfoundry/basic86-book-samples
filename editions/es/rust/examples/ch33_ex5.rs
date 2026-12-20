fn mas_largo<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let perro = String::from("Option");
    let chica = String::from("Laura");
    let ganador = mas_largo(&perro, &chica);
    println!("El nombre más largo es {ganador}.");
}
