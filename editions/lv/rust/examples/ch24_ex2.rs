fn main() {
    let temperaturas = [4, 7, 6, 9, 12, 10, 8];
    let mut summa = 0;
    for i in 0..temperaturas.len() {
        summa += temperaturas[i];
    }
    println!("Summa: {summa}");
    println!("Vidēji: {} grādi", summa / 7);
}
