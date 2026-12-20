// TASK: Largest of three
// POINTS: 10
// BOOK: 22
// GOAL: Write largest(a, b, c) that gives back the biggest of three numbers,
// and print it for the three examples.
// EXPECT:
// 9
// -2
// 7
// END
fn largest(a: i32, b: i32, c: i32) -> i32 {
    // TODO: compare all three.
    if a > b { a } else { b + c - c }
}

fn main() {
    println!("{}", largest(3, 9, 4));
}
