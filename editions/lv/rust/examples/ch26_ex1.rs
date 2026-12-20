use std::io;

fn main() {
    println!("Kā tevi sauc?");
    let mut vards = String::new();
    io::stdin().read_line(&mut vards).unwrap();
    println!("Sveiki, {}!", vards.trim());
}
