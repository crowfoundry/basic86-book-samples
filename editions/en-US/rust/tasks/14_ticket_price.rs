// TASK: Ticket prices
// POINTS: 15
// BOOK: 15
// GOAL: Under 4 is free, under 16 pays 250 c, 65 and over pays 300 c, everyone
// else 500 c. Use if as a value for ages 9 and 70.
// EXPECT:
// Age 9: 250 c
// Age 70: 300 c
// END
fn main() {
    let age = 9;
    let price = if age < 16 { 250 } else { 500 };
    println!("Age {age}: {price} c");
    // TODO: all four prices, then age 70 too.
}
