// A mistake on purpose, from chapter 37, "Many hands", page 149.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch37_ex2.rs
// Read the first line of the complaint, then fix it.

use std::thread;

fn main() {
    let biscuits: Vec<u32> = vec![3, 1, 4];
    let counter = thread::spawn(|| biscuits.len());
    println!("{} bowls", counter.join().unwrap());
}
