use std::io;

fn main() {
    println!("Come ti chiami?");
    let mut nome = String::new();
    io::stdin().read_line(&mut nome).unwrap();
    println!("Ciao, {}!", nome.trim());
}
