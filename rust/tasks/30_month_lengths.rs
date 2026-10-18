// TASK: Month lengths
// POINTS: 15
// BOOK: 23
// GOAL: Print how many days every month has (no leap year) using one match
// with | for the months that share a length, then the total for the
// year.
// EXPECT:
// Month 1: 31 days
// Month 2: 28 days
// Month 3: 31 days
// Month 4: 30 days
// Month 5: 31 days
// Month 6: 30 days
// Month 7: 31 days
// Month 8: 31 days
// Month 9: 30 days
// Month 10: 31 days
// Month 11: 30 days
// Month 12: 31 days
// A year: 365 days
// END
fn main() {
    for month in 1..=12 {
        let days = 31; // TODO: a match decides the days.
        println!("Month {month}: {days} days");
    }
    // TODO: add up the whole year.
}
