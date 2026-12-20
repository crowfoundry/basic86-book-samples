// A mistake on purpose, from chapter 28, "Who owns it?", page 109.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch28_ex3.rs
// Read the first line of the complaint, then fix it.

fn shout(text: String) {
    println!("{text}!!!");
}

fn main() {
    let name = String::from("Option");
    shout(name);
    println!("{name}");
}
