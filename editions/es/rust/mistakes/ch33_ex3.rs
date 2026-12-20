fn gritar(nombre: &str) -> &str {
    let mut grito = String::from(nombre);
    grito.push('!');
    &grito
}

fn main() {
    println!("{}", gritar("Option"));
}
