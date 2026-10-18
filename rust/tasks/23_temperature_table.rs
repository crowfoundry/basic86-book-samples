// TASK: Temperature table
// POINTS: 10
// BOOK: 21
// GOAL: Write a function that turns Celsius into Fahrenheit (C x 9 / 5 + 32)
// and print a table for 0, 10, 20, 30 and 40.
// EXPECT:
// C    F
// 0  32
// 10  50
// 20  68
// 30  86
// 40  104
// END
fn to_fahrenheit(c: i32) -> i32 {
    // TODO: return the right number.
    c
}

fn main() {
    println!("C    F");
    println!("0  {}", to_fahrenheit(0));
}
