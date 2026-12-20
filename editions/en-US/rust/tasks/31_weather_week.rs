// TASK: A week of weather
// POINTS: 25
// BOOK: 24
// GOAL: Find the coldest and the warmest day (as day numbers, starting at 1),
// the whole-degree average, and list every day warmer than the average
// on one line.
// EXPECT:
// Coldest: day 2 with 30 °F
// Warmest: day 6 with 52 °F
// Average: 40 °F
// Warmer than average: day 3 day 4 day 5 day 6
// END
fn main() {
    let temps = [37, 30, 41, 46, 43, 52, 36];
    let mut sum = 0;
    for i in 0..temps.len() {
        sum += temps[i];
    }
    println!("Sum: {sum}");
    // TODO: coldest, warmest, average, and the warmer days.
}
