fn medel(a: i32, b: i32) -> i32 {
    a + b / 2
}

fn main() {
    println!("{}", medel(4, 4));
    println!("{}", medel(0, 0));
    println!("{}", medel(2, 6));
}
