use std::io;

fn main() {
    let mut textrad = String::new();
    io::stdin().read_line(&mut textrad).unwrap();
    let alder: i32 = textrad.trim().parse().unwrap();
    println!("{}", alder * 7);
}
