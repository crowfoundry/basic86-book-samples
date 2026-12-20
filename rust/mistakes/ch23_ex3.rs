// A mistake on purpose, from chapter 23, "Which drawer?", page 86.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch23_ex3.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let day = 3;
    match day {
        1 => println!("Monday"),
        2 => println!("Tuesday"),
        3 => println!("Wednesday"),
    }
}
