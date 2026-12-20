fn a_fahrenheit(c: i32) -> i32 {
    c * 9 / 5 + 32
}

fn main() {
    println!("C    F");
    for paso in 0..=4 {
        let c = paso * 10;
        println!("{c}  {}", a_fahrenheit(c));
    }
}
