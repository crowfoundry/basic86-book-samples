// TASK: Piggy bank
// POINTS: 10
// BOOK: 9
// GOAL: Start with an empty piggy bank. Add 150 c each week, take out 80 c in
// week 2, and let Grandma double it at the end. Use only += -= and *=.
// EXPECT:
// Week 1: 150 c
// Week 2: 220 c
// Week 3: 370 c
// Grandma doubled it: 740 c
// END
fn main() {
    let mut bank = 0;
    bank += 150;
    println!("Week 1: {bank} c");
    // TODO: weeks 2 and 3, then Grandma.
}
