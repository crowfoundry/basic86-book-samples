// TASK: Perfect numbers, fast
// POINTS: 30
// BOOK: 22
// GOAL: Find every perfect number below 10000. Checking every divisor runs out
// of fuel: divisors come in pairs, so test only while d * d <= n.
// EXPECT:
// 6 is perfect
// 28 is perfect
// 496 is perfect
// 8128 is perfect
// END
fn divisor_sum(n: u32) -> u32 {
    let mut sum = 0;
    for d in 1..n {
        if n % d == 0 {
            sum += d;
        }
    }
    sum
}

fn main() {
    // This works, but too slowly for the ZM-801. Make divisor_sum faster.
    for n in 2..10000 {
        if divisor_sum(n) == n {
            println!("{n} is perfect");
        }
    }
}
