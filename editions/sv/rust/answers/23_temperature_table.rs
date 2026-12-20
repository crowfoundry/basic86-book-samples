fn till_fahrenheit(c: i32) -> i32 {
    c * 9 / 5 + 32
}

fn main() {
    println!("C    F");
    for steg in 0..=4 {
        let c = steg * 10;
        println!("{c}  {}", till_fahrenheit(c));
    }
}
