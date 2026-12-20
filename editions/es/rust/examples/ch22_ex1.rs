fn a_fahrenheit(celsius: i32) -> i32 {
    celsius * 9 / 5 + 32
}

fn main() {
    println!("0 C son {} F", a_fahrenheit(0));
    println!("37 C son {} F", a_fahrenheit(37));
    let ebullicion = a_fahrenheit(100);
    println!("100 C son {ebullicion} F");
}
