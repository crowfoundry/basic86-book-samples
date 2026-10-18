// TASK: Digit sum
// POINTS: 15
// BOOK: 22
// GOAL: Add up the digits of 1986, 2026 and 99999. Hint: n % 10 is the last
// digit and n / 10 drops it.
// EXPECT:
// 1986: 24
// 2026: 10
// 99999: 45
// END
fn digit_sum(start: u32) -> u32 {
    let n = start;
    // TODO: loop while n > 0, adding the last digit each time.
    n % 10
}

fn main() {
    println!("1986: {}", digit_sum(1986));
}
