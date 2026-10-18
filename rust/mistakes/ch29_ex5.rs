// A mistake on purpose, from chapter 29, "Lending without giving", page 113.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch29_ex5.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let name = String::from("Option");
    let r = &name;
    let taken = name;
    println!("{r} {taken}");
}
