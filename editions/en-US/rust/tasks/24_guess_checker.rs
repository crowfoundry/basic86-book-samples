// TASK: Guess checker
// POINTS: 10
// BOOK: 21
// GOAL: The secret number is 43. Check the guesses 50, 25, 37, 44 and 43 and
// say too low, too high or correct.
// EXPECT:
// 50: too high
// 25: too low
// 37: too low
// 44: too high
// 43: correct!
// END
fn check(guess: i32, secret: i32) {
    // TODO: three answers, not one.
    println!("{guess}: {}", guess == secret);
}

fn main() {
    let secret = 43;
    check(50, secret);
}
