use std::io;

fn main() {
    println!("¿Cuántos años tiene el perro?");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).unwrap();
    let edad: i32 = linea.trim().parse().unwrap();
    println!("En años de perro son unos {}.",
        edad * 7);
}
