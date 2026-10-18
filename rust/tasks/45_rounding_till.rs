// TASK: The rounding till
// POINTS: 15
// BOOK: 36
// GOAL: The bakery has no 1 and 2 cent coins, so its till rounds every total
// to the nearest 5 cents. Finish round5() and add up what was paid for
// all four baskets.
// EXPECT:
// 118 c -> pay 120 c
// 241 c -> pay 240 c
// 99 c -> pay 100 c
// 300 c -> pay 300 c
// Paid today: 760 c
// END
fn round5(cents: u32) -> u32 {
    // TODO: round to the nearest 5 cents (2 rounds down, 3 rounds up).
    cents
}

fn main() {
    let baskets: [u32; 4] = [118, 241, 99, 300];
    for total in baskets {
        let pay = round5(total);
        println!("{total} c -> pay {pay} c");
    }
    // TODO: add up what was paid and print the last line.
}
