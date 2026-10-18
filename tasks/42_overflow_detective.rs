// TASK: Overflow detective
// POINTS: 15
// BOOK: 34
// GOAL: This program panics: 15! does not fit in an i32. Find the right type
// so that both lines print.
// EXPECT:
// 10! = 3628800
// 15! = 1307674368000
// END
fn factorial(n: i32) -> i32 {
    let mut result = 1;
    for i in 1..=n {
        result *= i;
    }
    result
}

fn main() {
    println!("10! = {}", factorial(10));
    println!("15! = {}", factorial(15));
}
