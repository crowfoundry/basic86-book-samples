fn storre(a: i32, b: i32) -> i32 {
    if a > b { a } else { b }
}

fn storst(a: i32, b: i32, c: i32) -> i32 {
    storre(storre(a, b), c)
}

fn main() {
    println!("{}", storst(3, 9, 4));
    println!("{}", storst(-5, -2, -8));
}
