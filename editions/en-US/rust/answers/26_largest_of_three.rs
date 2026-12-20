fn largest(a: i32, b: i32, c: i32) -> i32 {
    let mut best = a;
    if b > best {
        best = b;
    }
    if c > best {
        best = c;
    }
    best
}

fn main() {
    println!("{}", largest(3, 9, 4));
    println!("{}", largest(-5, -2, -8));
    println!("{}", largest(7, 7, 1));
}
