fn slutsiffra(borjan: u64) -> u64 {
    let mut n = borjan;
    while n >= 10 {
        let mut summa = 0;
        while n > 0 {
            summa += n % 10;
            n /= 10;
        }
        n = summa;
    }
    n
}

fn main() {
    println!("86 -> {}", slutsiffra(86));
    println!("1986 -> {}", slutsiffra(1986));
    println!("2026 -> {}", slutsiffra(2026));
    println!("999999 -> {}", slutsiffra(999999));
}
