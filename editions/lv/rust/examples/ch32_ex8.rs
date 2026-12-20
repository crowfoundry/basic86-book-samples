use std::io;

fn main() {
    let mut rindina = String::new();
    io::stdin().read_line(&mut rindina).unwrap();
    match rindina.trim().parse::<i32>() {
        Ok(n) => println!("Suņu gados: {}", n * 7),
        Err(e) => println!("Nav skaitlis: {e}."),
    }
}
