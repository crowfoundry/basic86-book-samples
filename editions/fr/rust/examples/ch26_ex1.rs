use std::io;

fn main() {
    println!("Comment tu t'appelles ?");
    let mut nom = String::new();
    io::stdin().read_line(&mut nom).unwrap();
    println!("Bonjour, {} !", nom.trim());
}
