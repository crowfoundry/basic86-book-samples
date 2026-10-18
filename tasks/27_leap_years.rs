// TASK: Leap years
// POINTS: 15
// BOOK: 22
// GOAL: Print every leap year from 1984 to 2028 on one line, then how many
// there were. A year is a leap year if it divides by 4 but not by 100,
// or if it divides by 400.
// EXPECT:
// 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028 
// 12 leap years
// END
fn is_leap(year: i32) -> bool {
    // TODO: use the full rule.
    year % 4 == 0
}

fn main() {
    println!("{}", is_leap(2000));
}
