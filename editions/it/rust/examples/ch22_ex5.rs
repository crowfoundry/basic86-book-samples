fn maggiore(a: i32, b: i32) -> i32 {
    if a > b { a } else { b }
}

fn massimo(a: i32, b: i32, c: i32) -> i32 {
    maggiore(maggiore(a, b), c)
}

fn main() {
    println!("{}", massimo(3, 9, 4));
    println!("{}", massimo(-5, -2, -8));
}
