// A mistake on purpose, from chapter 39, "Ideas for long evenings", page 157.
// The ZM-801 does not know this part of Rust, so it refused it.
// Real Rust knows it: this one runs on your computer.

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
