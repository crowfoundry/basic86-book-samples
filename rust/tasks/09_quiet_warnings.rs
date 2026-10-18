// TASK: Quiet the warnings
// POINTS: 5
// BOOK: 10
// GOAL: The ZM-801 warns that two boxes are never used. Put both boxes into
// the sentences, so the warnings go away and the program prints what
// EXPECT shows.
// EXPECT:
// Option had 2 walks today.
// He ate 3 biscuits.
// END
fn main() {
    let walks = 2;
    let biscuits = 3;
    // The ZM-801 warns: these two boxes are never used.
    println!("Option had walks today.");
}
