fn in_fahrenheit(celsius: i32) -> i32 {
    celsius * 9 / 5 + 32
}

fn main() {
    println!("0 C sono {} F", in_fahrenheit(0));
    println!("37 C sono {} F", in_fahrenheit(37));
    let ebollizione = in_fahrenheit(100);
    println!("100 C sono {ebollizione} F");
}
