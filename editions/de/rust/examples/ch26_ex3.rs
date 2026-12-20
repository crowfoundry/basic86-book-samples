use std::io;

fn main() {
    println!("Wie alt ist der Hund?");
    let mut alter = String::new();
    io::stdin().read_line(&mut alter).unwrap();
    let alter: u32 = alter.trim().parse().unwrap();
    println!("Nächstes Jahr wird er {}.", alter + 1);
}
