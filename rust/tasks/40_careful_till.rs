// TASK: The careful till
// POINTS: 30
// BOOK: 32
// GOAL: Read six lines. Parse each with parse::<u32>() and match: add the good
// prices to a Vec, and report the bad lines with their reason. Then
// print the count and total, and the dearest price from a function that
// gives back Option<u32>. TEST brings its own input.
// INPUT:
// 120
// 8O
// 240
// 
// -5
// 99
// END
// EXPECT:
// Line 2: "8O" is not a price (invalid digit found in string)
// Line 4: "" is not a price (cannot parse integer from empty string)
// Line 5: "-5" is not a price (invalid digit found in string)
// 3 prices, total 459 c
// Dearest: 240 c
// END
use std::io;

// TODO: fn dearest(prices: &Vec<u32>) -> Option<u32>

fn main() {
    let mut prices: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut line = String::new();
        io::stdin().read_line(&mut line).unwrap();
        let p: u32 = line.trim().parse().unwrap(); // TODO: match instead
        println!("Line {n}: {p}");
        prices.push(p);
    }
    println!("{} prices", prices.len());
}
