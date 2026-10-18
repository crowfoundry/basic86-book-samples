// TASK: Prime finder
// POINTS: 20
// BOOK: 22
// GOAL: Print all prime numbers from 1 to 50 on one line. A prime divides only
// by 1 and itself.
// EXPECT:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 
// END
fn is_prime(n: u32) -> bool {
    // TODO: try divisors from 2 while d * d <= n.
    n > 1
}

fn main() {
    for n in 1..=10 {
        if is_prime(n) {
            print!("{n} ");
        }
    }
    println!();
}
