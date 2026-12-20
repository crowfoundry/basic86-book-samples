// A mistake on purpose, from chapter 7, "Several boxes", page 26.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch07_ex2.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let goal = weight - too_much;
    let weight = 14;
    let too_much = 2;
    println!("{goal}");
}
