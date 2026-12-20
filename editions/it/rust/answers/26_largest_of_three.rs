fn massimo(a: i32, b: i32, c: i32) -> i32 {
    let mut migliore = a;
    if b > migliore {
        migliore = b;
    }
    if c > migliore {
        migliore = c;
    }
    migliore
}

fn main() {
    println!("{}", massimo(3, 9, 4));
    println!("{}", massimo(-5, -2, -8));
    println!("{}", massimo(7, 7, 1));
}
