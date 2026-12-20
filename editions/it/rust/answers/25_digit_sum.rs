fn somma_cifre(inizio: u32) -> u32 {
    let mut n = inizio;
    let mut somma = 0;
    while n > 0 {
        somma += n % 10;
        n /= 10;
    }
    somma
}

fn main() {
    println!("1986: {}", somma_cifre(1986));
    println!("2026: {}", somma_cifre(2026));
    println!("99999: {}", somma_cifre(99999));
}
