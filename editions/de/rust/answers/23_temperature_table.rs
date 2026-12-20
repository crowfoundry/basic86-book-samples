fn in_fahrenheit(c: i32) -> i32 {
    c * 9 / 5 + 32
}

fn main() {
    println!("C    F");
    for schritt in 0..=4 {
        let c = schritt * 10;
        println!("{c}  {}", in_fahrenheit(c));
    }
}
