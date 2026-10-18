// TASK: Diamond
// POINTS: 25
// BOOK: 20
// GOAL: Draw a diamond of stars 4 rows high on top and 3 below, with spaces in
// front of the stars.
// EXPECT:
//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
// END
fn main() {
    let size = 4;
    for row in 1..=size {
        // TODO: spaces first, then 2 * row - 1 stars.
        for _ in 0..row {
            print!("*");
        }
        println!();
    }
}
