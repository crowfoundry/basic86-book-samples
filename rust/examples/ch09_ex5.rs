fn main() {
    let mut left = "Laura";
    let mut right = "Lina";
    let cup = left;
    left = right;
    right = cup;
    println!("left: {left}, right: {right}");
}
