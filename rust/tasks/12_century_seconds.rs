// TASK: A century of seconds
// POINTS: 15
// BOOK: 13
// GOAL: Count the seconds in a year and in a hundred years. The century does
// not fit in an i32: choose a type that holds it.
// EXPECT:
// A year: 31536000 seconds
// A century: 3153600000 seconds
// END
fn main() {
    let seconds_per_year: i32 = 365 * 24 * 60 * 60;
    println!("A year: {seconds_per_year} seconds");
    // TODO: a century needs a bigger type for both boxes.
}
