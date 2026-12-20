use std::io;

fn main() {
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).unwrap();
    match linea.trim().parse::<i32>() {
        Ok(edad) => println!("En años de perro: {}",
            edad * 7),
        Err(e) => println!("No es un número: {e}."),
    }
}
