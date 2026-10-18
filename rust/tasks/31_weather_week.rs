// TASK: A week of weather
// POINTS: 25
// BOOK: 24
// GOAL: Find the coldest and the warmest day (as day numbers, starting at 1),
// the whole-degree average, and list every day warmer than the average
// on one line.
// EXPECT:
// Coldest: day 2 with -1 degrees
// Warmest: day 6 with 11 degrees
// Average: 4 degrees
// Warmer than average: day 3 day 4 day 5 day 6
// END
fn main() {
    let temps = [3, -1, 5, 8, 6, 11, 2];
    let mut sum = 0;
    for i in 0..temps.len() {
        sum += temps[i];
    }
    println!("Sum: {sum}");
    // TODO: coldest, warmest, average, and the warmer days.
}
