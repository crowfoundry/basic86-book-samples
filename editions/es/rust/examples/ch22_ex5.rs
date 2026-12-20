fn mayor(a: i32, b: i32) -> i32 {
    if a > b { a } else { b }
}

fn maximo(a: i32, b: i32, c: i32) -> i32 {
    mayor(mayor(a, b), c)
}

fn main() {
    println!("{}", maximo(3, 9, 4));
    println!("{}", maximo(-5, -2, -8));
}
