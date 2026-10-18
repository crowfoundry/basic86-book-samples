// TASK: Biscuit budget
// POINTS: 10
// BOOK: 17
// GOAL: Option has 10 biscuits and eats 3 a day. Print what is left after each
// day while there are enough for a whole day, then the weekend line.
// EXPECT:
// Day 1: 7 left
// Day 2: 4 left
// Day 3: 1 left
// Option has 1 biscuits for the weekend.
// END
fn main() {
    let mut biscuits = 10;
    let per_day = 3;
    // TODO: repeat while there are enough biscuits for a day.
    biscuits -= per_day;
    println!("Day 1: {biscuits} left");
}
