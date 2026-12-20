fn main() {
    let palabra = String::from("Option sale de paseo");
    let mut recuento = 0;
    for c in palabra.chars() {
        if c == 'o' {
            recuento += 1;
        }
    }
    println!("La letra o sale {recuento} veces.");
}
