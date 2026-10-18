// TASK: Seconds clock
// POINTS: 20
// BOOK: 12
// GOAL: Turn 100000 seconds into days, hours, minutes and seconds using only /
// and %.
// EXPECT:
// 100000 seconds is
// 1 days, 3 hours, 46 minutes and 40 seconds
// END
fn main() {
    let total = 100000;
    let days = total / 86400;
    // TODO: hours, minutes and seconds that are left over.
    println!("{total} seconds is");
    println!("{days} days");
}
