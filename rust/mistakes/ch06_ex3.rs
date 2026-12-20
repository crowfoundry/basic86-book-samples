// A mistake on purpose, from chapter 6, "One box, one number", page 24.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch06_ex3.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let biscuits = 3;
    println!("{biscutis}");
}
