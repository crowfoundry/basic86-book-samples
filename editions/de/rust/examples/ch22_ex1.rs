fn in_fahrenheit(celsius: i32) -> i32 {
    celsius * 9 / 5 + 32
}

fn main() {
    println!("0 °C sind {} °F", in_fahrenheit(0));
    println!("37 °C sind {} °F", in_fahrenheit(37));
    let kochend = in_fahrenheit(100);
    println!("100 °C sind {kochend} °F");
}
