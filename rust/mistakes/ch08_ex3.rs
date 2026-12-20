// A mistake on purpose, from chapter 8, "Kinds of boxes", page 29.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch08_ex3.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let age: i32 = "four";
    println!("{age}");
}
