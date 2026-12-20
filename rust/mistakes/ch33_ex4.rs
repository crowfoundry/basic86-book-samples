// A mistake on purpose, from chapter 33, "How long a loan lasts", page 133.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch33_ex4.rs
// Read the first line of the complaint, then fix it.

fn longer(a: &str, b: &str) -> &str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    println!("{}", longer("Option", "Laura"));
}
