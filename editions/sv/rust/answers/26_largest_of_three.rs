fn storst(a: i32, b: i32, c: i32) -> i32 {
    let mut basta = a;
    if b > basta {
        basta = b;
    }
    if c > basta {
        basta = c;
    }
    basta
}

fn main() {
    println!("{}", storst(3, 9, 4));
    println!("{}", storst(-5, -2, -8));
    println!("{}", storst(7, 7, 1));
}
