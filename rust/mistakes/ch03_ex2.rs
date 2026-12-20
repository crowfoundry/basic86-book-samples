// A mistake on purpose, from chapter 3, "How this book works", page 13.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch03_ex2.rs
// Read the first line of the complaint, then fix it.

fn main() {
    println!("Hello from the ZM-801!");
    println!("Today I start programming.);
}
