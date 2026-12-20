use std::io;

fn main() {
    let mut textrad = String::new();
    io::stdin().read_line(&mut textrad).unwrap();
    match textrad.trim().parse::<i32>() {
        Ok(alder) => println!("Hundår: {}", alder * 7),
        Err(e) => println!("Inget tal: {e}."),
    }
}
