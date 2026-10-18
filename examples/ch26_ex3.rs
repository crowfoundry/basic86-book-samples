use std::io;

fn main() {
    println!("How old is the dog?");
    let mut age = String::new();
    io::stdin().read_line(&mut age).unwrap();
    let age: u32 = age.trim().parse().unwrap();
    println!("Next year he will be {}.", age + 1);
}
