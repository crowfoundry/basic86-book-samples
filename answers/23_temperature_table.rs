fn to_fahrenheit(c: i32) -> i32 {
    c * 9 / 5 + 32
}

fn main() {
    println!("C    F");
    for step in 0..=4 {
        let c = step * 10;
        println!("{c}  {}", to_fahrenheit(c));
    }
}
