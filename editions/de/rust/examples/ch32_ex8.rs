use std::io;

fn main() {
    let mut zeile = String::new();
    io::stdin().read_line(&mut zeile).unwrap();
    match zeile.trim().parse::<i32>() {
        Ok(alter) => {
            println!("Hundejahre: {}", alter * 7);
        }
        Err(e) => println!("Keine Zahl: {e}."),
    }
}
