// A mistake on purpose, from chapter 15, "A fork in the road", page 56.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch15_ex5.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let biscuits = 2;
    if biscuits < 3 {
        let missing = 3 - biscuits;
        println!("Short by {missing}");
    }
    println!("{missing}");
}
