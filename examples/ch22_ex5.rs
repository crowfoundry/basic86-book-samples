fn larger(a: i32, b: i32) -> i32 {
    if a > b { a } else { b }
}

fn largest(a: i32, b: i32, c: i32) -> i32 {
    larger(larger(a, b), c)
}

fn main() {
    println!("{}", largest(3, 9, 4));
    println!("{}", largest(-5, -2, -8));
}
