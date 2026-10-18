// A mistake on purpose, from chapter 9, "Boxes that change", page 30.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch09_ex1.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let left = 10;
    left = left - 3;
    println!("{left}");
}
