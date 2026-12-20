use std::io;

fn main() {
    println!("Wie alt ist der Hund?");
    let mut zeile = String::new();
    io::stdin().read_line(&mut zeile).unwrap();
    let alter: i32 = zeile.trim().parse().unwrap();
    println!("In Hundejahren ist das ungefähr {}.",
        alter * 7);
}
