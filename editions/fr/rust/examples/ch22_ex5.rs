fn plus_grand(a: i32, b: i32) -> i32 {
    if a > b { a } else { b }
}

fn le_plus_grand(a: i32, b: i32, c: i32) -> i32 {
    plus_grand(plus_grand(a, b), c)
}

fn main() {
    println!("{}", le_plus_grand(3, 9, 4));
    println!("{}", le_plus_grand(-5, -2, -8));
}
