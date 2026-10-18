use std::io;

fn main() {
    let mut line = String::new();
    io::stdin().read_line(&mut line).unwrap();
    match line.trim().parse::<i32>() {
        Ok(age) => println!("Dog years: {}", age * 7),
        Err(e) => println!("Not a number: {e}."),
    }
}
