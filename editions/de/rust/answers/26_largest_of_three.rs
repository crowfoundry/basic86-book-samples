fn groesster(a: i32, b: i32, c: i32) -> i32 {
    let mut bester = a;
    if b > bester {
        bester = b;
    }
    if c > bester {
        bester = c;
    }
    bester
}

fn main() {
    println!("{}", groesster(3, 9, 4));
    println!("{}", groesster(-5, -2, -8));
    println!("{}", groesster(7, 7, 1));
}
