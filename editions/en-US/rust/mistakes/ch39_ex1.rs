fn digital_root(start: u64) -> u64 {
    let mut n = start;
    while n >= 10 {
        let mut sum = 0;
        for c in n.to_string().chars() {
            sum += c as u64 - '0' as u64;
        }
        n = sum;
    }
    n
}

fn main() {
    println!("1986 -> {}", digital_root(1986));
}
