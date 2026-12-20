// A mistake on purpose, from chapter 30, "Lending to change", page 118.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch30_ex4.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let mut prices: Vec<u32> = vec![120, 85, 240];
    let first = &prices[0];
    prices.push(99);
    println!("The first price is {first}");
}
