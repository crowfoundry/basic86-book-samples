fn steps(start: u64) -> u64 {
    let mut n = start;
    let mut count = 0;
    while n != 1 {
        if n % 2 == 0 {
            n /= 2;
        } else {
            n = 3 * n + 1;
        }
        count += 1;
    }
    count
}

fn main() {
    println!("6 takes {} steps", steps(6));
    println!("27 takes {} steps", steps(27));
}
