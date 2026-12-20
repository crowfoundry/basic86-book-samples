fn main() {
    let mut saludo = String::from("¡Hola");
    saludo.push_str(", ");
    saludo.push_str("Option");
    saludo.push('!');
    println!("{saludo}");
}
