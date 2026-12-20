use std::io;

fn main() {
    let mut zeile = String::new();
    io::stdin().read_line(&mut zeile).unwrap();
    let alter: i32 = zeile.trim().parse().unwrap();
    println!("{}", alter * 7);
}
