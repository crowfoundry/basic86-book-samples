fn main() {
    let mut trovati: Vec<u32> = Vec::new();
    for n in 1..=50 {
        if n % 7 == 0 {
            trovati.push(n);
        }
    }
    println!("Trovati {} numeri.", trovati.len());
    println!("Il primo è {} e l'ultimo è {}.",
        trovati[0], trovati[trovati.len() - 1]);
}
