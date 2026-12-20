fn stjarnor(antal: i32) {
    for _ in 0..antal {
        print!("*");
    }
    println!();
}

fn main() {
    for rad in 1..=3 {
        stjarnor(rad);
    }
    stjarnor(5);
}
