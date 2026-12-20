// TASK: Seconds clock
// POINTS: 20
// BOOK: 12
// GOAL: Turn 100000 seconds into days, hours, minutes and seconds using only /
// and %.
// EXPECT:
// Converting 100000 seconds:
// 1 d, 3 h, 46 min, 40 s
// END
fn main() {
    let total = 100000;
    let days = total / 86400;
    // TODO: hours, minutes and seconds that are left over.
    println!("Converting {total} seconds:");
    println!("{days} d");
}
