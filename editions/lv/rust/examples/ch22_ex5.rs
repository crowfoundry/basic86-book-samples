fn lielaks(a: i32, b: i32) -> i32 {
    if a > b { a } else { b }
}

fn lielakais(a: i32, b: i32, c: i32) -> i32 {
    lielaks(lielaks(a, b), c)
}

fn main() {
    println!("{}", lielakais(3, 9, 4));
    println!("{}", lielakais(-5, -2, -8));
}
