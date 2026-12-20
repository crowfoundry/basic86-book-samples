fn en_fahrenheit(c: i32) -> i32 {
    c * 9 / 5 + 32
}

fn main() {
    println!("C    F");
    for etape in 0..=4 {
        let c = etape * 10;
        println!("{c}  {}", en_fahrenheit(c));
    }
}
