fn till_fahrenheit(celsius: i32) -> i32 {
    celsius * 9 / 5 + 32
}

fn main() {
    println!("0 C är {} F", till_fahrenheit(0));
    println!("37 C är {} F", till_fahrenheit(37));
    let kokpunkt = till_fahrenheit(100);
    println!("100 C är {kokpunkt} F");
}
