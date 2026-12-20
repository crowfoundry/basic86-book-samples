// TASK: Shop till
// POINTS: 25
// BOOK: 26
// GOAL: The first input line says how many prices follow. Read every price,
// print each item, then the total, the dearest item and the average
// (whole cents). TEST brings its own five prices.
// INPUT:
// 5
// 120
// 85
// 240
// 60
// 99
// END
// EXPECT:
// Item 1: 120 c
// Item 2: 85 c
// Item 3: 240 c
// Item 4: 60 c
// Item 5: 99 c
// Total: 604 c
// Dearest: 240 c
// Average: 120 c
// END
use std::io;

fn main() {
    let mut line = String::new();
    io::stdin().read_line(&mut line).unwrap();
    let count: u32 = line.trim().parse().unwrap();
    println!("{count} items");
    // TODO: read count prices, one per line, and add them up.
}
