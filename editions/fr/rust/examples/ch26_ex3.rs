use std::io;

fn main() {
    println!("Quel âge a le chien ?");
    let mut age = String::new();
    io::stdin().read_line(&mut age).unwrap();
    let age: u32 = age.trim().parse().unwrap();
    println!("Dans un an, il aura {} ans.", age + 1);
}
