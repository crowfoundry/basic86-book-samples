use std::io;

fn main() {
    println!("Hur gammal är hunden?");
    let mut alder = String::new();
    io::stdin().read_line(&mut alder).unwrap();
    let alder: u32 = alder.trim().parse().unwrap();
    println!("Nästa år fyller han {}.", alder + 1);
}
