use std::io;

fn main() {
    let mut riga = String::new();
    io::stdin().read_line(&mut riga).unwrap();
    match riga.trim().parse::<i32>() {
        Ok(eta) =>
            println!("Anni da cane: {}", eta * 7),
        Err(e) => println!("Non è un numero: {e}."),
    }
}
