use std::io;

fn main() {
    println!("Cik vecs ir suns?");
    let mut rindina = String::new();
    io::stdin().read_line(&mut rindina).unwrap();
    let vecums: i32 = rindina.trim().parse().unwrap();
    println!("Suņu gados tas ir apmēram {}.",
        vecums * 7);
}
