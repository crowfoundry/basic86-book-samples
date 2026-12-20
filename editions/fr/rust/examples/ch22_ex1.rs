fn vers_fahrenheit(celsius: i32) -> i32 {
    celsius * 9 / 5 + 32
}

fn main() {
    println!("0 C font {} F", vers_fahrenheit(0));
    println!("37 C font {} F", vers_fahrenheit(37));
    let ebullition = vers_fahrenheit(100);
    println!("100 C font {ebullition} F");
}
