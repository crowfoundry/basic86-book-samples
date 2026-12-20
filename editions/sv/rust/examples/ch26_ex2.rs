use std::io;

fn main() {
    println!("Hur gammal är hunden?");
    let mut textrad = String::new();
    io::stdin().read_line(&mut textrad).unwrap();
    let alder: i32 = textrad.trim().parse().unwrap();
    println!("I hundår blir det ungefär {}.",
        alder * 7);
}
