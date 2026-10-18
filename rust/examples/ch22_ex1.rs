fn to_fahrenheit(celsius: i32) -> i32 {
    celsius * 9 / 5 + 32
}

fn main() {
    println!("0 C is {} F", to_fahrenheit(0));
    println!("37 C is {} F", to_fahrenheit(37));
    let boiling = to_fahrenheit(100);
    println!("100 C is {boiling} F");
}
