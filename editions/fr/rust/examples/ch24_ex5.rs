fn main() {
    let mut trouves: Vec<u32> = Vec::new();
    for n in 1..=50 {
        if n % 7 == 0 {
            trouves.push(n);
        }
    }
    println!("{} nombres trouvés.", trouves.len());
    println!("Le premier est {} et le dernier {}.",
        trouves[0], trouves[trouves.len() - 1]);
}
