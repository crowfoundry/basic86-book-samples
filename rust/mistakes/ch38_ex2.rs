// A mistake on purpose, from chapter 38, "Sharing safely", page 150.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch38_ex2.rs
// Read the first line of the complaint, then fix it.

use std::sync::Arc;

fn main() {
    let score = Arc::new(5);
    *score += 1;
}
