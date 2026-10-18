// A mistake on purpose, from chapter 30, "Lending to change", page 117.
// The ZM-801 refused to run it, and real Rust refuses too:
//     rustc --edition 2024 mistakes/ch30_ex5.rs
// Read the first line of the complaint, then fix it.

fn main() {
    let mut note = String::from("Bring");
    let oskar_writes = &mut note;
    let laura_writes = &mut note;
    oskar_writes.push_str(" biscuits");
    laura_writes.push_str(" a ball");
}
