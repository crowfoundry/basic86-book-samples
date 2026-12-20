use std::io;

fn main() {
    println!("Wie heißt du?");
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    println!("Hallo, {}!", name.trim());
}
