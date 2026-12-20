use std::io;

fn main() {
    println!("¿Cómo te llamas?");
    let mut nombre = String::new();
    io::stdin().read_line(&mut nombre).unwrap();
    println!("¡Hola, {}!", nombre.trim());
}
