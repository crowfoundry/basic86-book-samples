fn digital_root(start: u64) -> u64 {
    let mut n = start;
    while n >= 10 {
        let mut sum = 0;
        while n > 0 {
            sum += n % 10;
            n /= 10;
        }
        n = sum;
    }
    n
}

fn main() {
    println!("86 -> {}", digital_root(86));
    println!("1986 -> {}", digital_root(1986));
    println!("2026 -> {}", digital_root(2026));
    println!("999999 -> {}", digital_root(999999));
}
