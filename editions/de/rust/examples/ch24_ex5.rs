fn main() {
    let mut gefunden: Vec<u32> = Vec::new();
    for n in 1..=50 {
        if n % 7 == 0 {
            gefunden.push(n);
        }
    }
    println!("{} Zahlen gefunden.", gefunden.len());
    println!("Die erste ist {}, die letzte {}.",
        gefunden[0], gefunden[gefunden.len() - 1]);
}
