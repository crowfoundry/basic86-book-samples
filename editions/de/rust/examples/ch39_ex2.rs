fn endquersumme(anfang: u64) -> u64 {
    let mut n = anfang;
    while n >= 10 {
        let mut summe = 0;
        while n > 0 {
            summe += n % 10;
            n /= 10;
        }
        n = summe;
    }
    n
}

fn main() {
    println!("86 -> {}", endquersumme(86));
    println!("1986 -> {}", endquersumme(1986));
    println!("2026 -> {}", endquersumme(2026));
    println!("999999 -> {}", endquersumme(999999));
}
