fn stars(count: i32) {
    for _ in 0..count {
        print!("*");
    }
    println!();
}

fn main() {
    for row in 1..=3 {
        stars(row);
    }
    stars(5);
}
