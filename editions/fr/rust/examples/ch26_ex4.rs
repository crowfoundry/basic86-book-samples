use std::io;

fn main() {
    let mut ligne = String::new();
    io::stdin().read_line(&mut ligne).unwrap();
    let age: i32 = ligne.trim().parse().unwrap();
    println!("{}", age * 7);
}
