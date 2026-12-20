use std::io;

fn main() {
    let mut riga = String::new();
    io::stdin().read_line(&mut riga).unwrap();
    let eta: i32 = riga.trim().parse().unwrap();
    println!("{}", eta * 7);
}
