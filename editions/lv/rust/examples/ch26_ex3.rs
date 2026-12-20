use std::io;

fn main() {
    println!("Cik vecs ir suns?");
    let mut vecums = String::new();
    io::stdin().read_line(&mut vecums).unwrap();
    let vecums: u32 = vecums.trim().parse().unwrap();
    println!("Nākamgad sunim būs {}.", vecums + 1);
}
