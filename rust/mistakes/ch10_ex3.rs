// A mistake on purpose, from chapter 10, "Why the machine needs a translator", page 37.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch10_ex3.rs
// Read the first line of the complaint, then fix it.

fn main() {
    println!("Where is the end?");
