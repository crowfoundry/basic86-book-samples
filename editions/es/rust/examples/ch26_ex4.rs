use std::io;

fn main() {
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).unwrap();
    let edad: i32 = linea.trim().parse().unwrap();
    println!("{}", edad * 7);
}
