fn el_mayor(a: i32, b: i32, c: i32) -> i32 {
    let mut mejor = a;
    if b > mejor {
        mejor = b;
    }
    if c > mejor {
        mejor = c;
    }
    mejor
}

fn main() {
    println!("{}", el_mayor(3, 9, 4));
    println!("{}", el_mayor(-5, -2, -8));
    println!("{}", el_mayor(7, 7, 1));
}
