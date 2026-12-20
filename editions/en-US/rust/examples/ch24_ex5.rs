fn main() {
    let mut found: Vec<u32> = Vec::new();
    for n in 1..=50 {
        if n % 7 == 0 {
            found.push(n);
        }
    }
    println!("Found {} numbers.", found.len());
    println!("The first is {} and the last is {}.",
        found[0], found[found.len() - 1]);
}
