fn uz_farenheitu(c: i32) -> i32 {
    c * 9 / 5 + 32
}

fn main() {
    println!("C    F");
    for solis in 0..=4 {
        let c = solis * 10;
        println!("{c}  {}", uz_farenheitu(c));
    }
}
