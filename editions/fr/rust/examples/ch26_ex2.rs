use std::io;

fn main() {
    println!("Quel âge a le chien ?");
    let mut ligne = String::new();
    io::stdin().read_line(&mut ligne).unwrap();
    let age: i32 = ligne.trim().parse().unwrap();
    println!("En années de chien, ça fait environ {}.",
        age * 7);
}
