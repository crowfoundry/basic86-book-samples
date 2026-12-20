// A mistake on purpose, from chapter 33, "How long a loan lasts", page 131.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch33_ex1.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let r;
    {
        let note = String::from("Back at six");
        r = &note;
    }
    println!("{r}");
}
