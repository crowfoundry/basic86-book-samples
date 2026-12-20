use std::io;

fn main() {
    let mut ligne = String::new();
    io::stdin().read_line(&mut ligne).unwrap();
    match ligne.trim().parse::<i32>() {
        Ok(age) => {
            let chien = age * 7;
            println!("En années de chien : {chien}");
        }
        Err(e) => println!("Pas un nombre : {e}."),
    }
}
