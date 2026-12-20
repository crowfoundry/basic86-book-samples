fn siffersumma(borjan: u32) -> u32 {
    let mut n = borjan;
    let mut summa = 0;
    while n > 0 {
        summa += n % 10;
        n /= 10;
    }
    summa
}

fn main() {
    println!("1986: {}", siffersumma(1986));
    println!("2026: {}", siffersumma(2026));
    println!("99999: {}", siffersumma(99999));
}
