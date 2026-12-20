// TASK: Collatz steps
// POINTS: 20
// BOOK: 35
// GOAL: Count the steps to reach 1: halve even numbers, turn odd ones into 3 x
// n + 1. Print the steps for 6 and for 27.
// EXPECT:
// 6 takes 8 steps
// 27 takes 111 steps
// END
fn steps(start: u64) -> u64 {
    let n = start;
    // TODO: loop until n is 1, counting the steps.
    n - start
}

fn main() {
    println!("6 takes {} steps", steps(6));
}
