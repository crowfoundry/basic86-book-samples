// A mistake on purpose, from chapter 28, "Who owns it?", page 106.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch28_ex2.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let a = String::from("Option");
    let b = a;
    println!("a is {a}, b is {b}");
}
