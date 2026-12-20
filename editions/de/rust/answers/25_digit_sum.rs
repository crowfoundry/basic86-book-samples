fn quersumme(anfang: u32) -> u32 {
    let mut n = anfang;
    let mut summe = 0;
    while n > 0 {
        summe += n % 10;
        n /= 10;
    }
    summe
}

fn main() {
    println!("1986: {}", quersumme(1986));
    println!("2026: {}", quersumme(2026));
    println!("99999: {}", quersumme(99999));
}
