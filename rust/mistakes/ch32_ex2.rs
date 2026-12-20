// A mistake on purpose, from chapter 32, "Maybe something, maybe nothing", page 125.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch32_ex2.rs
// Read the first line of the complaint, then fix it.

enum Light {
    Red,
    Yellow,
    Green,
}

fn main() {
    let light = Light::Yellow;
    match light {
        Light::Red => println!("Stop"),
        Light::Green => println!("Go"),
    }
}
