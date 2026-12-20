// TASK: Walk planner
// POINTS: 15
// BOOK: 16
// GOAL: Decide Option's walk from four facts with else if, && || and !, then
// say whether it is a good day for the beach (no rain, no wind, at least
// 50 degrees).
// EXPECT:
// Walk with the umbrella and the coat.
// Good day for the beach: false
// END
fn main() {
    let raining = true;
    let windy = false;
    let temperature = 43;
    let option_awake = true;
    // TODO: four kinds of walk, in the right order.
    println!("{raining} {windy} {temperature} {option_awake}");
}
