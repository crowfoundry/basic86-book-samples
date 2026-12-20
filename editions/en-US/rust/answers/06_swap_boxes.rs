fn main() {
    let mut left = "Laura";
    let mut right = "Oskar";
    println!("Before: {left} | {right}");
    let spare = left;
    left = right;
    right = spare;
    println!("After: {left} | {right}");
}
