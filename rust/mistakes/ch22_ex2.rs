// A mistake on purpose, from chapter 22, "Functions that answer", page 79.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch22_ex2.rs
// Read the first line of the complaint, then fix it.

fn double(n: i32) -> i32 {
    n * 2;
}

fn main() {
    println!("{}", double(4));
}
