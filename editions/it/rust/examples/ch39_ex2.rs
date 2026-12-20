fn radice_cifre(inizio: u64) -> u64 {
    let mut n = inizio;
    while n >= 10 {
        let mut somma = 0;
        while n > 0 {
            somma += n % 10;
            n /= 10;
        }
        n = somma;
    }
    n
}

fn main() {
    println!("86 -> {}", radice_cifre(86));
    println!("1986 -> {}", radice_cifre(1986));
    println!("2026 -> {}", radice_cifre(2026));
    println!("999999 -> {}", radice_cifre(999999));
}
