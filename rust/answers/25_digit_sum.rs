fn digit_sum(start: u32) -> u32 {
    let mut n = start;
    let mut sum = 0;
    while n > 0 {
        sum += n % 10;
        n /= 10;
    }
    sum
}

fn main() {
    println!("1986: {}", digit_sum(1986));
    println!("2026: {}", digit_sum(2026));
    println!("99999: {}", digit_sum(99999));
}
