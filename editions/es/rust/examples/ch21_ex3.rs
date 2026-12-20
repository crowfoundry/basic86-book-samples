fn informe_paseo(perro: &str, minutos: i32,
    charcos: i32) {
    println!(
        "{} paseó {} minutos y encontró {} charcos.",
        perro, minutos, charcos
    );
}

fn main() {
    informe_paseo("Option", 25, 3);
    informe_paseo("Option", 40, 7);
}
