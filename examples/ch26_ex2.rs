use std::io;

fn main() {
    println!("How old is the dog?");
    let mut line = String::new();
    io::stdin().read_line(&mut line).unwrap();
    let age: i32 = line.trim().parse().unwrap();
    println!("In dog years that is about {}.",
        age * 7);
}
