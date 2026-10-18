// A mistake on purpose, from chapter 33, "How long a loan lasts", page 131.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch33_ex3.rs
// Read the first line of the complaint, then fix it.

fn shout(name: &str) -> &str {
    let mut loud = String::from(name);
    loud.push('!');
    &loud
}

fn main() {
    println!("{}", shout("Option"));
}
