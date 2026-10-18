// A mistake on purpose, from chapter 10, "Why the machine needs a translator", page 36.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch10_ex2.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let walks = 2
    println!("{walks}");
}
