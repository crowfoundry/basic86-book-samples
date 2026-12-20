fn lielakais(a: i32, b: i32, c: i32) -> i32 {
    let mut labakais = a;
    if b > labakais {
        labakais = b;
    }
    if c > labakais {
        labakais = c;
    }
    labakais
}

fn main() {
    println!("{}", lielakais(3, 9, 4));
    println!("{}", lielakais(-5, -2, -8));
    println!("{}", lielakais(7, 7, 1));
}
