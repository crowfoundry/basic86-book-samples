fn divisor_sum(n: u32) -> u32 {
    // divisors come in pairs: d and n / d,
    // so stop at the square root
    let mut sum = 1;
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            sum += d;
            let other = n / d;
            if other != d {
                sum += other;
            }
        }
        d += 1;
    }
    sum
}

fn main() {
    for n in 2..10000 {
        if divisor_sum(n) == n {
            println!("{n} is perfect");
        }
    }
}
