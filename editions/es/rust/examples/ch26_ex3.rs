use std::io;

fn main() {
    println!("¿Cuántos años tiene el perro?");
    let mut edad = String::new();
    io::stdin().read_line(&mut edad).unwrap();
    let edad: u32 = edad.trim().parse().unwrap();
    println!("El año que viene tendrá {}.", edad + 1);
}
