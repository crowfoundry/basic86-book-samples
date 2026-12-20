fn groesser(a: i32, b: i32) -> i32 {
    if a > b { a } else { b }
}

fn groesste(a: i32, b: i32, c: i32) -> i32 {
    groesser(groesser(a, b), c)
}

fn main() {
    println!("{}", groesste(3, 9, 4));
    println!("{}", groesste(-5, -2, -8));
}
